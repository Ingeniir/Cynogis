"""Lot 9 : simplify_landcover (CREATE, job Processing) contre de vraies couvertures.

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_landcover_simplify.py)

Vrai registre, vrai Dispatcher, vrai ProcessingExecutor : native:coveragesimplify et
native:coveragevalidate tournent dans des QgsTask. Projet enregistré dans tmp_path, donc
sorties dans <tmp>/projet/mcp_outputs ; repli ~/.cynogis redirigé. Tous les contrôles
(surfaces, topologie, attributs) sont recalculés ici indépendamment de l'outil.

Jeux de données :
- A : couverture synthétique en escalier (pixel 0,5 m) polygonisée par GDAL comme une vraie
  délimitation : frontières en marches, jonctions en T, contour extérieur en escalier,
  îlot d'un pixel, unité en L, enclave d'une autre classe, attribut accentué ;
- vecteurs construits à la main : recouvrement (refus), trou étroit préexistant ;
- copies réelles (ignorées si absentes, jamais modifiées sur place) :
  delineation_cjo6o7v7 (classée, 1 m) = cas B ; delineation__rfn4qt8 (non classée) = S6 ;
  delineation_57pgfd6d (0,5 m) + pays_code ajouté dans la copie = défauts créés (S5 b).
  Sous le lanceur (HOME isolé) : CYNOGIS_OBIA_REAL_DATA=<...>/test_delimitation/mcp_outputs/obia.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import time
from pathlib import Path

import pytest
from _pyqgis_abi import skip_if_foreign_pyqgis

skip_if_foreign_pyqgis(pytest)
pytest.importorskip("qgis.core", exc_type=ImportError)
np = pytest.importorskip("numpy")
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from qgis.core import (  # noqa: E402
    Qgis,
    QgsApplication,
    QgsDistanceArea,
    QgsGeometry,
    QgsProcessingContext,
    QgsProcessingFeedback,
    QgsProject,
    QgsVectorLayer,
)
from qgis.PyQt.QtCore import QCoreApplication  # noqa: E402

_QGS = QgsApplication.instance()
if _QGS is None:
    _QGS = QgsApplication([], True)
    _QGS.initQgis()

from qgis.analysis import QgsNativeAlgorithms  # noqa: E402

_REGISTRY = QgsApplication.processingRegistry()
if _REGISTRY.algorithmById("native:coveragesimplify") is None:
    _NATIVE = QgsNativeAlgorithms()        # référence gardée : le fournisseur vit avec le module
    _REGISTRY.addProvider(_NATIVE)

from osgeo import gdal, ogr, osr  # noqa: E402

import cynogis.plugin as plugin_mod  # noqa: E402
from cynogis.bridge.protocol import PROTOCOL_VERSION, decode_request  # noqa: E402
from cynogis.core.audit import AuditLog  # noqa: E402
from cynogis.core.dispatcher import Dispatcher  # noqa: E402
from cynogis.core.policy import PermissionPolicy  # noqa: E402
from cynogis.core.registry import ToolRegistry  # noqa: E402
from cynogis.tools import outputs as outputs_mod  # noqa: E402
from cynogis.tools.tasks import ProcessingExecutor  # noqa: E402

simplify_mod = pytest.importorskip("cynogis.tools.landcover_simplify",
                                   reason="module du Lot 9 absent")

gdal.UseExceptions()
ogr.UseExceptions()
osr.UseExceptions()

TOOL = "simplify_landcover"
X0, Y0, PIXEL, SIZE = 341000.0, 7642400.0, 0.5, 40
# Le lanceur isole HOME : CYNOGIS_OBIA_REAL_DATA désigne le dossier obia réel (lecture seule).
REAL = Path(os.environ.get("CYNOGIS_OBIA_REAL_DATA") or Path.home() / "Documents" / "QGIS"
            / "test_delimitation" / "mcp_outputs" / "obia")
CLASSES = {1: "2", 2: "3", 3: "1", 4: "5", 5: "3", 6: "2", 7: "4"}
REL = 1e-6


# --- Données -------------------------------------------------------------------------------
def labels() -> np.ndarray:
    """Grille 40 x 40 (ligne 0 en haut). 0 = hors périmètre (coin coupé en escalier)."""
    grid = np.zeros((SIZE, SIZE), np.int32)
    for r in range(SIZE):
        for c in range(SIZE):
            if r + c > 70:
                continue
            if r < 20:
                grid[r, c] = 1 if c < 10 + r // 2 else 2       # frontière en marches
            elif c < 15:
                grid[r, c] = 6                                  # même classe que 1
            elif r >= 30 and c >= 25:
                grid[r, c] = 7
            else:
                grid[r, c] = 3                                  # unité en L
    grid[5:8, 3:6] = 5                                          # enclave d'une autre classe
    grid[10, 30] = 4                                            # îlot d'un pixel
    return grid


def srs(epsg=2975):
    reference = osr.SpatialReference()
    reference.ImportFromEPSG(epsg)
    return reference


def new_gpkg(path: Path, epsg=2975):
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(str(path))
    layer = ds.CreateLayer("delineation", srs(epsg), ogr.wkbPolygon)
    layer.CreateField(ogr.FieldDefn("unit_id", ogr.OFTInteger))
    layer.CreateField(ogr.FieldDefn("pays_code", ogr.OFTString))
    layer.CreateField(ogr.FieldDefn("libelle", ogr.OFTString))
    return ds, layer


def manifest(directory: Path, pixel=PIXEL, status="complete") -> None:
    (directory / "delineation.json").write_text(json.dumps(
        {"schema_version": 1, "status": status, "pixel_size_m": pixel,
         "layer_name": "delineation"}), encoding="utf-8")


def coverage_a(directory: Path, classified=True, with_manifest=True) -> Path:
    """Couverture A polygonisée par GDAL (comme delineate_landcover)."""
    directory.mkdir(parents=True)
    grid = labels()
    raster = gdal.GetDriverByName("MEM").Create("", SIZE, SIZE, 1, gdal.GDT_Int32)
    raster.SetGeoTransform((X0, PIXEL, 0.0, Y0, 0.0, -PIXEL))
    raster.SetProjection(srs().ExportToWkt())
    band = raster.GetRasterBand(1)
    band.WriteArray(grid)
    path = directory / "delineation.gpkg"
    ds, layer = new_gpkg(path)
    gdal.Polygonize(band, band, layer, 0, [], callback=None)
    for feature in layer:
        unit = feature.GetField("unit_id")
        if classified:
            feature.SetField("pays_code", CLASSES[unit])
        feature.SetField("libelle", f"unité n°{unit} — forêt")
        layer.SetFeature(feature)
    if not classified:
        layer.DeleteField(layer.GetLayerDefn().GetFieldIndex("pays_code"))
    del layer, ds                                   # fermeture : écriture sur disque
    if with_manifest:
        manifest(directory)
    return path


def coverage_from_wkt(directory: Path, rows) -> Path:
    """Couverture construite à la main : [(unit_id, pays_code, wkt EPSG:2975)]."""
    directory.mkdir(parents=True)
    path = directory / "delineation.gpkg"
    ds, layer = new_gpkg(path)
    for unit, code, wkt in rows:
        feature = ogr.Feature(layer.GetLayerDefn())
        feature.SetField("unit_id", unit)
        feature.SetField("pays_code", code)
        feature.SetField("libelle", "construit")
        feature.SetGeometry(ogr.CreateGeometryFromWkt(wkt))
        layer.CreateFeature(feature)
    del layer, ds                                   # fermeture : écriture sur disque
    manifest(directory)
    return path


def rect(x0, y0, x1, y1, extra=()):
    """Rectangle décalé de (X0, Y0) en EPSG:2975, sommets supplémentaires sur les bords."""
    points = [(x0, y0), *[(x, y0) for x in extra], (x1, y0), (x1, y1),
              *[(x, y1) for x in reversed(extra)], (x0, y1), (x0, y0)]
    return "POLYGON((" + ",".join(f"{X0 + x} {Y0 + y}" for x, y in points) + "))"


def copy_real(run: str, tmp_path: Path) -> Path:
    source = REAL / run
    if not (source / "delineation.gpkg").is_file():
        pytest.skip(f"délimitation réelle absente : {source}")
    target = tmp_path / run
    shutil.copytree(source, target)
    return target / "delineation.gpkg"


def add_pays_code(path: Path, code="2") -> None:
    ds = ogr.Open(str(path), update=1)
    layer = ds.GetLayer(0)
    layer.CreateField(ogr.FieldDefn("pays_code", ogr.OFTString))
    for feature in layer:
        feature.SetField("pays_code", code)
        layer.SetFeature(feature)
    ds = None


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# --- Harnais -------------------------------------------------------------------------------
def spin(condition, timeout=120.0) -> bool:
    deadline = time.monotonic() + timeout
    while not condition() and time.monotonic() < deadline:
        QCoreApplication.processEvents()
        time.sleep(0.005)
    return condition()


class Env:
    def __init__(self, root: Path):
        self.root = root
        self.project_dir = root / "projet"
        self.project_dir.mkdir()
        self.mcp = self.project_dir / "mcp_outputs"
        registry = ToolRegistry()
        for module in plugin_mod.TOOL_MODULES:
            registry.register_module(module)
        self.executor = ProcessingExecutor()
        self.dispatcher = Dispatcher(registry, policy=PermissionPolicy(),
                                     audit=AuditLog(root / "audit"), executor=self.executor)

    def request(self, method, **params):
        raw = {"v": PROTOCOL_VERSION, "id": "1", "token": "t", "method": method,
               "params": params}
        return self.dispatcher.dispatch(decode_request(json.dumps(raw).encode()))

    def call(self, method, **params):
        """Appel complet : suit le job jusqu'à la réponse finale."""
        response = self.request(method, **params)
        if response.job_id is None:
            return response
        box = {}

        def done():
            box["r"] = self.request("get_job_status", job_id=response.job_id)
            return box["r"].job_id is None

        assert spin(done), "job non terminé"
        return box["r"]

    def load(self, path: Path, name="delineation") -> QgsVectorLayer:
        layer = QgsVectorLayer(f"{path}|layername={path_layer(path)}", name, "ogr")
        assert layer.isValid(), path
        QgsProject.instance().addMapLayer(layer)
        return layer

    def outputs(self) -> list[str]:
        return sorted(p.name for p in self.mcp.glob("*")) if self.mcp.is_dir() else []

    def simplified_layers(self) -> list[str]:
        return [lay.name() for lay in QgsProject.instance().mapLayers().values()
                if "_simplifiee" in lay.name()]


