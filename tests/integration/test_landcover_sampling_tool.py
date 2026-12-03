"""Outils plan_landcover_sample et estimate_landcover_accuracy (PyQGIS, Lot 12).

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_landcover_sampling_tool.py)
"""
from __future__ import annotations

import json
import os
from collections import Counter
from pathlib import Path

import pytest
from _pyqgis_abi import skip_if_foreign_pyqgis

skip_if_foreign_pyqgis(pytest)
pytest.importorskip("qgis.core", exc_type=ImportError)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from qgis.core import (  # noqa: E402
    QgsApplication,
    QgsFeature,
    QgsGeometry,
    QgsProject,
    QgsVectorLayer,
)
from qgis.PyQt.QtCore import QCoreApplication, QEvent  # noqa: E402

_QGS = QgsApplication.instance()
if _QGS is None:
    _QGS = QgsApplication([], True)
    _QGS.initQgis()

from cynogis.core.errors import ErrorCode, ToolError  # noqa: E402
from cynogis.core.jobs import collecting, run_now  # noqa: E402
from cynogis.tools.landcover_sampling import (  # noqa: E402
    estimate_landcover_accuracy,
    plan_landcover_sample,
)

X0, Y0 = 341000.0, 7642000.0
# Strates : « 2 » 2 ha, « 3 » 1 ha, « 0 » 0,2 ha (W = 0,625 ; 0,3125 ; 0,0625).
UNITS = [("2.1.1", 0, 200), ("3.1.5", 200, 300), ("0", 300, 320)]


def _rect(x1, x2, y1=0, y2=100):
    a, b, c, d = X0 + x1, X0 + x2, Y0 + y1, Y0 + y2
    return f"POLYGON(({a} {c}, {b} {c}, {b} {d}, {a} {d}, {a} {c}))"


@pytest.fixture
def project(tmp_path):
    instance = QgsProject.instance()
    instance.clear()
    instance.setFileName(str(tmp_path / "projet.qgz"))  # sorties sous tmp_path
    yield tmp_path
    instance.clear()
    QCoreApplication.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def _map(crs="EPSG:2975"):
    layer = QgsVectorLayer(f"Polygon?crs={crs}&field=pays_code:string", "carte", "memory")
    features = []
    for code, x1, x2 in UNITS:
        feature = QgsFeature(layer.fields())
        feature.setGeometry(QgsGeometry.fromWkt(_rect(x1, x2)))
        feature.setAttribute("pays_code", code)
        features.append(feature)
    assert layer.dataProvider().addFeatures(features)
    QgsProject.instance().addMapLayer(layer)
    return layer


def _plan(layer, seed=7):
    return run_now(plan_landcover_sample(layer_id=layer.id(), code_field="pays_code",
                                         seed=seed, output_name="echantillon"))


def _stratum_at(point: QgsGeometry) -> str:
    x = point.asPoint().x() - X0
    return next(code.split(".")[0] for code, x1, x2 in UNITS if x1 <= x <= x2)


def test_plan_blind_points_manifest_and_reproducible(project):
    layer = _map()
    result = _plan(layer)
    data = result.data
    # 3 strates, U = 0,8 partout, S(Ô) = 0,02 : n = (0,4 / 0,02)² = 400 ; n_min 50.
    assert data["sample_size"]["n"] == 400 and data["sample_size"]["n_alternative"] == 256
    assert data["points"] == 400
    assert {k: v["n_planned"] for k, v in data["strata"].items()} == {
        "0": 66, "2": 206, "3": 128}
    assert "planaire (EPSG:2975)" in data["area_method"]

    output = data["outputs"][0]
    points = QgsProject.instance().mapLayer(output["layer_id"])
    assert [f.name() for f in points.fields() if f.name() != "fid"] == [
        "point_id", "reference"]                               # aveugle : pas de classe
    manifest_path = Path(data["manifest"])
    assert manifest_path == Path(output["path"]).with_suffix(".sampling.json")
    assert manifest_path in [Path(p) for p in result.outputs]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["seed"] == 7 and manifest["numpy_version"]
    assert sum(s["weight"] for s in manifest["strata"].values()) == pytest.approx(1.0)
    assert manifest["strata"]["0"]["weight"] == pytest.approx(0.0625)
    coordinates = []
    for feature in points.getFeatures():
        assert feature["reference"] in (None, "") or str(feature["reference"]) == "NULL"
        assert manifest["points"][feature["point_id"]] == _stratum_at(feature.geometry())
        coordinates.append(feature.geometry().asWkt(3))

    again = _plan(layer)                                       # même graine
    second = QgsProject.instance().mapLayer(again.data["outputs"][0]["layer_id"])
    assert again.data["outputs"][0]["path"] != output["path"]  # jamais d'écrasement
    assert sorted(f.geometry().asWkt(3) for f in second.getFeatures()) == sorted(coordinates)
    other = _plan(layer, seed=8)
    third = QgsProject.instance().mapLayer(other.data["outputs"][0]["layer_id"])
    assert sorted(f.geometry().asWkt(3) for f in third.getFeatures()) != sorted(coordinates)


