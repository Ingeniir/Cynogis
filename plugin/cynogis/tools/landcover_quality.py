"""Validation de la classification OBIA contre une référence de contrôle (Lot 7)."""
from __future__ import annotations

from qgis.core import QgsGeometry, QgsSpatialIndex

from ..core import landscape as nomenclature
from ..core.dispatcher import ToolResult
from ..core.errors import ErrorCode, ToolError
from ..core.jobs import Pacer, Steps
from ..core.landcover_quality import UNDETERMINED, confusion_metrics, group_of
from ..core.registry import Level, tool
from ..core.schema import Param
from .common import (
    area_m2,
    area_method,
    dissolved_areas,
    distance_area,
    feature_request,
    geometry_kind,
    get_vector_layer,
    iter_geometries,
    overlap_warning,
    require_field,
    to_json_value,
)

LEVELS = ("group", "code")


def _code(value, level: str) -> str | None:
    raw = to_json_value(value)
    if raw is None or str(raw).strip() == "":
        return None
    code = str(raw).strip()
    return group_of(code) if level == "group" else code


@tool(level=Level.READ, params={
    "layer_id": Param("string", "Couche des unités OBIA classées (sortie de "
                      "delineate_landcover)."),
    "reference_layer_id": Param("string", "Couche de polygones de référence (zones "
                                "annotées, OCS GE reclassée…), utilisée comme contrôle."),
    "reference_field": Param("string", "Champ de la référence contenant des codes de la "
                             "nomenclature des paysages.", required=False,
                             default="pays_code"),
    "code_field": Param("string", "Champ des classes proposées dans la couche OBIA.",
                        required=False, default="pays_code"),
    "level": Param("string", "Niveau de comparaison : group (grands postes 1 à 5, défaut) "
                   "ou code (codes exacts).", required=False, default="group", enum=LEVELS),
})
def evaluate_landcover(layer_id: str, reference_layer_id: str, reference_field: str,
                       code_field: str, level: str) -> Steps:
    """Compare les classes proposées par l'OBIA à une référence de contrôle, par
    intersections réelles : matrice de confusion en surfaces (ha), taux d'accord pondéré
    par la surface, précision et rappel par classe, kappa, désaccords de quantité et
    d'allocation (Pontius : leur somme vaut 1 - taux d'accord ; quantité = mauvaise part
    de chaque classe, allocation = bonne part au mauvais endroit). Les unités « 0 Indéterminé »
    sont rapportées à part (ni justes ni fausses) ; seule la surface couverte par les
    deux couches est comparée. Ne modifie rien."""
    layer = get_vector_layer(layer_id)
    reference = get_vector_layer(reference_layer_id)
    for item in (layer, reference):
        if geometry_kind(item) != "polygon":
            raise ToolError(ErrorCode.INVALID_PARAMS,
                            f"{item.name()} n'est pas une couche de polygones.")
    code_field = require_field(layer, code_field)
    reference_field = require_field(reference, reference_field)
    da = distance_area(layer.crs())

    # 1. Référence indexée dans le SCR de la couche OBIA, codes contrôlés.
    index = QgsSpatialIndex()
    references: dict[int, tuple[str, QgsGeometry]] = {}
    unknown: set[str] = set()
    empty = 0
    pace = Pacer("lecture de la référence")
    for feature, geometry in iter_geometries(
            reference, feature_request(reference, None, [reference_field]), layer.crs()):
        yield from pace()
        raw = to_json_value(feature[reference_field])
        if raw is None or str(raw).strip() == "":
            empty += 1
            continue
        if nomenclature.get_class(str(raw).strip()) is None:
            unknown.add(str(raw))
            continue
        references[feature.id()] = (_code(raw, level), geometry)
        index.addFeature(feature.id(), geometry.boundingBox())
    if unknown:
        listed = ", ".join(sorted(unknown)[:10])
        raise ToolError(ErrorCode.INVALID_PARAMS,
                        f"Valeurs de « {reference_field} » hors nomenclature ({listed}) : "
                        "les rattacher d'abord (suggest_landscape_mapping puis "
                        "classify_landscape).")
    if not references:
        raise ToolError(ErrorCode.INVALID_PARAMS, f"Aucune entité de {reference.name()} "
                        f"n'a de code dans « {reference_field} ».")

    # 2. Intersections unité x référence, surfaces ellipsoïdales.
    matrix: dict[tuple[str, str], float] = {}
    units = failures = 0
    pace = Pacer("comparaison à la référence", layer.featureCount())
    for feature, geometry in iter_geometries(
            layer, feature_request(layer, None, [code_field]), None):
        yield from pace(units)
        units += 1
        predicted = _code(feature[code_field], level) or UNDETERMINED
        candidates = index.intersects(geometry.boundingBox())
        if not candidates:
            continue
        engine = QgsGeometry.createGeometryEngine(geometry.constGet())
        engine.prepareGeometry()
        for fid in candidates:
            expected, other = references[fid]
            if not engine.intersects(other.constGet()):
                continue
            common = geometry.intersection(other)
            if common.isNull():
                failures += 1
                continue
            area = area_m2(da, common)
            if area > 0:
                matrix[(predicted, expected)] = matrix.get((predicted, expected), 0.0) + area

    metrics = confusion_metrics(matrix)
    _, doubled = dissolved_areas(da, ((code, geom) for code, geom in references.values()))
    warnings = overlap_warning(doubled, "classe de référence")
    if warnings:
        warnings.append("Référence avec recouvrements : certaines surfaces de la matrice "
                        "sont comptées deux fois.")
    if empty:
        warnings.append(f"{empty} entité(s) de référence sans code, ignorées.")
    if failures:
        warnings.append(f"{failures} intersection(s) impossibles (géométries invalides ?), "
                        "ignorées : vérifier avec check_geometries.")
    if not matrix:
        warnings.append("Aucun recouvrement entre la couche OBIA et la référence.")
    if metrics["reference_undetermined_m2"] > 0:
        warnings.append(f"{metrics['reference_undetermined_m2'] / 10_000:.4f} ha de "
                        "référence codée « 0 » (Indéterminé) sous des unités classées : "
                        "exclus du taux d'accord (reference_undetermined_ha).")
    warnings.append("Indicateurs sur la seule surface commune aux deux couches ; la "
                    "pertinence des limites n'est pas mesurée ici (contrôle visuel).")
    ha = 10_000
    classes = sorted({c for key in matrix for c in key})
    return ToolResult({
        "layer": layer.name(), "reference_layer": reference.name(), "level": level,
        "units_compared": units,
        "classes": classes,
        "matrix_ha": {pred: {ref: round(matrix.get((pred, ref), 0.0) / ha, 4)
                             for ref in classes}
                      for pred in classes},
        "matrix_note": "lignes : classes proposées par l'OBIA ; colonnes : référence",
        "compared_ha": round(metrics["compared_m2"] / ha, 4),
        "undetermined_ha": round(metrics["undetermined_m2"] / ha, 4),
        "reference_undetermined_ha": round(metrics["reference_undetermined_m2"] / ha, 4),
        "undetermined_share": metrics["undetermined_share"],
        "overall_agreement": metrics["overall_agreement"],
        "kappa": metrics["kappa"],
        # Pontius : 1 - overall_agreement = quantité + allocation (surface classée).
        "quantity_disagreement": metrics["quantity_disagreement"],
        "allocation_disagreement": metrics["allocation_disagreement"],
        "per_class": {c: {"precision": v["precision"], "recall": v["recall"],
                          "predicted_ha": round(v["predicted_m2"] / ha, 4),
                          "reference_ha": round(v["reference_m2"] / ha, 4)}
                      for c, v in metrics["per_class"].items()},
        "area_method": area_method(da),
    }, warnings)
