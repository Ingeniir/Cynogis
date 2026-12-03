"""Délimitation OBIA (landcover_processing/delineate.py) et contrôle des caractéristiques.

Chaîne réelle préparation → segmentation → caractéristiques → délimitation sur GeoTIFF
synthétiques. Nécessite le Python de QGIS (osgeo) et scikit-image ; ignorée sinon.

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_landcover_delineate.py)
"""
import json
import shutil
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
gdal = pytest.importorskip("osgeo.gdal")
ogr = pytest.importorskip("osgeo.ogr")
pytest.importorskip("skimage", reason="scikit-image absent : suite ignorée")

from skimage.measure import label  # noqa: E402
from test_landcover_persist import _texture  # noqa: E402
from test_persist_features import _chain  # noqa: E402
from test_persist_features import _run as _run_features  # noqa: E402

from cynogis.core.landcover import DelineationConfig  # noqa: E402
from cynogis.core.landcover_execution import (  # noqa: E402
    LandcoverCancelledError,
    LandcoverControl,
)
from cynogis.landcover_processing import delineate  # noqa: E402

FEATURE_CHECKPOINTS = [0, 10, 30, 50, 75, 85, 90, 95, 99]
DELINEATION_CHECKPOINTS = [0, 10, 30, 60, 75, 90, 99]


@pytest.fixture
def case(tmp_path):
    valid = np.ones((30, 30), bool)
    valid[0, :4] = False
    valid[20:23, 20:23] = False
    chained = _chain(tmp_path, _texture(30, 30), valid)
    features_parent = chained["out"]
    chained["feat"] = Path(_run_features(chained)["output_directory"])
    chained["out"] = tmp_path / "delineations"
    chained["out"].mkdir()
    chained["features_parent"] = features_parent
    return chained


def _delineate(case, **overrides):
    arguments = {"preparation_directory": case["prep"], "segmentation_directory": case["seg"],
                 "features_directory": case["feat"], "output_parent": case["out"]}
    arguments.update(overrides)
    return delineate.persist_delineation(**arguments)


def _units(run):
    dataset = ogr.Open(str(run / "delineation.gpkg"))
    try:
        layer = dataset.GetLayerByName(delineate.LAYER_NAME)
        rows = [(f.GetField("unit_id"), f.GetField("pixel_count"), f.GetField("area_plan_m2"),
                 f.GetGeometryRef().GetArea()) for f in layer]
        return rows
    finally:
        dataset = None


def _band(path):
    dataset = gdal.Open(str(path))
    try:
        return dataset.GetRasterBand(1).ReadAsArray()
    finally:
        dataset = None


class Recorder:
    def __init__(self, cancel_at=None):
        self.received, self.cancel_at, self.cancelled = [], cancel_at, False

    def progress(self, value):
        self.received.append(value)
        if value == self.cancel_at:
            self.cancelled = True

    def make(self, control_type):
        return control_type(on_progress=self.progress, is_cancelled=lambda: self.cancelled)


# --- Caractéristiques : contrôle coopératif ------------------------------------------------
def test_real_caracteristiques_sequence(case):
    recorder = Recorder()
    _run_features(case, control=recorder.make(LandcoverControl))
    assert recorder.received == [float(v) for v in FEATURE_CHECKPOINTS]


@pytest.mark.parametrize("cancel_at", FEATURE_CHECKPOINTS)
def test_real_caracteristiques_annulation(case, cancel_at):
    out = case["root"] / "annulation"
    out.mkdir()
    with pytest.raises(LandcoverCancelledError):
        _run_features(case, output_parent=out,
                      control=Recorder(cancel_at).make(LandcoverControl))
    assert list(out.iterdir()) == []


def test_caracteristiques_controle_de_type_incorrect(case):
    with pytest.raises(ValueError, match="LandcoverControl"):
        _run_features(case, control=object())