def path_layer(path: Path) -> str:
    ds = ogr.Open(str(path))
    name = ds.GetLayer(0).GetName()
    ds = None
    return name


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(outputs_mod, "FALLBACK_DIR", tmp_path / "fallback" / "mcp_outputs")
    project = QgsProject.instance()
    before = set(project.mapLayers())
    environment = Env(tmp_path)
    project.setFileName(str(environment.project_dir / "projet.qgz"))
    try:
        yield environment
    finally:
        for handle in list(environment.executor._active):
            environment.executor.cancel(handle)
        assert spin(lambda: not environment.executor._active, 30), "tâche non arrêtée"
        project.removeMapLayers(list(set(project.mapLayers()) - before))
        root = project.layerTreeRoot()
        group = root.findGroup(outputs_mod.GROUP)
        if group is not None:
            root.removeChildNode(group)
        project.setFileName("")


# --- Contrôles indépendants ----------------------------------------------------------------
def ellipsoidal(layer: QgsVectorLayer) -> QgsDistanceArea:
    da = QgsDistanceArea()
    da.setSourceCrs(layer.crs(), QgsProject.instance().transformContext())
    da.setEllipsoid("GRS80")
    return da


def area(da, geometry) -> float:
    return da.convertAreaMeasurement(da.measureArea(geometry), Qgis.AreaUnit.SquareMeters)


