"""Outil evaluate_landcover : intersections réelles entre couches mémoire (PyQGIS).

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_evaluate_landcover_tool.py)
"""
from __future__ import annotations

import os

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

_QGS = QgsApplication.instance()
if _QGS is None:
    _QGS = QgsApplication([], True)
    _QGS.initQgis()

from cynogis.core.errors import ToolError  # noqa: E402
from cynogis.core.jobs import run_now  # noqa: E402
from cynogis.tools.landcover_quality import evaluate_landcover  # noqa: E402

X0, Y0 = 341000.0, 7642000.0


def _square(x, y, size):
    x, y = X0 + x, Y0 + y
    return (f"POLYGON(({x} {y}, {x + size} {y}, {x + size} {y + size}, {x} {y + size}, "
            f"{x} {y}))")


@pytest.fixture
def layers():
    added = []

    def make(name, rows, field="pays_code"):
        layer = QgsVectorLayer(f"Polygon?crs=EPSG:2975&field={field}:string", name, "memory")
        features = []
        for code, wkt in rows:
            feature = QgsFeature(layer.fields())
            feature.setGeometry(QgsGeometry.fromWkt(wkt))
            feature.setAttribute(field, code)
            features.append(feature)
        assert layer.dataProvider().addFeatures(features)
        QgsProject.instance().addMapLayer(layer)
        added.append(layer.id())
        return layer

    yield make
    QgsProject.instance().removeMapLayers(added)


def _run(layer, reference, **overrides):
    arguments = {"layer_id": layer.id(), "reference_layer_id": reference.id(),
                 "reference_field": "pays_code", "code_field": "pays_code", "level": "group"}
    arguments.update(overrides)
    return run_now(evaluate_landcover(**arguments))


def test_matrice_et_accord(layers):
    # OBIA : moitié ouest « 2 » (100 x 100 m), moitié est « 0 » (100 x 100 m).
    obia = layers("obia", [("2", _square(0, 0, 100)), ("0", _square(100, 0, 100))])
    # Référence : 2.1.1 sur 0..150 (déborde sur l'indéterminé), 3.1.5 sur 150..200.
    reference = layers("reference", [
        ("2.1.1", f"POLYGON(({X0} {Y0}, {X0 + 150} {Y0}, {X0 + 150} {Y0 + 100}, "
                  f"{X0} {Y0 + 100}, {X0} {Y0}))"),
        ("3.1.5", f"POLYGON(({X0 + 150} {Y0}, {X0 + 200} {Y0}, {X0 + 200} {Y0 + 100}, "
                  f"{X0 + 150} {Y0 + 100}, {X0 + 150} {Y0}))"),
    ])
    result = _run(obia, reference)
    data = result.data
    assert data["classes"] == ["0", "2", "3"]
    # Surfaces ellipsoïdales ≈ planes à 0,05 % près à La Réunion.
    assert data["matrix_ha"]["2"]["2"] == pytest.approx(1.0, rel=1e-3)
    assert data["matrix_ha"]["0"]["2"] == pytest.approx(0.5, rel=1e-3)
    assert data["matrix_ha"]["0"]["3"] == pytest.approx(0.5, rel=1e-3)
    assert data["overall_agreement"] == pytest.approx(1.0)
    assert data["undetermined_share"] == pytest.approx(0.5, rel=1e-3)
    assert data["per_class"]["2"]["precision"] == pytest.approx(1.0)
    assert "ellipsoïdale" in data["area_method"]
    assert any("limites" in w for w in result.warnings)


def test_niveau_code_et_desaccord(layers):
    obia = layers("obia", [("2", _square(0, 0, 100))])
    reference = layers("reference", [("2.1.1", _square(0, 0, 100))])
    data = _run(obia, reference, level="code").data
    assert data["overall_agreement"] == pytest.approx(0.0)       # « 2 » ≠ « 2.1.1 »
    assert data["per_class"]["2.1.1"]["recall"] == 0.0


def test_reference_hors_nomenclature_refusee(layers):
    obia = layers("obia", [("2", _square(0, 0, 100))])
    reference = layers("reference", [("canne", _square(0, 0, 100))])
    with pytest.raises(ToolError, match="hors nomenclature"):
        _run(obia, reference)


def test_reference_avec_recouvrements_signalee(layers):
    obia = layers("obia", [("2", _square(0, 0, 100))])
    reference = layers("reference", [("2.1.1", _square(0, 0, 100)),
                                     ("2.1.1", _square(50, 0, 100))])
    result = _run(obia, reference)
    assert any("comptées deux fois" in w for w in result.warnings)
