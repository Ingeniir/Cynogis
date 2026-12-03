"""Lot 10 (dette OBIA) : invariants d'une délimitation NEUVE et chaîne de purge complète.

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_landcover_chain_lot10.py)

Réutilise le harnais de test_delineate_landcover_tool.py (préparation réelle dans un
dossier temporaire, projet dont le dossier est ce temporaire, arrêt confirmé des tâches).

- qpw : delineation.gpkg est une couverture exacte dès sa création (coveragevalidate,
  GAP_WIDTH=0) ; simplify_landcover n'y réinsère aucun sommet ; surface plane de chaque
  unité = pixel_count x pixel² = area_plan_m2 ;
- loz : input_directories relie délimitation -> caractéristiques -> segmentation ->
  préparation ; un parent est refusé tant qu'un enfant est conservé, toute la chaîne part
  dans un même appel ; un manifeste ancien (sans la clé) n'a aucun parent ;
- zwz : areas.total_ellipsoidal_m2 = somme recalculée des surfaces ellipsoïdales.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import pytest
import test_delineate_landcover_tool as base  # harnais commun (même dossier)
from qgis.analysis import QgsNativeAlgorithms
from qgis.core import (
    Qgis,
    QgsApplication,
    QgsDistanceArea,
    QgsProcessingContext,
    QgsProcessingFeedback,
    QgsProject,
)
from qgis.PyQt.QtCore import QCoreApplication, QEvent

from cynogis.core.audit import AuditLog
from cynogis.core.dispatcher import Dispatcher
from cynogis.core.policy import PermissionPolicy
from cynogis.core.registry import ToolRegistry
from cynogis.ui.confirm import build_details

_REGISTRY = QgsApplication.processingRegistry()
if _REGISTRY.algorithmById("native:coveragevalidate") is None:
    _NATIVE = QgsNativeAlgorithms()        # référence gardée : le fournisseur vit avec le module
    _REGISTRY.addProvider(_NATIVE)


# --- Harnais -------------------------------------------------------------------------------
def dispatcher_with_confirmation(env):
    """Dispatcher DESTROY : détails calculés comme make_confirmer, puis accord simulé."""
    registry = ToolRegistry()
    for module in base.plugin_mod.TOOL_MODULES:
        registry.register_module(module)
    executor = base.ProcessingExecutor()
    env.executors.append(executor)

    def approve(spec, params):
        build_details(spec.name, params)
        return True

    return Dispatcher(registry, policy=PermissionPolicy(confirm=approve),
                      audit=AuditLog(env.root / "audit_purge"), executor=executor)


def call(dispatcher, method, **params):
    response = dispatcher.dispatch(base.request(method, **params))
    if response.job_id is None:
        return response
    return base.final_response(dispatcher, response.job_id)


def delineate(dispatcher, env):
    final = call(dispatcher, base.TOOL, **base.params(env, min_mapping_area_m2=5.0))
    assert final.ok, final.error
    return final


def manifest(directory: Path, name: str) -> dict:
    return json.loads((directory / name).read_text(encoding="utf-8"))


def coverage_validate(layer, gap=0.0) -> tuple[bool, int]:
    """(IS_VALID, unités en défaut) ; une entité par unité, vide si l'unité est saine."""
    algorithm = _REGISTRY.createAlgorithmById("native:coveragevalidate")
    context = QgsProcessingContext()
    results, ok = algorithm.run({"INPUT": layer, "GAP_WIDTH": gap, "INVALID_EDGES": "memory:"},
                                context, QgsProcessingFeedback())
    assert ok
    edges = results.get("INVALID_EDGES") or results.get("OUTPUT")
    if isinstance(edges, str):
        edges = context.getMapLayer(edges)
    bad = 0 if edges is None else sum(
        1 for f in edges.getFeatures() if not f.geometry().isEmpty())
    return bool(results["IS_VALID"]), bad


def refusals(response) -> dict[str, str]:
    return {Path(r["target"]).name: r["reason"] for r in response.data["refused"]}


def deleted(response) -> list[str]:
    return sorted(Path(p).name for p in response.data["deleted"])


# --- qpw : couverture exacte dès la création ------------------------------------------------
def test_qpw_delimitation_neuve_couverture_exacte_et_surfaces_en_pixels():
    with base.environment() as env:
        dispatcher = dispatcher_with_confirmation(env)
        final = delineate(dispatcher, env)
        layer = QgsProject.instance().mapLayer(final.data["layer"]["layer_id"])
        directory = Path(final.data["output_directory"])
        pixel = manifest(directory, "delineation.json")["pixel_size_m"]

        valid, bad = coverage_validate(layer)
        assert valid and bad == 0, bad

        assert layer.featureCount() > 1
        for feature in layer.getFeatures():
            expected = feature["pixel_count"] * pixel * pixel
            planar = feature.geometry().area()               # EPSG:2975, plan
            assert planar == pytest.approx(expected, abs=1e-6), feature["unit_id"]
            assert feature["area_plan_m2"] == pytest.approx(expected, abs=1e-6)