def by_class(layer) -> dict[str, float]:
    da, groups = ellipsoidal(layer), {}
    for feature in layer.getFeatures():
        groups.setdefault(str(feature["pays_code"]), []).append(feature.geometry())
    return {code: area(da, QgsGeometry.unaryUnion(geoms)) for code, geoms in groups.items()}


def union(layer) -> QgsGeometry:
    return QgsGeometry.unaryUnion([f.geometry() for f in layer.getFeatures()])


def units(layer) -> dict[int, dict]:
    names = [f.name() for f in layer.fields() if f.name() != "fid"]
    return {f["unit_id"]: {n: f[n] for n in names} for f in layer.getFeatures()}


def vertices(layer) -> int:
    return sum(sum(1 for _ in f.geometry().vertices()) for f in layer.getFeatures())


def coverage_validate(layer, gap=0.0) -> bool:
    algorithm = _REGISTRY.createAlgorithmById("native:coveragevalidate")
    results, ok = algorithm.run({"INPUT": layer, "GAP_WIDTH": gap, "INVALID_EDGES": "memory:"},
                                QgsProcessingContext(), QgsProcessingFeedback())
    assert ok
    return bool(results["IS_VALID"])


def output_layer(response) -> QgsVectorLayer:
    layer = QgsProject.instance().mapLayer(response.data["layer"]["layer_id"])
    assert layer is not None and layer.isValid()
    return layer