# --- Délimitation réelle -------------------------------------------------------------------
def test_real_delimitation_complete(case):
    recorder = Recorder()
    report = _delineate(case, control=recorder.make(LandcoverControl))
    run = Path(report["output_directory"])

    assert recorder.received == [float(v) for v in DELINEATION_CHECKPOINTS]
    assert sorted(p.name for p in run.iterdir()) == sorted(report["files"])
    assert json.loads((run / "delineation.json").read_text(encoding="utf-8")) == report
    units = _units(run)
    diagnostics = report["diagnostics"]
    assert len(units) == diagnostics["units"] <= diagnostics["input_objects"]
    assert sorted(u[0] for u in units) == list(range(1, len(units) + 1))
    for _, pixels, area, geometry_area in units:
        assert area == pixels * 0.25
        assert geometry_area == pytest.approx(area, abs=1e-6)  # polygone = pixels
    assert sum(u[2] for u in units) == pytest.approx(diagnostics["analysis_area_m2"])

    regions = _band(run / "regions.tif")
    labels = _band(case["seg"] / "segments.tif")
    assert np.array_equal(regions > 0, labels > 0)
    _, components = label(regions, background=0, connectivity=1, return_num=True)
    assert components == len(units)  # chaque unité est d'un seul tenant
    # Une unité regroupe des segments entiers.
    for segment in np.unique(labels[labels > 0]):
        assert len(np.unique(regions[labels == segment])) == 1


def test_real_sans_fusion_unites_egales_aux_segments(case):
    report = _delineate(case, config=DelineationConfig(0, 0))
    assert report["diagnostics"]["units"] == report["diagnostics"]["input_objects"]
    assert report["diagnostics"]["merged_by_similarity"] == 0


def test_real_tout_fusionner(case):
    report = _delineate(case, config=DelineationConfig(442, 0))
    # Le masque est d'un seul tenant (4 voisins) : une seule unité.
    assert report["diagnostics"]["units"] == 1


def test_real_surface_minimale_respectee(case):
    report = _delineate(case, config=DelineationConfig(0, 20))
    run = Path(report["output_directory"])
    assert all(area >= 20 for _, _, area, _ in _units(run))
    assert report["diagnostics"]["isolated_small_units"] == 0


