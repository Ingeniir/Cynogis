"""Lot 8 : list_landcover_outputs (READ) et purge_landcover_outputs (DESTROY).

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_landcover_outputs_purge.py)

Vrai registre, vrai Dispatcher, vraie politique de permission : la confirmation humaine
est un confirmateur enregistreur (accepte ou refuse), jamais contournée. Projet QGIS
enregistré dans tmp_path, donc <tmp>/projet/mcp_outputs/obia ; le repli ~/.cynogis est
redirigé vers tmp_path. Aucune sortie réelle n'est touchée.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest
from _pyqgis_abi import skip_if_foreign_pyqgis

skip_if_foreign_pyqgis(pytest)
pytest.importorskip("qgis.core", exc_type=ImportError)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from qgis.core import (  # noqa: E402
    QgsApplication,
    QgsProject,
    QgsRasterLayer,
    QgsVectorLayer,
)

_QGS = QgsApplication.instance()
if _QGS is None:
    _QGS = QgsApplication([], True)
    _QGS.initQgis()

from osgeo import gdal, ogr, osr  # noqa: E402

from cynogis.bridge.protocol import PROTOCOL_VERSION, decode_request  # noqa: E402
from cynogis.core.audit import AuditLog  # noqa: E402
from cynogis.core.dispatcher import Dispatcher  # noqa: E402
from cynogis.core.policy import PermissionPolicy  # noqa: E402
from cynogis.core.registry import ToolRegistry  # noqa: E402

cleanup = pytest.importorskip("cynogis.tools.landcover_cleanup",
                              reason="module du Lot 8 absent")
from cynogis.tools.landcover_guard import acquire_landcover_guard  # noqa: E402
from cynogis.ui.confirm import build_details  # noqa: E402

gdal.UseExceptions()
ogr.UseExceptions()
osr.UseExceptions()

MANIFEST = {"obia": "preparation.json", "segmentation": "segmentation.json",
            "features": "features.json", "delineation": "delineation.json"}
DAY = 86_400


# --- Outils --------------------------------------------------------------------------------
def snapshot(root: Path) -> dict[str, int]:
    """Chemins relatifs -> taille (-1 : dossier ou jonction), sans suivre aucun lien."""
    found = {}
    for directory, dirs, files in os.walk(root, followlinks=False):
        for name in dirs + files:
            path = Path(directory, name)
            found[str(path.relative_to(root))] = (
                -1 if path.is_dir() or os.path.isjunction(path) else path.stat().st_size)
    return found


def age(path: Path, days: float) -> None:
    stamp = path.stat().st_mtime - days * DAY
    os.utime(path, (stamp, stamp))


def tree_bytes(root: Path) -> int:
    return sum(size for size in snapshot(root).values() if size > 0)


def write_gpkg(path: Path) -> None:
    srs = osr.SpatialReference()
    srs.ImportFromEPSG(2975)
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(str(path))
    layer = ds.CreateLayer("delineation", srs, ogr.wkbPolygon)
    feature = ogr.Feature(layer.GetLayerDefn())
    feature.SetGeometry(ogr.CreateGeometryFromWkt(
        "POLYGON((341000 7642000,341010 7642000,341010 7642010,341000 7642000))"))
    layer.CreateFeature(feature)
    ds = None


def write_tif(path: Path) -> None:
    srs = osr.SpatialReference()
    srs.ImportFromEPSG(2975)
    ds = gdal.GetDriverByName("GTiff").Create(str(path), 4, 4, 1, gdal.GDT_Byte)
    ds.SetGeoTransform((341000.0, 0.5, 0.0, 7642400.0, 0.0, -0.5))
    ds.SetProjection(srs.ExportToWkt())
    ds = None


class Env:
    def __init__(self, root: Path):
        self.root = root
        self.obia = root / "projet" / "mcp_outputs" / "obia"
        self.obia.mkdir(parents=True)
        self.outside = root / "outside"
        self.confirmations: list[dict] = []
        self.accept = True
        self.layers: list[str] = []
        registry = ToolRegistry()
        registry.register_module(cleanup)
        policy = PermissionPolicy(confirm=self._confirm)
        self.dispatcher = Dispatcher(registry, policy=policy, audit=AuditLog(root / "audit"))

    def _confirm(self, spec, params) -> bool:
        # Même ordre que ui/confirm.py::make_confirmer : détails (qui peuvent refuser),
        # puis fenêtre. Seule la fenêtre est simulée.
        build_details(spec.name, params)
        self.confirmations.append({"tool": spec.name, "params": dict(params)})
        return self.accept

    def call(self, method: str, **params):
        raw = {"v": PROTOCOL_VERSION, "id": "1", "token": "t", "method": method,
               "params": params}
        return self.dispatcher.dispatch(decode_request(json.dumps(raw).encode()))

    def run(self, kind: str, name: str, *, parent: Path | None = None,
            age_days: float = 0, manifest: bool = True) -> Path:
        """Dossier de run minimal : données puis manifeste (publié en dernier)."""
        path = self.obia / name
        path.mkdir()
        if kind == "delineation":
            write_gpkg(path / "delineation.gpkg")
            write_tif(path / "regions.tif")
        else:
            (path / "data.bin").write_bytes(b"\0" * 1024)
        if manifest:
            body = {"schema_version": 1, "status": "complete", "run_id": name}
            if parent is not None:
                body["preparation"] = {"directory": str(parent)}
            (path / MANIFEST[kind]).write_text(json.dumps(body), encoding="utf-8")
        if age_days:
            age(path / MANIFEST[kind] if manifest else path, age_days)
        return path

    def add_layer(self, layer):
        assert layer.isValid(), layer.source()
        QgsProject.instance().addMapLayer(layer)
        self.layers.append(layer.id())
        return layer


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(cleanup, "FALLBACK_DIR", tmp_path / "fallback" / "mcp_outputs")
    project = QgsProject.instance()
    environment = Env(tmp_path)
    project.setFileName(str(tmp_path / "projet" / "projet.qgz"))
    try:
        yield environment
    finally:
        project.removeMapLayers([i for i in environment.layers if project.mapLayer(i)])
        project.setFileName("")


def refusals(response) -> dict[str, str]:
    return {Path(r["target"]).name: r["reason"] for r in response.data["refused"]}


def deleted_names(response) -> list[str]:
    return sorted(Path(p).name for p in response.data["deleted"])


# --- T1 : purge d'un run récent, malgré la connexion OGR ------------------------------------
def test_t1_purge_run_recent_malgre_connexion_ogr(env):
    run = env.run("delineation", "delineation_t1")
    sibling = env.run("obia", "obia_sibling")
    before = snapshot(sibling)
    layer = QgsVectorLayer(f"{run / 'delineation.gpkg'}|layername=delineation", "delim", "ogr")
    env.add_layer(layer)
    assert layer.featureCount() == 1                        # connexion OGR ouverte
    QgsProject.instance().removeMapLayer(layer.id())        # retirée, pool OGR encore chaud

    listed = env.call("list_landcover_outputs")
    assert listed.ok, listed.error
    assert "delineation_t1" in {r["run_id"] for r in listed.data["runs"]}

    response = env.call("purge_landcover_outputs", run_ids=["delineation_t1"])
    assert response.ok, response.error
    assert len(env.confirmations) == 1
    assert deleted_names(response) == ["delineation_t1"]
    assert response.data["partial"] == [] and response.data["failed"] == []
    assert not run.exists()
    assert not list(env.obia.glob("delineation_t1*"))       # ni tombe .purge-*, ni -wal/-shm
    assert snapshot(sibling) == before
    assert response.audit_id
    after = env.call("list_landcover_outputs").data["runs"]
    assert "delineation_t1" not in {r["run_id"] for r in after}


def test_t1_confirmation_refusee_rien_supprime(env):
    run = env.run("delineation", "delineation_refus")
    before = snapshot(env.obia)
    env.accept = False
    response = env.call("purge_landcover_outputs", run_ids=["delineation_refus"])
    assert not response.ok
    assert response.error["code"] == "PERMISSION_DENIED", response.error
    assert len(env.confirmations) == 1
    assert run.is_dir() and snapshot(env.obia) == before


def test_t1_raster_retire_du_projet_cache_gdal(env):
    """regions.tif ouvert par QGIS puis retiré du projet : _release_ogr ne traite que les
    .gpkg. Attendu : supprimé, ou échec propre (rien supprimé, pas d'état partiel)."""
    run = env.run("delineation", "delineation_raster")
    layer = env.add_layer(QgsRasterLayer(str(run / "regions.tif"), "regions"))
    assert layer.dataProvider().block(1, layer.extent(), 4, 4).isValid()   # lecture GDAL
    QgsProject.instance().removeMapLayer(layer.id())
    del layer
    before = snapshot(env.obia)
    response = env.call("purge_landcover_outputs", run_ids=["delineation_raster"])
    assert response.ok, response.error
    assert response.data["partial"] == []
    if response.data["deleted"]:
        assert not run.exists()
    else:
        assert [Path(f["path"]).name for f in response.data["failed"]] == [
            "delineation_raster"]
        assert snapshot(env.obia) == before
        pytest.fail("raster retiré du projet encore verrouillé (cache GDAL) : "
                    + response.data["failed"][0]["reason"])


@pytest.mark.skipif(sys.platform != "win32", reason="verrou de fichier propre à Windows")
def test_t1_poignee_externe_aucun_etat_partiel(env):
    """Poignée hors QGIS (ogr.Open) : le GeoPackage reste verrouillé, le run reste entier
    (pas d'état partiel) et l'échec est signalé."""
    run = env.run("delineation", "delineation_lock")
    before = snapshot(env.obia)
    handle = ogr.Open(str(run / "delineation.gpkg"))
    try:
        response = env.call("purge_landcover_outputs", run_ids=["delineation_lock"])
    finally:
        handle = None  # noqa: F841
    assert response.ok, response.error
    assert response.data["deleted"] == [] and response.data["partial"] == []
    assert [Path(f["path"]).name for f in response.data["failed"]] == ["delineation_lock"]
    assert any("delineation_lock" in w for w in response.warnings)
    assert snapshot(env.obia) == before


# --- T2 : une couche du projet pointe dans le dossier -------------------------------------
@pytest.mark.parametrize("source", ["gpkg", "tif", "groupe_masque"])
def test_t2_refus_si_couche_du_projet_dans_le_dossier(env, source):
    run = env.run("delineation", "delineation_used")
    if source == "tif":
        layer = env.add_layer(QgsRasterLayer(str(run / "regions.tif"), "regions_obia"))
    else:
        layer = env.add_layer(QgsVectorLayer(
            f"{run / 'delineation.gpkg'}|layername=delineation", "delim_obia", "ogr"))
        if source == "groupe_masque":
            root = QgsProject.instance().layerTreeRoot()
            node = root.findLayer(layer.id())
            group = root.addGroup("masque")
            group.addLayer(layer)
            root.removeChildNode(node)
            group.setItemVisibilityChecked(False)
    before = snapshot(env.obia)

    listed = env.call("list_landcover_outputs").data["runs"]
    entry = next(r for r in listed if r["run_id"] == "delineation_used")
    assert entry["used_by_layers"] == [layer.name()]
    assert entry["purge_refusal"]

    response = env.call("purge_landcover_outputs", run_ids=["delineation_used"])
    assert response.ok, response.error
    assert response.data["deleted"] == []
    reason = refusals(response)["delineation_used"]
    assert "couche du projet" in reason and layer.name() in reason
    assert snapshot(env.obia) == before


# --- T3 : dossier sans manifeste ------------------------------------------------------------
def test_t3_refus_dossier_sans_manifeste(env):
    env.run("segmentation", "segmentation_incomplet", manifest=False)
    foreign = env.obia / "divers"
    foreign.mkdir()
    (foreign / "notes.txt").write_text("hors OBIA", encoding="utf-8")
    before = snapshot(env.obia)

    listed = env.call("list_landcover_outputs")
    assert listed.ok, listed.error
    entry = next(r for r in listed.data["runs"] if r["run_id"] == "segmentation_incomplet")
    assert entry["manifest"] is False and "manifeste" in entry["purge_refusal"]

    response = env.call("purge_landcover_outputs",
                        run_ids=["segmentation_incomplet", "divers"])
    assert response.ok, response.error
    assert response.data["deleted"] == []
    reasons = refusals(response)
    assert "manifeste" in reasons["segmentation_incomplet"]
    assert reasons["divers"]                                  # inconnu : refusé, pas ignoré
    assert snapshot(env.obia) == before


def test_t3_purge_par_age_epargne_les_dossiers_sans_manifeste(env):
    env.run("segmentation", "segmentation_vieux_incomplet", manifest=False, age_days=30)
    before = snapshot(env.obia)
    response = env.call("purge_landcover_outputs", older_than_days=1)
    assert response.ok, response.error
    assert response.data["deleted"] == []
    assert snapshot(env.obia) == before


# --- T4 : sans critère, critère vide ou hors zone : refus AVANT la confirmation --------------
@pytest.mark.parametrize("params", [
    {},
    {"run_ids": []},
    {"run_ids": [""]},
    {"run_ids": ["  "]},
    {"run_ids": ["../delimitation"]},
    {"run_ids": ["..\\delimitation"]},
    {"run_ids": ["C:\\Windows"]},
    {"run_ids": ["obia/../.."]},
    {"older_than_days": -1},
    {"older_than_days": 0},
], ids=lambda p: json.dumps(p, ensure_ascii=True))
def test_t4_refus_sans_critere_valide(env, params):
    env.run("obia", "obia_intact")
    (env.root / "projet" / "mcp_outputs" / "delimitation").mkdir()
    before = snapshot(env.root / "projet")
    response = env.call("purge_landcover_outputs", **params)
    assert not response.ok
    assert response.error["code"] == "INVALID_PARAMS", response.error
    assert snapshot(env.root / "projet") == before


@pytest.mark.parametrize("params", [{}, {"older_than_days": 0}, {"run_ids": ["../x"]}],
                         ids=lambda p: json.dumps(p, ensure_ascii=True))
def test_t4_pas_de_confirmation_pour_un_appel_invalide(env, params):
    """Plan validé : la boîte de confirmation ne s'ouvre pas pour un appel invalide."""
    response = env.call("purge_landcover_outputs", **params)
    assert response.error["code"] == "INVALID_PARAMS", response.error
    assert env.confirmations == []


# --- T5 : jonction Windows vers l'extérieur, jamais suivie ----------------------------------
windows_only = pytest.mark.skipif(sys.platform != "win32", reason="jonctions NTFS")


def junction(target: Path, link: Path) -> None:
    import _winapi
    _winapi.CreateJunction(str(target), str(link))
    assert os.path.isjunction(link)


@pytest.fixture
def outside(env):
    env.outside.mkdir()
    (env.outside / "temoin.txt").write_bytes(b"x" * 4096)
    (env.outside / "preparation.json").write_text('{"status": "complete"}', encoding="utf-8")
    return env.outside


@windows_only
def test_t5a_jonction_comme_run_jamais_suivie(env, outside):
    age(outside / "preparation.json", 30)
    junction(outside, env.obia / "obia_jonction")
    real = env.run("obia", "obia_reel")
    expected_outside = snapshot(outside)

    listed = env.call("list_landcover_outputs").data
    entries = {r["run_id"]: r for r in listed["runs"]}
    assert "obia_jonction" not in entries or entries["obia_jonction"]["purge_refusal"]
    assert listed["total_mb"] == pytest.approx(tree_bytes(real) / 1_048_576, abs=0.01)

    for params in ({"run_ids": ["obia_jonction"]}, {"older_than_days": 1}):
        response = env.call("purge_landcover_outputs", **params)
        assert response.ok, response.error
        assert "obia_jonction" not in deleted_names(response)
        assert (env.obia / "obia_jonction").exists()
        assert snapshot(outside) == expected_outside


@windows_only
def test_t5b_jonction_dans_un_run_refusee(env, outside):
    run = env.run("obia", "obia_piege")
    junction(outside, run / "lien")
    before, expected_outside = snapshot(env.obia), snapshot(outside)

    response = env.call("purge_landcover_outputs", run_ids=["obia_piege"])
    assert response.ok, response.error
    assert response.data["deleted"] == []
    assert "lien" in refusals(response)["obia_piege"]
    assert snapshot(env.obia) == before
    assert snapshot(outside) == expected_outside


@windows_only
def test_t5c_racine_obia_en_jonction_vers_l_exterieur(env, outside):
    """mcp_outputs/obia lui-même est une jonction : rien n'est purgé hors de l'arborescence
    du projet."""
    env.obia.rmdir()
    junction(outside, env.obia)
    (outside / "obia_dehors").mkdir()
    (outside / "obia_dehors" / "preparation.json").write_text("{}", encoding="utf-8")
    age(outside / "obia_dehors" / "preparation.json", 30)
    expected_outside = snapshot(outside)
    listed = env.call("list_landcover_outputs")
    assert listed.ok, listed.error
    assert listed.data["runs"] == []                        # rien n'est parcouru
    response = env.call("purge_landcover_outputs", older_than_days=1)
    assert not response.ok or response.data["deleted"] == []
    assert snapshot(outside) == expected_outside


# --- T6 : parent référencé par un run conservé ----------------------------------------------
def test_t6_parent_reference_par_un_run_conserve(env):
    parent = env.run("obia", "obia_parent")
    child = env.run("segmentation", "segmentation_enfant", parent=parent)
    before = snapshot(env.obia)

    response = env.call("purge_landcover_outputs", run_ids=["obia_parent"])
    assert response.ok, response.error
    assert response.data["deleted"] == []
    assert refusals(response)["obia_parent"] == "référencé par segmentation_enfant"
    assert snapshot(env.obia) == before

    response = env.call("purge_landcover_outputs",
                        run_ids=["obia_parent", "segmentation_enfant"])
    assert response.ok, response.error
    assert deleted_names(response) == ["obia_parent", "segmentation_enfant"]
    assert not parent.exists() and not child.exists()


def test_t6_age_ne_purge_pas_un_parent_dont_l_enfant_est_recent(env):
    parent = env.run("obia", "obia_ancien", age_days=30)
    env.run("segmentation", "segmentation_recente", parent=parent)
    response = env.call("purge_landcover_outputs", older_than_days=7)
    assert response.ok, response.error
    assert response.data["deleted"] == []
    assert refusals(response)["obia_ancien"] == "référencé par segmentation_recente"
    assert parent.is_dir()


# --- Compléments ----------------------------------------------------------------------------
def test_busy_pendant_un_traitement_obia_mais_liste_possible(env):
    run = env.run("obia", "obia_occupe")
    release = acquire_landcover_guard()
    try:
        assert env.call("list_landcover_outputs").ok
        response = env.call("purge_landcover_outputs", run_ids=["obia_occupe"])
    finally:
        release()
    assert not response.ok
    assert response.error["code"] == "BUSY", response.error
    assert run.is_dir()


def test_repli_sans_projet_enregistre_borne_au_repli(env):
    project_run = env.run("obia", "obia_du_projet", age_days=30)
    QgsProject.instance().setFileName("")
    fallback = cleanup.FALLBACK_DIR / "obia"
    fallback.mkdir(parents=True)
    listed = env.call("list_landcover_outputs").data
    assert [Path(r) for r in listed["roots"]] == [fallback.resolve()]
    response = env.call("purge_landcover_outputs", older_than_days=1)
    assert response.ok, response.error
    assert response.data["deleted"] == []
    assert project_run.is_dir()