def output_file(response) -> Path:
    return Path(response.data["layer"]["path"].split("|")[0])


def nothing_created(env, before_outputs) -> None:
    assert env.outputs() == before_outputs
    assert env.simplified_layers() == []


# --- S1 : couche distincte, brute intacte, sans écrasement, hors purge ---------------------
def test_s1_couche_distincte_brute_intacte_sans_ecrasement(env, tmp_path):
    raw_path = coverage_a(tmp_path / "run_a")
    raw = env.load(raw_path)
    fingerprint = sha256(raw_path)
    raw_units = units(raw)

    first = env.call(TOOL, layer_id=raw.id())
    assert first.ok, first.error
    second = env.call(TOOL, layer_id=raw.id())
    assert second.ok, second.error

    assert output_file(first).name == "delineation_simplifiee.gpkg"
    assert output_file(second).name == "delineation_simplifiee_2.gpkg"
    for response in (first, second):
        path = output_file(response)
        assert path.parent == env.mcp                 # livrable : mcp_outputs, pas obia/
        assert response.data["source_layer_id"] == raw.id()
        assert response.audit_id
        node = QgsProject.instance().layerTreeRoot().findLayer(response.data["layer"]["layer_id"])
        assert node.parent().name() == outputs_mod.GROUP
    assert sha256(raw_path) == fingerprint            # brute intacte à l'octet
    assert units(raw) == raw_units
    assert first.data["tolerance_px"] == pytest.approx(1.0)        # défaut : 1 pixel
    assert first.data["tolerance_m"] == pytest.approx(PIXEL)
    assert first.data["gap_width_m"] == pytest.approx(0.5 * PIXEL)
    manifest_sha = sha256(raw_path.parent / "delineation.json")
    for response in (first, second):                  # sidecar de traçabilité, un par sortie
        sidecar = output_file(response).with_suffix(".simplification.json")
        record = json.loads(sidecar.read_text(encoding="utf-8"))
        assert record["delineation_json_sha256"] == manifest_sha
        assert record["topology_ok"] is response.data["topology_ok"]
        assert record["tolerance_m"] == pytest.approx(PIXEL)
        assert record["plugin_version"] and record["source"]["path"]

    listed = env.call("list_landcover_outputs")       # hors périmètre de la purge
    assert listed.ok, listed.error
    assert all("_simplifiee" not in r["path"] for r in listed.data["runs"])