def test_qpw_simplify_ne_reinsere_aucun_sommet_sur_une_delimitation_neuve():
    with base.environment() as env:
        dispatcher = dispatcher_with_confirmation(env)
        final = delineate(dispatcher, env)
        response = call(dispatcher, "simplify_landcover",
                        layer_id=final.data["layer"]["layer_id"])
        assert response.ok, response.error
        assert response.data["nodes_inserted"] == 0
        assert response.data["topology_ok"] is True


# --- zwz : surface ellipsoïdale totale inchangée --------------------------------------------
def test_zwz_surface_ellipsoidale_totale_recalculee():
    with base.environment() as env:
        dispatcher = dispatcher_with_confirmation(env)
        final = delineate(dispatcher, env)
        layer = QgsProject.instance().mapLayer(final.data["layer"]["layer_id"])
        da = QgsDistanceArea()
        da.setSourceCrs(layer.crs(), QgsProject.instance().transformContext())
        da.setEllipsoid("GRS80")
        expected = math.fsum(
            da.convertAreaMeasurement(da.measureArea(f.geometry()), Qgis.AreaUnit.SquareMeters)
            for f in layer.getFeatures())
        areas = final.data["areas"]
        assert areas["total_ellipsoidal_m2"] == pytest.approx(expected, rel=1e-9)
        assert "ellipsoïdale" in areas["total_ellipsoidal_method"]
        assert areas["total_plan_m2"] == pytest.approx(
            math.fsum(f.geometry().area() for f in layer.getFeatures()), rel=1e-9)


# --- loz : chaîne de purge complète ----------------------------------------------------------
def test_loz_chaine_complete_parent_refuse_puis_purge_en_un_appel():
    with base.environment() as env:
        dispatcher = dispatcher_with_confirmation(env)
        final = delineate(dispatcher, env)
        d = Path(final.data["output_directory"])
        inputs = manifest(d, "delineation.json")["input_directories"]
        f, s, p = (Path(inputs[k]) for k in ("features", "segmentation", "preparation"))
        assert manifest(f, "features.json")["input_directories"] == {
            "preparation": str(p), "segmentation": str(s)}
        assert Path(final.data["features"]["output_directory"]).resolve() == f.resolve()
        chain = [p.name, s.name, f.name, d.name]
        # La couche du projet bloquerait la délimitation : on la retire d'abord.
        QgsProject.instance().removeMapLayer(final.data["layer"]["layer_id"])
        # removeMapLayer passe par deleteLater : dans QGIS, la boucle d'événements détruit
        # la couche (et ferme son GeoPackage) avant l'appel MCP suivant ; ici, on la vide.
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

        for run, child in ((f.name, d.name), (s.name, None), (p.name, None)):
            response = call(dispatcher, "purge_landcover_outputs", run_ids=[run])
            assert response.ok, response.error
            assert response.data["deleted"] == [], run
            reason = refusals(response)[run]
            assert reason.startswith("référencé par "), (run, reason)
            if child:
                assert reason == f"référencé par {child}"
        assert all(path.is_dir() for path in (p, s, f, d))

        response = call(dispatcher, "purge_landcover_outputs", run_ids=chain)
        assert response.ok, response.error
        assert deleted(response) == sorted(chain)
        assert response.data["refused"] == [] and response.data["failed"] == []
        assert not any(path.exists() for path in (p, s, f, d))


def test_loz_manifestes_anciens_sans_parent():
    """Runs antérieurs à input_directories : aucune dépendance, comportement précédent."""
    with base.environment() as env:
        dispatcher = dispatcher_with_confirmation(env)
        old_features = env.obia / "features_ancien"
        old_delineation = env.obia / "delineation_ancien"
        for directory, name in ((old_features, "features.json"),
                                (old_delineation, "delineation.json")):
            directory.mkdir()
            (directory / name).write_text(json.dumps(
                {"schema_version": 1, "status": "complete",
                 "inputs_sha256": {"objects.npy": "0" * 64}}), encoding="utf-8")

        listed = call(dispatcher, "list_landcover_outputs")
        assert listed.ok, listed.error
        response = call(dispatcher, "purge_landcover_outputs", run_ids=["features_ancien"])
        assert response.ok, response.error
        assert deleted(response) == ["features_ancien"]      # aucun parent : pas de blocage
        assert old_delineation.is_dir()