# --- Refus ---------------------------------------------------------------------------------
def test_refus_caracteristiques_d_autres_sources(case):
    other = case["root"] / "autre_seg"
    shutil.copytree(case["seg"], other)
    manifest = other / "segmentation.json"
    manifest.write_text(manifest.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    with pytest.raises(ValueError):
        _delineate(case, segmentation_directory=other)
    assert list(case["out"].iterdir()) == []


def test_refus_table_alteree(case):
    path = case["feat"] / "edges.npy"
    path.write_bytes(path.read_bytes() + b"\0")
    with pytest.raises(ValueError, match=r"edges.npy"):
        _delineate(case)
    assert list(case["out"].iterdir()) == []


def test_refus_sources_identiques(case):
    with pytest.raises(ValueError, match="distinctes"):
        _delineate(case, features_directory=case["seg"])


# --- Annulation et échecs ------------------------------------------------------------------
@pytest.mark.parametrize("cancel_at", DELINEATION_CHECKPOINTS)
def test_real_annulation_a_chaque_checkpoint(case, cancel_at):
    with pytest.raises(LandcoverCancelledError):
        _delineate(case, control=Recorder(cancel_at).make(LandcoverControl))
    assert list(case["out"].iterdir()) == []


def test_double_echec_de_vectorisation_nettoie(case, monkeypatch):
    keep = case["out"] / "keep.txt"
    keep.write_text("conserver", encoding="utf-8")

    def failing(*args, **kwargs):
        raise OSError("vectorisation simulée en échec")

    monkeypatch.setattr(delineate, "_write_units", failing)
    with pytest.raises(OSError, match="vectorisation simulée"):
        _delineate(case)
    assert list(case["out"].iterdir()) == [keep]


def test_double_unite_morcelee_refusee(case, monkeypatch):
    real = delineate._write_units
    monkeypatch.setattr(delineate, "_write_units", lambda *a: real(*a) + 1)
    with pytest.raises(RuntimeError, match="seul tenant"):
        _delineate(case)
    assert list(case["out"].iterdir()) == []


# --- NDVI moyen par unité ------------------------------------------------------------------
def test_real_ndvi_moyen_par_unite(tmp_path):
    from test_landcover_persist import GRID, _full_aoi, _wkt

    from cynogis.core.landcover import PreparationConfig
    from cynogis.landcover_processing import persist
    from cynogis.landcover_processing.prepare import prepare_native_inputs

    height = width = 30
    rgb = _texture(height, width)
    nir = np.where(np.arange(height)[:, None] < 15, 220, 40).astype(np.uint8).repeat(width, 1)
    source = tmp_path / "irc.tif"
    dataset = gdal.GetDriverByName("GTiff").Create(str(source), width, height, 4, gdal.GDT_Byte)
    try:
        dataset.SetGeoTransform(GRID)
        dataset.SetProjection(_wkt())
        for index, band in enumerate((rgb[..., 0], rgb[..., 1], rgb[..., 2], nir)):
            dataset.GetRasterBand(index + 1).WriteArray(band)
    finally:
        dataset.Close()
    for name in ("preparations", "segmentations", "features", "delineations"):
        (tmp_path / name).mkdir()
    prep = Path(prepare_native_inputs(
        raster_path=source, aoi_wkb=_full_aoi(height, width), aoi_crs_wkt=_wkt(),
        rgb_bands=[1, 2, 3], nir_band=4, output_parent=tmp_path / "preparations",
        config=PreparationConfig(validity_policy="respect_source_masks"),
        source_label="ortho de test", acquisition_date="2022-06-30",
    )["output_directory"])
    seg = Path(persist.persist_segmentation(
        preparation_directory=prep, output_parent=tmp_path / "segmentations")["output_directory"])
    case = {"prep": prep, "seg": seg, "out": tmp_path / "features"}
    case["feat"] = Path(_run_features(case)["output_directory"])
    case["out"] = tmp_path / "delineations"

    report = _delineate(case)
    run = Path(report["output_directory"])
    assert report["ndvi"]["field"] == "ndvi_mean"
    assert report["ndvi"]["units_without_ndvi"] == 0
    assert "nir" in report["inputs_sha256"]
    # Traçabilité : champs de preparation.json recopiés, millésime dans la provenance.
    prep_trace = json.loads((prep / "preparation.json").read_text(encoding="utf-8")
                            )["traceability"]
    assert prep_trace["ortho"]["method"] == "sha256"
    assert prep_trace["acquisition_date"] == "2022-06-30"
    saved = json.loads((run / "delineation.json").read_text(encoding="utf-8"))
    for key in ("ortho", "source_label", "acquisition_date"):
        assert saved["traceability"][key] == prep_trace[key]
    assert saved["traceability"]["plugin_version"]
    assert "scipy" in saved["versions"] and "numpy" in saved["versions"]

    regions = _band(run / "regions.tif")
    red = rgb[..., 0].astype(float)
    pixel_ndvi = (nir - red) / (nir + red)
    dataset = ogr.Open(str(run / "delineation.gpkg"))
    try:
        layer = dataset.GetLayerByName(delineate.LAYER_NAME)
        values = {f.GetField("unit_id"): f.GetField("ndvi_mean") for f in layer}
        layer.ResetReading()
        assert all(f.GetField("provenance").endswith("ortho millésime 2022") for f in layer)
    finally:
        dataset = None
    assert len(values) == report["diagnostics"]["units"]
    for unit, value in values.items():
        assert value == pytest.approx(pixel_ndvi[regions == unit].mean())
        assert -1 <= value <= 1


def test_real_sans_pir_pas_de_ndvi(case):
    report = _delineate(case)
    assert report["ndvi"] is None
    dataset = ogr.Open(str(Path(report["output_directory"]) / "delineation.gpkg"))
    try:
        layer = dataset.GetLayerByName(delineate.LAYER_NAME)
        assert layer.GetLayerDefn().GetFieldIndex("ndvi_mean") == -1
    finally:
        dataset = None


# --- Classification proposée --------------------------------------------------------------
def _fields(run):
    dataset = ogr.Open(str(run / "delineation.gpkg"))
    try:
        layer = dataset.GetLayerByName(delineate.LAYER_NAME)
        names = [layer.GetLayerDefn().GetFieldDefn(i).GetName()
                 for i in range(layer.GetLayerDefn().GetFieldCount())]
        rows = [{name: f.GetField(name) for name in names} for f in layer]
        return names, rows
    finally:
        dataset = None


def test_real_classification_proposee(case):
    from cynogis.core.landscape import BY_CODE, GROUPS

    report = _delineate(case)
    names, rows = _fields(Path(report["output_directory"]))
    assert {"pays_code", "pays_lib", "pays_grp", "pays_detail", "score", "statut",
            "regle", "provenance", "brightness", "exg", "saturation", "texture"} <= set(names)
    classification = report["classification"]
    assert classification["rules"]["name"] == "grands_postes"
    assert report["scope"] == "classified_delineation"
    validity = report["validity"]
    assert classification["status"] == validity["unit_status"]
    assert validity["parameters"]["pixel_size_m"] == report["pixel_size_m"]
    assert validity["parameters"]["smoothing_m"] is not None     # lu dans segmentation.json
    assert validity["in_domain"] == (not validity["gaps"])
    saved = json.loads((Path(report["output_directory"]) / "delineation.json").read_text(
        encoding="utf-8"))
    assert saved["validity"] == validity
    assert saved["traceability"]["acquisition_date"] is None          # millésime non fourni
    assert len(classification["rules"]["sha256"]) == 64
    for row in rows:
        item = BY_CODE[row["pays_code"]]
        assert row["pays_lib"] == item.label and row["pays_grp"] == GROUPS[item.group]
        expected = "proposé" if row["regle"] is None else report["validity"]["unit_status"]
        assert row["statut"] == expected and row["pays_detail"] is None
        assert "expérimental" in row["provenance"]
        assert row["provenance"].endswith("ortho millésime inconnu")
        if row["pays_code"] == "0":
            assert row["score"] is None and row["regle"] is None
        else:
            assert 0 <= row["score"] <= 1 and row["regle"]
    by_code = classification["by_code"]
    assert sum(v["units"] for v in by_code.values()) == len(rows)
    assert sum(v["area_plan_m2"] for v in by_code.values()) == pytest.approx(
        report["diagnostics"]["analysis_area_m2"])


def test_real_regles_personnalisees(case, tmp_path):
    rules = tmp_path / "regles.json"
    rules.write_text(json.dumps({
        "schema_version": 1, "name": "tout_artificialise", "version": "2", "status": "essai",
        "default_code": "0", "scales": {"brightness": 50},
        "validity": {"calibration_area": "essai", "pixel_size_m": {"min": 0, "max": 100},
                     "target_segment_area_m2": {"min": 0, "max": 1e9},
                     "smoothing_m": {"min": 0, "max": 20},
                     "color_distance_max": {"min": 0, "max": 442},
                     "min_mapping_area_m2": {"min": 0, "max": 1e9},
                     "crs": ["EPSG:2975", "EPSG:4471"]},
        "rules": [{"id": "tout", "code": "1", "all": [{"feature": "brightness", "min": 0}]}],
    }), encoding="utf-8")
    report = _delineate(case, rules_path=rules)
    _, rows = _fields(Path(report["output_directory"]))
    assert {row["pays_code"] for row in rows} == {"1"}
    assert {row["regle"] for row in rows} == {"tout"}
    assert report["classification"]["rules"]["file"] == str(rules)
    assert list(report["classification"]["by_code"]) == ["1"]