# --- S2 : entités et attributs --------------------------------------------------------------
def test_s2_memes_unites_memes_attributs(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    response = env.call(TOOL, layer_id=raw.id())
    assert response.ok, response.error
    simplified = output_layer(response)

    assert simplified.featureCount() == raw.featureCount() == len(CLASSES)
    assert units(simplified) == units(raw)            # accents, types et NULL compris
    for feature in simplified.getFeatures():
        geometry = feature.geometry()
        assert not geometry.isNull() and not geometry.isEmpty(), feature["unit_id"]
    data = response.data["units"]
    assert data["raw"] == data["simplified"] == len(CLASSES)
    assert data["missing"] == data["added"] == data["attributes_changed"] == []
    assert response.data["layer"]["feature_count"] == len(CLASSES)


# --- S3 : surface totale et contour ---------------------------------------------------------
def test_s3_contour_preserve_surface_totale_inchangee(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    response = env.call(TOOL, layer_id=raw.id(), tolerance_m=4 * PIXEL)
    assert response.ok, response.error
    simplified = output_layer(response)

    total = response.data["total"]
    assert total["preserved"] is True
    assert total["simplified_m2"] == pytest.approx(total["raw_m2"], rel=REL)
    da = ellipsoidal(raw)
    raw_union, new_union = union(raw), union(simplified)
    reference = area(da, raw_union)
    assert total["raw_m2"] == pytest.approx(reference, rel=REL)
    assert area(da, new_union) == pytest.approx(reference, rel=REL)
    assert area(da, raw_union.symDifference(new_union)) < REL * reference
    assert not any("Surface totale modifiée" in w for w in response.warnings)


def test_s3_temoin_sans_preservation_du_contour(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    response = env.call(TOOL, layer_id=raw.id(), tolerance_m=4 * PIXEL,
                        preserve_boundary=False)
    assert response.ok, response.error
    total = response.data["total"]
    assert response.data["preserve_boundary"] is False
    assert total["preserved"] is False                # contour en escalier lissé
    assert total["simplified_m2"] != pytest.approx(total["raw_m2"], rel=REL)


# --- S4 : écart par classe et area_method ---------------------------------------------------
def test_s4_ecarts_par_classe_recalcules(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    response = env.call(TOOL, layer_id=raw.id(), tolerance_m=2 * PIXEL)
    assert response.ok, response.error
    simplified = output_layer(response)

    expected_raw, expected_new = by_class(raw), by_class(simplified)
    classes = response.data["areas_by_class"]
    assert set(classes) == set(CLASSES.values())
    for code, row in classes.items():
        assert row["raw_m2"] == pytest.approx(expected_raw[code], rel=REL), code
        assert row["simplified_m2"] == pytest.approx(expected_new[code], rel=REL), code
        assert row["delta_m2"] == pytest.approx(row["simplified_m2"] - row["raw_m2"],
                                                abs=1e-9)
        assert row["delta_pct"] == pytest.approx(100 * row["delta_m2"] / row["raw_m2"])
    flagged = sorted(c for c, r in classes.items() if abs(r["delta_pct"]) > 2)
    assert sorted(response.data["classes_over_2pct"]) == flagged
    total_delta = response.data["total"]["simplified_m2"] - response.data["total"]["raw_m2"]
    assert math.fsum(r["delta_m2"] for r in classes.values()) == pytest.approx(
        total_delta, abs=1e-6)
    assert "ellipsoïdale" in response.data["area_method"]
    assert "projetée" in response.data["area_method"]


# --- S5 : topologie --------------------------------------------------------------------------
def test_s5_topologie_valide_recoupee(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    response = env.call(TOOL, layer_id=raw.id())
    assert response.ok, response.error
    simplified = output_layer(response)

    assert response.data["topology_ok"] is True
    assert response.data["defects_created"] == 0
    assert response.data["nodes_inserted"] > 0        # jonctions en T de la polygonisation
    assert coverage_validate(simplified) is True      # ni recouvrement ni limite disjointe
    da = ellipsoidal(simplified)
    parts = math.fsum(area(da, f.geometry()) for f in simplified.getFeatures())
    assert parts == pytest.approx(area(da, union(simplified)), rel=REL)   # aucun recouvrement


def test_s5_couverture_brute_avec_recouvrement_refusee(env, tmp_path):
    path = coverage_from_wkt(tmp_path / "chevauchement", [
        (1, "2", rect(0, 0, 10, 10)),
        (2, "3", rect(9, 0, 20, 10)),                 # 1 m de recouvrement
    ])
    raw = env.load(path)
    before = env.outputs()
    response = env.call(TOOL, layer_id=raw.id())
    assert not response.ok
    assert response.error["code"] == "INVALID_GEOMETRY", response.error
    assert response.error["details"]["units_with_invalid_edges"] >= 1
    nothing_created(env, before)


def test_s5a_trou_etroit_preexistant_hors_topology_ok(env, tmp_path):
    """Trou de 0,1 m (< gap_width 0,25 m) déjà présent dans la brute."""
    path = coverage_from_wkt(tmp_path / "trou_etroit", [
        (1, "2", rect(0, 0, 5, 10)),
        (2, "3", rect(5.1, 0, 10, 10)),
        (3, "1", rect(0, -1, 10, 0, extra=(5, 5.1))),
        (4, "1", rect(0, 10, 10, 11, extra=(5, 5.1))),
    ])
    raw = env.load(path)
    response = env.call(TOOL, layer_id=raw.id())
    assert response.ok, response.error
    assert response.data["defects_preexisting"] >= 1
    assert response.data["defects_created"] == 0
    assert response.data["topology_ok"] is True
    assert any("Défauts préexistants" in w for w in response.warnings)
    output_layer(response)                            # couche produite


def test_s5b_defaut_cree_par_la_simplification(env, tmp_path):
    """Défaut CRÉÉ par la simplification (topology_ok=false, couche conservée).

    Non reproductible sur la couverture synthétique A : une grille de pixels ne produit pas
    de construction qui fasse apparaître de façon déterministe un trou plus étroit qu'un
    demi-pixel après coveragesimplify. Couvert par une copie réelle (arbitrage du manager) :
    delineation_57pgfd6d (0,5 m), 3 unités en défaut à 1 px mesurées par le dev. Couche non
    classée : pays_code ajouté dans la COPIE, l'original n'est jamais modifié."""
    path = copy_real("delineation_57pgfd6d", tmp_path)
    add_pays_code(path)
    raw = env.load(path)
    response = env.call(TOOL, layer_id=raw.id())
    assert response.ok, response.error
    assert response.data["defects_preexisting"] == 0
    assert response.data["defects_created"] == 3
    assert response.data["topology_ok"] is False
    assert any("Défauts créés" in w for w in response.warnings)
    assert output_layer(response).featureCount() == raw.featureCount()   # couche conservée


# --- S6 : couche non issue de delineate_landcover --------------------------------------------
@pytest.mark.parametrize("case", ["sans_manifeste", "manifeste_incomplet",
                                  "manifeste_illisible", "sans_pays_code"])
def test_s6_refus_couche_non_conforme(env, tmp_path, case):
    directory = tmp_path / case
    path = coverage_a(directory, classified=case != "sans_pays_code",
                      with_manifest=case not in ("sans_manifeste", "manifeste_illisible"))
    if case == "manifeste_incomplet":
        manifest(directory, status="running")
    if case == "manifeste_illisible":
        (directory / "delineation.json").write_text("{tronqué", encoding="utf-8")
    raw = env.load(path)
    before = env.outputs()
    response = env.call(TOOL, layer_id=raw.id())
    assert not response.ok
    assert response.error["code"] == "INVALID_PARAMS", response.error
    nothing_created(env, before)


def test_s6_delimitation_reelle_non_classee_refusee(env, tmp_path):
    raw = env.load(copy_real("delineation__rfn4qt8", tmp_path))
    before = env.outputs()
    response = env.call(TOOL, layer_id=raw.id())
    assert response.error["code"] == "INVALID_PARAMS", response.error
    assert "pays_code" in response.error["message"]
    nothing_created(env, before)


def test_s6_couche_inconnue(env):
    response = env.call(TOOL, layer_id="inconnue_123")
    assert response.error["code"] == "LAYER_NOT_FOUND", response.error


# --- S7 : algorithme absent -----------------------------------------------------------------
@pytest.mark.parametrize("attribute", ["SIMPLIFY", "VALIDATE"])
def test_s7_algorithme_absent_erreur_claire(env, tmp_path, monkeypatch, attribute):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    monkeypatch.setattr(simplify_mod, attribute, "native:absent_de_cette_version")
    before = env.outputs()
    response = env.call(TOOL, layer_id=raw.id())
    assert response.error["code"] == "ALGORITHM_NOT_ALLOWED", response.error
    message = response.error["message"]
    assert "QGIS" in message and "GEOS" in message and "3.36" in message
    nothing_created(env, before)


# --- S8 : tolérance et SCR ------------------------------------------------------------------
@pytest.mark.parametrize("tolerance", [0, -1, 10 * PIXEL + 0.01, 1e9])
def test_s8_tolerance_hors_bornes(env, tmp_path, tolerance):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    before = env.outputs()
    response = env.call(TOOL, layer_id=raw.id(), tolerance_m=tolerance)
    assert response.error["code"] == "INVALID_PARAMS", response.error
    nothing_created(env, before)


def test_s8_borne_haute_acceptee(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    response = env.call(TOOL, layer_id=raw.id(), tolerance_m=10 * PIXEL)
    assert response.ok, response.error
    assert response.data["tolerance_px"] == pytest.approx(10.0)


@pytest.mark.parametrize("with_manifest", [True, False])
def test_s8_couche_en_4326_refusee_sans_sortie(env, tmp_path, with_manifest):
    """Jamais de surface en géographique ; code relevé dans tools/common.py::area_m2.
    Le contrôle du SCR passe avant celui du manifeste (correctif qnvtk)."""
    source = coverage_a(tmp_path / "run_a")
    directory = tmp_path / "run_4326"
    directory.mkdir()
    gdal.VectorTranslate(str(directory / "delineation.gpkg"), str(source),
                         dstSRS="EPSG:4326", reproject=True)
    if with_manifest:
        manifest(directory)
    raw = env.load(directory / "delineation.gpkg")
    assert raw.crs().isGeographic()
    before = env.outputs()
    response = env.call(TOOL, layer_id=raw.id())
    assert response.error["code"] == "CRS_GEOGRAPHIC", response.error
    nothing_created(env, before)                      # refus AVANT toute sortie


# --- S9 : job, BUSY, annulation -------------------------------------------------------------
def test_s9_busy_pendant_le_job_puis_annulation_propre(env, tmp_path):
    raw = env.load(coverage_a(tmp_path / "run_a"))
    before = env.outputs()
    started = env.request(TOOL, layer_id=raw.id())
    assert started.ok and started.job_id, started.error

    assert env.request("list_layers").ok                          # READ autorisé
    busy = env.request(TOOL, layer_id=raw.id())
    assert busy.error["code"] == "BUSY", busy.error

    env.request("cancel_job", job_id=started.job_id)
    box = {}

    def done():
        box["r"] = env.request("get_job_status", job_id=started.job_id)
        return box["r"].job_id is None

    assert spin(done), "annulation non confirmée"
    assert box["r"].error["code"] == "CANCELLED", box["r"].error
    nothing_created(env, before)


# --- S10 : cas réel (copie de delineation_cjo6o7v7) ------------------------------------------
def test_s10_cas_reel_saint_pierre(env, tmp_path):
    raw_path = copy_real("delineation_cjo6o7v7", tmp_path)
    raw = env.load(raw_path)
    fingerprint = sha256(raw_path)
    started = time.monotonic()
    response = env.call(TOOL, layer_id=raw.id())
    elapsed = time.monotonic() - started
    assert response.ok, response.error
    simplified = output_layer(response)

    assert simplified.featureCount() == raw.featureCount() == 356
    assert units(simplified) == units(raw)
    assert response.data["topology_ok"] is True
    assert response.data["defects_created"] == response.data["defects_preexisting"] == 0
    assert coverage_validate(simplified) is True
    da = ellipsoidal(raw)
    reference = area(da, union(raw))
    assert response.data["total"]["preserved"] is True
    assert area(da, union(raw).symDifference(union(simplified))) < REL * reference
    expected_raw, expected_new = by_class(raw), by_class(simplified)
    for code, row in response.data["areas_by_class"].items():
        assert row["raw_m2"] == pytest.approx(expected_raw[code], rel=REL), code
        assert row["simplified_m2"] == pytest.approx(expected_new[code], rel=REL), code
    assert sha256(raw_path) == fingerprint
    before, after = vertices(raw), vertices(simplified)
    drift = max(abs(r["delta_pct"]) for r in response.data["areas_by_class"].values())
    print(f"\nS10 : {elapsed:.1f} s, sommets {before} -> {after} "
          f"({100 * (before - after) / before:.0f} % en moins), "
          f"écart max par classe {drift:.3f} %")
