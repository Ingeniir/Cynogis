"""Simplification topologique des unités OBIA : limites lissées sans trou ni recouvrement."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from qgis.core import (
    Qgis,
    QgsApplication,
    QgsFeature,
    QgsGeometry,
    QgsMemoryProviderUtils,
    QgsPointXY,
    QgsProject,
    QgsVectorLayer,
    QgsWkbTypes,
)

from .. import __version__
from ..core.dispatcher import ToolResult
from ..core.errors import ErrorCode, ToolError
from ..core.jobs import AlgCall, Pacer, Steps
from ..core.landcover_simplify import (
    DEFAULT_TOLERANCE_PX,
    MAX_TOLERANCE_PX,
    area_drift,
    compare_units,
    node_grid_rings,
    resolve_tolerance,
    total_preserved,
)
from ..core.registry import Level, tool
from ..core.schema import Param
from .common import (
    area_method,
    dissolved_areas,
    distance_area,
    get_vector_layer,
    require_field,
    require_projected,
    source_path,
    to_json_value,
)
from .outputs import run_to_project

SIMPLIFY, VALIDATE = "native:coveragesimplify", "native:coveragevalidate"
UNIT_FIELD, CODE_FIELD = "unit_id", "pays_code"
_IGNORED_FIELDS = {"fid"}        # clé primaire du GeoPackage, renumérotée à l'écriture


def _require_algorithms() -> None:
    registry = QgsApplication.processingRegistry()
    missing = [alg for alg in (SIMPLIFY, VALIDATE) if registry.algorithmById(alg) is None]
    if missing:
        geos = getattr(Qgis, "geosVersion", lambda: "?")()
        raise ToolError(
            ErrorCode.ALGORITHM_NOT_ALLOWED,
            f"{', '.join(missing)} absent de cette installation (QGIS {Qgis.version()}, "
            f"GEOS {geos}) : QGIS 3.36 ou plus avec GEOS 3.12 ou plus requis. Pas de repli "
            "vers native:simplifygeometries, qui crée trous et recouvrements entre unités.")


def _pixel_size(layer: QgsVectorLayer) -> tuple[float, str]:
    """(taille de pixel, sha256) du delineation.json voisin du GeoPackage des unités."""
    path = source_path(layer)
    manifest = Path(path).parent / "delineation.json" if path else None
    raw = b""
    try:
        raw = manifest.read_bytes() if manifest else b""
        data = json.loads(raw.decode("utf-8")) if manifest else None
    except (OSError, ValueError):
        data = None
    pixel = data.get("pixel_size_m") if isinstance(data, dict) else None
    if (not isinstance(data, dict) or data.get("status") != "complete"
            or isinstance(pixel, bool) or not isinstance(pixel, (int, float))):
        raise ToolError(ErrorCode.INVALID_PARAMS,
                        f"{layer.name()} n'est pas une couche produite par delineate_landcover "
                        "(delineation.json absent ou incomplet à côté du GeoPackage).")
    return float(pixel), hashlib.sha256(raw).hexdigest()


def _write_sidecar(output_path: str, record: dict) -> str | None:
    """<sortie>.simplification.json, jamais écrasé ; avertissement si impossible."""
    sidecar = Path(output_path).with_suffix(".simplification.json")
    try:
        with open(sidecar, "x", encoding="utf-8") as handle:
            json.dump(record, handle, ensure_ascii=False, indent=2)
    except OSError as exc:
        return f"Manifeste de simplification non écrit ({sidecar.name} : {exc})."
    return None


def _validate(layer: QgsVectorLayer, gap_width: float) -> Steps:
    """(couverture valide, géométries des arêtes invalides, une par unité en défaut).

    native:coveragevalidate renvoie une entité par unité, de géométrie vide si l'unité
    est saine : seules les géométries non vides comptent. Sa sortie arrive sous la clé
    OUTPUT ou INVALID_EDGES selon les versions.
    """
    results = yield AlgCall(VALIDATE, {"INPUT": layer, "GAP_WIDTH": gap_width,
                                       "INVALID_EDGES": "memory:"})
    edges = results.get("INVALID_EDGES") or results.get("OUTPUT")
    bad = ([f.geometry() for f in edges.getFeatures() if not f.geometry().isEmpty()]
           if isinstance(edges, QgsVectorLayer) else [])
    return bool(results.get("IS_VALID")), bad


def _created(after: list[QgsGeometry], before: list[QgsGeometry],
             tolerance: float) -> list[QgsGeometry]:
    """Défauts de la couche simplifiée absents de la brute (à plus de tolerance d'eux)."""
    if not before:
        return after
    known = QgsGeometry.unaryUnion(before)
    return [geometry for geometry in after if geometry.distance(known) > tolerance]


def _noded_copy(layer: QgsVectorLayer) -> Steps:
    """Copie mémoire de la couche, sommets des jonctions en T réinsérés (node_grid_rings).

    Attributs et surfaces identiques ; la couche source n'est pas modifiée.
    """
    features, parts, owners = [], [], []
    pace = Pacer("préparation de la couverture", layer.featureCount())
    for i, feature in enumerate(layer.getFeatures()):
        yield from pace(i)
        geometry = feature.geometry()
        polygons = geometry.asMultiPolygon() if geometry.isMultipart() else [
            geometry.asPolygon()] if not geometry.isNull() else []
        for polygon in polygons:
            parts.append([[(p.x(), p.y()) for p in ring] for ring in polygon])
            owners.append(len(features))
        features.append(feature)
    noded = node_grid_rings(parts)
    grouped: list[list] = [[] for _ in features]
    for owner, rings in zip(owners, noded, strict=True):
        grouped[owner].append([[QgsPointXY(x, y) for x, y in ring] for ring in rings])

    copy = QgsMemoryProviderUtils.createMemoryLayer(
        "couverture", layer.fields(), layer.wkbType(), layer.crs())
    multi = QgsWkbTypes.isMultiType(layer.wkbType())
    out = []
    for i, (feature, polygons) in enumerate(zip(features, grouped, strict=True)):
        yield from pace(i)
        new = QgsFeature(copy.fields())
        new.setAttributes(feature.attributes())
        if polygons:
            new.setGeometry(QgsGeometry.fromMultiPolygonXY(polygons) if multi
                            else QgsGeometry.fromPolygonXY(polygons[0]))
        out.append(new)
    copy.dataProvider().addFeatures(out)
    inserted = (sum(len(r) for p in noded for r in p)
                - sum(len(r) for p in parts for r in p))
    return copy, inserted


def _read_units(layer: QgsVectorLayer, label: str) -> Steps:
    """unit_id → attributs (hors fid), et (code, géométrie) pour les surfaces par classe."""
    names = [f.name() for f in layer.fields() if f.name() not in _IGNORED_FIELDS]
    units: dict[int, dict] = {}
    items = []
    pace = Pacer(label, layer.featureCount())
    for i, feature in enumerate(layer.getFeatures()):
        yield from pace(i)
        attributes = {name: to_json_value(feature[name]) for name in names}
        units[attributes[UNIT_FIELD]] = attributes
        items.append((str(attributes[CODE_FIELD]), feature.geometry()))
    return units, items


@tool(level=Level.CREATE, params={
    "layer_id": Param("string", "Couche des unités produite par delineate_landcover (reste "
                      "intacte)."),
    "tolerance_m": Param(
        "number",
        "Tolérance de simplification en mètres, Visvalingam-Whyatt : un sommet est retiré si "
        "le triangle qu'il forme avec ses voisins a une aire inférieure à tolerance_m². Les "
        "marches d'escalier d'un pixel disparaissent dès ~0,71 pixel ; plus grand = limites "
        "plus lisses, détails plus étroits que tolerance_m gommés. Pas un déplacement maximal "
        f"garanti. Défaut : {DEFAULT_TOLERANCE_PX:g} pixel ; au plus "
        f"{MAX_TOLERANCE_PX:g} pixels.", required=False, default=None),
    "preserve_boundary": Param("boolean", "Garder exact le contour extérieur (limite du "
                               "périmètre) : surface totale inchangée.", required=False,
                               default=True),
})
def simplify_landcover(layer_id: str, tolerance_m: float | None = None,
                       preserve_boundary: bool = True) -> Steps:
    """Lisse les limites en marches d'escalier des unités OBIA pour un livrable, SANS trou ni
    recouvrement : chaque frontière partagée est simplifiée une seule fois
    (native:coveragesimplify). Couche brute conservée ; nouvelle couche « _simplifiee »
    dans mcp_outputs, groupe « Cynogis ». Mêmes unités et mêmes attributs, seules les
    géométries changent. Renvoie l'écart de surface par classe, le contrôle topologique
    après simplification (topology_ok) et la conservation de la surface totale. Refuse une
    couverture brute non conforme."""
    layer = get_vector_layer(layer_id)
    require_projected(layer.crs())       # tolérance en mètres, surfaces : avant toute sortie
    require_field(layer, UNIT_FIELD)
    require_field(layer, CODE_FIELD)
    _require_algorithms()
    pixel, manifest_sha256 = _pixel_size(layer)
    try:
        tolerance = resolve_tolerance(tolerance_m, pixel)
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc

    coverage, inserted = yield from _noded_copy(layer)
    raw_ok, raw_bad = yield from _validate(coverage, 0.0)
    if not raw_ok:
        raise ToolError(ErrorCode.INVALID_GEOMETRY,
                        f"Couverture brute non conforme ({len(raw_bad)} unités avec "
                        "recouvrements ou limites non jointives, même après réinsertion des "
                        "nœuds) : simplification refusée, aucune sortie.",
                        {"units_with_invalid_edges": len(raw_bad)})
    # Même contrôle avant et après (trous plus étroits qu'un demi-pixel) : seuls les
    # défauts apparus avec la simplification comptent dans topology_ok.
    gap = 0.5 * pixel
    _, preexisting = yield from _validate(coverage, gap)

    result = yield from run_to_project(
        SIMPLIFY, {"INPUT": coverage, "TOLERANCE": tolerance,
                   "PRESERVE_BOUNDARY": preserve_boundary},
        f"{layer.name()}_simplifiee")
    output = result.data["outputs"][0]
    simplified = QgsProject.instance().mapLayer(output["layer_id"])
    _, after = yield from _validate(simplified, gap)
    created = _created(after, preexisting, tolerance)
    topology_ok = not created

    raw_units, raw_items = yield from _read_units(layer, "lecture des unités brutes")
    new_units, new_items = yield from _read_units(simplified, "lecture des unités simplifiées")
    units = compare_units(raw_units, new_units)
    da = distance_area(layer.crs())
    raw_areas, _ = dissolved_areas(da, raw_items)
    new_areas, _ = dissolved_areas(da, new_items)
    per_class, flagged = area_drift(raw_areas, new_areas)
    raw_total, new_total = math.fsum(raw_areas.values()), math.fsum(new_areas.values())
    total_ok = total_preserved(raw_total, new_total)

    warnings = list(result.warnings)
    if not topology_ok:
        warnings.append(f"Défauts créés par la simplification ({len(created)} unités : "
                        "trous étroits ou limites non jointives) : couche conservée mais à "
                        "contrôler (topology_ok=false) ; réduire tolerance_m.")
    if preexisting:
        warnings.append(f"Défauts préexistants dans la délimitation ({len(preexisting)} "
                        f"unités : trous plus étroits que {gap:g} m), hors topology_ok.")
    if units["missing"] or units["added"]:
        warnings.append(f"Unités différentes entre brut et simplifié : disparues "
                        f"{units['missing'][:20]}, ajoutées {units['added'][:20]} (unit_id).")
    if units["attributes_changed"]:
        warnings.append(f"Attributs modifiés pour {len(units['attributes_changed'])} unités "
                        f"(unit_id {units['attributes_changed'][:20]}).")
    if flagged:
        warnings.append(f"Écart de surface supérieur à 2 % pour les classes {flagged} : "
                        "petites unités déformées, réduire tolerance_m.")
    if preserve_boundary and not total_ok:
        warnings.append(f"Surface totale modifiée ({raw_total:.2f} → {new_total:.2f} m²) "
                        "alors que le contour devait être préservé.")
    sidecar_warning = _write_sidecar(output["path"], {
        "source": {"path": source_path(layer), "layer_name": layer.name()},
        "output": output["path"],
        "tolerance_m": tolerance, "tolerance_px": tolerance / pixel,
        "preserve_boundary": preserve_boundary, "topology_ok": topology_ok,
        "delineation_json_sha256": manifest_sha256,
        "plugin_version": __version__,
    })
    if sidecar_warning:
        warnings.append(sidecar_warning)
    return ToolResult(
        data={
            "layer": {k: output[k] for k in ("layer_id", "name", "path", "feature_count")},
            "source_layer_id": layer.id(),
            "tolerance_m": tolerance, "pixel_size_m": pixel,
            "tolerance_px": tolerance / pixel,
            "preserve_boundary": preserve_boundary,
            "topology_ok": topology_ok,
            "defects_created": len(created), "defects_preexisting": len(preexisting),
            "gap_width_m": gap,
            "nodes_inserted": inserted,
            "units": {"raw": len(raw_units), "simplified": len(new_units), **units},
            "areas_by_class": per_class,
            "classes_over_2pct": flagged,
            "total": {"raw_m2": raw_total, "simplified_m2": new_total, "preserved": total_ok},
            "area_method": area_method(da),
        },
        warnings=warnings,
        outputs=result.outputs,
    )