def test_plan_refuses_geographic_crs(project):
    layer = _map("EPSG:4326")
    with pytest.raises(ToolError) as error:
        _plan(layer)
    assert error.value.code == ErrorCode.CRS_GEOGRAPHIC
    assert not (project / "mcp_outputs").exists()


def test_plan_warns_outside_expected_crs(project):
    # note() : avertissement rattaché à l'appel par le dispatcher (collecting).
    notes = Counter()
    with collecting(notes):
        _plan(_map())
    assert not any("hors des SCR" in w for w in notes)
    with collecting(notes):
        _plan(_map("EPSG:32740"))  # UTM 40S WGS84 : projeté, hors 2975/4471
    assert any("EPSG:32740" in w and "hors des SCR attendus" in w for w in notes)


def test_estimate_from_annotated_points(project):
    layer = _map()
    data = _plan(layer).data
    points = QgsProject.instance().mapLayer(data["outputs"][0]["layer_id"])
    manifest = json.loads(Path(data["manifest"]).read_text(encoding="utf-8"))
    index = points.fields().indexOf("reference")
    changes, seen = {}, {"0": 0, "2": 0, "3": 0}
    for feature in points.getFeatures():
        stratum = manifest["points"][feature["point_id"]]
        seen[stratum] += 1
        rank = seen[stratum]
        if stratum == "2":       # 2 non annotés, 30 indéterminables (> 10 %), 10 erreurs
            value = None if rank <= 2 else "0" if rank <= 32 else (
                "3.1.5" if rank <= 42 else "2.1.1")
        elif stratum == "3":
            value = "3.1.5"
        else:                    # strate non classée : moitié 2, moitié 3
            value = "2.1.1" if rank % 2 else "3.1.5"
        changes[feature.id()] = {index: value}
    assert points.dataProvider().changeAttributeValues(changes)

    result = run_now(estimate_landcover_accuracy(
        points_layer_id=points.id(), map_layer_id=layer.id(), reference_field="reference"))
    out = result.data
    assert out["points_unannotated"] == 2
    assert out["points_excluded"] == {"2": 30}
    n2 = data["strata"]["2"]["n_planned"] - 32
    assert out["n_per_stratum"] == {"0": 66, "2": n2, "3": 128}
    assert out["user_accuracy"]["2"]["accuracy"] == pytest.approx((n2 - 10) / n2)
    assert out["user_accuracy"]["3"]["accuracy"] == 1.0
    assert "0" not in out["user_accuracy"]
    w0 = out["map_undetermined_weight"]
    assert w0 == pytest.approx(0.0625)
    overall = out["overall_accuracy"]["accuracy"]
    assert out["overall_accuracy_classified"]["accuracy"] == pytest.approx(
        overall / (1 - w0), abs=1e-6)
    assert overall < out["overall_accuracy_classified"]["accuracy"]
    assert sum(a["area_ha"] for a in out["areas"].values()) == pytest.approx(3.2, abs=1e-3)
    assert all(a["ci95_ha"] > 0 for a in out["areas"].values())
    assert out["producer_accuracy"]["2"]["se"] is not None
    assert "planaire" in out["area_method"]
    assert any("non annoté" in w for w in result.warnings)
    assert any("Strate 2" in w and "indéterminable" in w for w in result.warnings)
    assert not any("hors de leur strate" in w for w in result.warnings)


def test_estimate_refuses_codes_outside_nomenclature(project):
    layer = _map()
    data = _plan(layer).data
    points = QgsProject.instance().mapLayer(data["outputs"][0]["layer_id"])
    index = points.fields().indexOf("reference")
    assert points.dataProvider().changeAttributeValues(
        {f.id(): {index: "canne"} for f in points.getFeatures()})
    with pytest.raises(ToolError, match="hors nomenclature"):
        run_now(estimate_landcover_accuracy(points_layer_id=points.id(),
                                            map_layer_id=layer.id(),
                                            reference_field="reference"))
