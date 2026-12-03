"""Échantillonnage stratifié de la carte OBIA et estimation d'Olofsson et al. 2014 (Lot 12).

plan_landcover_sample tire des points au hasard dans chaque strate (classe de la carte au
grand poste) ; la couche remise au photo-interprète ne porte que l'identifiant du point et
un champ de référence vide (interprétation à l'aveugle). Strate de chaque point, poids
W_i, graine et versions vont dans un manifeste à côté du GeoPackage
(<sortie>.sampling.json). estimate_landcover_accuracy relit ce manifeste et les points
annotés et rend surfaces ajustées et précisions avec leurs IC.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from qgis.core import (
    Qgis,
    QgsFeature,
    QgsFields,
    QgsGeometry,
    QgsMemoryProviderUtils,
    QgsPointXY,
    QgsSpatialIndex,
    QgsVectorLayer,
)

from .. import __version__
from ..core import landcover_sampling as design
from ..core import landscape as nomenclature
from ..core import sampling
from ..core.dispatcher import ToolResult
from ..core.errors import ErrorCode, ToolError
from ..core.jobs import Pacer, Steps, note
from ..core.landcover_quality import UNDETERMINED, group_of
from ..core.registry import Level, tool
from ..core.schema import Param
from .common import (
    add_to_memory,
    area_m2,
    area_method,
    distance_area,
    feature_request,
    geometry_kind,
    get_vector_layer,
    iter_geometries,
    make_field,
    require_field,
    require_projected,
    to_json_value,
)
from .outputs import save_to_project

MANIFEST_SUFFIX = ".sampling.json"
POINT_ID = "point_id"
REFERENCE_FIELD = "reference"
ATTEMPTS_PER_POINT = 1000
HA = 10_000.0


def _stratum(value) -> str:
    raw = to_json_value(value)
    return UNDETERMINED if raw is None or str(raw).strip() == "" else group_of(str(raw))


def _config() -> dict:
    try:
        return design.load_config()
    except (OSError, ValueError) as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS,
                        f"Configuration de l'échantillonnage invalide : {exc}") from exc


def _polygons(layer_id: str, expected_crs) -> QgsVectorLayer:
    layer = get_vector_layer(layer_id)
    if geometry_kind(layer) != "polygon":
        raise ToolError(ErrorCode.INVALID_PARAMS, f"{layer.name()} n'est pas une couche de "
                        "polygones.")
    require_projected(layer.crs())
    if layer.crs().authid() not in expected_crs:
        note(f"{layer.name()} en {layer.crs().authid()}, hors des SCR attendus "
             f"({', '.join(expected_crs)}) : vérifier le territoire.")
    return layer


def _draw(rng, parts: list[tuple[QgsGeometry, float]], count: int, pace: Pacer,
          done: int) -> Steps:
    """count points uniformes dans la strate : unité tirée au prorata de sa surface, puis
    point uniforme dans l'unité (rejet dans son emprise)."""
    import numpy as np

    weights = np.array([area for _, area in parts], dtype=float)
    weights /= weights.sum()
    engines: dict = {}
    points: list[QgsGeometry] = []
    for _ in range(count):
        yield from pace(done + len(points))
        index = int(rng.choice(len(parts), p=weights))
        geometry = parts[index][0]
        if index not in engines:
            engines[index] = QgsGeometry.createGeometryEngine(geometry.constGet())
            engines[index].prepareGeometry()
        box = geometry.boundingBox()
        for _ in range(ATTEMPTS_PER_POINT):
            point = QgsGeometry.fromPointXY(QgsPointXY(
                rng.uniform(box.xMinimum(), box.xMaximum()),
                rng.uniform(box.yMinimum(), box.yMaximum())))
            if engines[index].contains(point.constGet()):
                points.append(point)
                break
    return points


@tool(level=Level.CREATE, params={
    "layer_id": Param("string", "Couche des unités OBIA classées (sortie de "
                      "delineate_landcover), en SCR projeté."),
    "code_field": Param("string", "Champ des classes de la carte (strates au grand poste ; "
                        "vide ou 0 : strate « 0 » non classée).", required=False,
                        default="pays_code"),
    "seed": Param("integer", "Graine du tirage, enregistrée dans le manifeste : même graine, "
                  "mêmes points. Défaut : default_seed de config/landcover_sampling.json.",
                  required=False),
    "output_name": Param("string", "Nom de la couche de points.", required=False),
})
def plan_landcover_sample(layer_id: str, code_field: str, seed: int | None,
                          output_name: str | None) -> Steps:
    """Plan d'échantillonnage stratifié pour estimer la précision et les surfaces de la
    carte OBIA (Olofsson et al. 2014) : taille d'échantillon (équation 13, paramètres de
    config/landcover_sampling.json), au moins min_per_stratum points par strate, reste au
    prorata des surfaces, tirage aléatoire simple dans chaque strate. Crée une couche de
    points à faire annoter : point_id et champ « reference » vide, sans la classe de la
    carte (interprétation à l'aveugle). Strates, poids, graine et version de numpy vont
    dans le manifeste <sortie>.sampling.json, relu par estimate_landcover_accuracy.
    Renvoie aussi, pour information, la taille avec l'erreur type alternative."""
    config = _config()
    layer = _polygons(layer_id, config["expected_crs"])
    code_field = require_field(layer, code_field)
    seed = int(seed if seed is not None else config["default_seed"])
    da = distance_area(layer.crs(), "planar")  # même plan que le tirage

    units: dict[str, list[tuple[QgsGeometry, float]]] = {}
    pace = Pacer("lecture de la carte", layer.featureCount())
    for count, (feature, geometry) in enumerate(
            iter_geometries(layer, feature_request(layer, None, [code_field]))):
        yield from pace(count)
        area = area_m2(da, geometry)
        if area > 0:
            units.setdefault(_stratum(feature[code_field]), []).append((geometry, area))
    if not units:
        raise ToolError(ErrorCode.INVALID_PARAMS, f"{layer.name()} ne contient aucun "
                        "polygone de surface non nulle.")
    areas = {code: math.fsum(a for _, a in parts) for code, parts in sorted(units.items())}
    total = math.fsum(areas.values())
    weights = {code: area / total for code, area in areas.items()}
    expected = {code: design.expected_accuracy(config, code) for code in weights}
    n_target = design.sample_size(weights, expected, config["target_standard_error_overall"])
    n_alt = design.sample_size(weights, expected,
                               config["alternative_standard_error_overall"])
    n_min = int(config["min_per_stratum"])
    n_total = max(math.ceil(n_target), n_min * len(weights))
    allocated = sampling.allocate(n_total, areas, "proportional", n_min)

    import numpy as np

    rng = np.random.default_rng(seed)
    warnings: list[str] = []
    drawn: list[tuple[str, QgsGeometry]] = []
    pace = Pacer("tirage des points", n_total)
    for code in sorted(allocated):  # strates par code croissant : tirage reproductible
        points = yield from _draw(rng, units[code], allocated[code], pace, len(drawn))
        drawn += [(code, point) for point in points]
        if len(points) < allocated[code]:
            warnings.append(f"Strate {code} : {len(points)}/{allocated[code]} point(s) "
                            "placé(s) (unités trop fines pour le tirage par rejet).")
        if len(units[code]) < allocated[code]:
            warnings.append(f"Strate {code} : {len(units[code])} unité(s) pour "
                            f"{allocated[code]} points ; points groupés dans peu d'objets "
                            "(estimateur sans biais, mais annotation plus corrélée).")
    # Ordre des identifiants mélangé : P001… ne trahit pas la strate.
    order = rng.permutation(len(drawn))

    fields = QgsFields()
    fields.append(make_field(POINT_ID, "string", 12))
    fields.append(make_field(REFERENCE_FIELD, "string", 20))
    memory = QgsMemoryProviderUtils.createMemoryLayer("echantillon", fields,
                                                      Qgis.WkbType.Point, layer.crs())
    features, strata_of = [], {}
    for number, position in enumerate(order, start=1):
        code, point = drawn[int(position)]
        point_id = sampling.unit_id("P", number, len(drawn))
        strata_of[point_id] = code
        feature = QgsFeature(fields)
        feature.setGeometry(point)
        feature.setAttributes([point_id, None])
        features.append(feature)
    notes = add_to_memory(memory, features)
    result = save_to_project(memory, output_name or "echantillon_obia")
    output = result.data["outputs"][0]

    per_stratum = {code: sum(1 for c in strata_of.values() if c == code) for code in areas}
    method = area_method(da)
    manifest = {
        "version": "1",
        "method": "Olofsson et al. 2014 : stratifié par classe de la carte, tirage "
                  "aléatoire simple dans chaque strate",
        "plugin_version": __version__, "numpy_version": np.__version__, "seed": seed,
        "map": {"layer_name": layer.name(), "source": layer.source(),
                "code_field": code_field, "crs": layer.crs().authid()},
        "points_layer": output["path"],
        "area_method": method, "total_area_m2": total,
        "strata": {code: {"area_m2": areas[code], "weight": weights[code],
                          "expected_user_accuracy": expected[code],
                          "units": len(units[code]), "n_planned": allocated[code],
                          "n_drawn": per_stratum[code]}
                   for code in areas},
        "sample_size": {"target_se": config["target_standard_error_overall"],
                        "n": n_target,
                        "alternative_se": config["alternative_standard_error_overall"],
                        "n_alternative": n_alt, "n_total": n_total},
        "config": config,
        "points": strata_of,
    }
    manifest_path = Path(output["path"]).with_suffix(MANIFEST_SUFFIX)
    try:
        with open(manifest_path, "x", encoding="utf-8") as handle:
            json.dump(manifest, handle, ensure_ascii=False, indent=2)
    except OSError as exc:
        raise ToolError(ErrorCode.WRITE_FAILED, f"Manifeste {manifest_path} non écrit : "
                        f"{exc}. La couche {output['path']} est inutilisable sans lui."
                        ) from exc
    result.outputs.append(str(manifest_path))
    result.warnings.extend(notes + warnings)
    result.data.update({
        "seed": seed, "points": len(drawn), "manifest": str(manifest_path),
        "sample_size": {"target_se": config["target_standard_error_overall"],
                        "n": math.ceil(n_target),
                        "alternative_se": config["alternative_standard_error_overall"],
                        "n_alternative": math.ceil(n_alt),
                        "n_total": n_total, "min_per_stratum": n_min},
        "strata": {code: {"area_ha": round(areas[code] / HA, 4),
                          "weight": round(weights[code], 6),
                          "n_planned": allocated[code], "n_drawn": per_stratum[code]}
                   for code in areas},
        "area_method": method,
        "next_step": f"Faire renseigner « {REFERENCE_FIELD} » (code de la nomenclature, "
                     "« 0 » si indéterminable) sans afficher la carte, puis "
                     "estimate_landcover_accuracy. Ne transmettre au photo-interprète ni "
                     "le fichier .sampling.json ni la carte (interprétation à l'aveugle).",
    })
    return result


def _manifest(points_layer) -> dict:
    path = Path(points_layer.source().split("|")[0]).with_suffix(MANIFEST_SUFFIX)
    if not path.is_file():
        raise ToolError(ErrorCode.FILE_NOT_FOUND, f"Manifeste {path} introuvable : la couche "
                        "doit venir de plan_landcover_sample.")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, f"Manifeste {path} illisible : {exc}"
                        ) from exc


def _round(value, digits=6):
    return None if value is None else round(value, digits)


@tool(level=Level.READ, params={
    "points_layer_id": Param("string", "Points annotés, issus de plan_landcover_sample."),
    "map_layer_id": Param("string", "Carte OBIA échantillonnée (contrôle : points restés "
                          "dans leur strate)."),
    "reference_field": Param("string", "Champ des codes de référence du photo-interprète "
                             "(« 0 » : indéterminable).", required=False,
                             default=REFERENCE_FIELD),
})
def estimate_landcover_accuracy(points_layer_id: str, map_layer_id: str,
                                reference_field: str) -> Steps:
    """Estimation stratifiée d'Olofsson et al. 2014 à partir des points annotés : surfaces
    ajustées par classe de référence (ha) et précisions globale, utilisateur et producteur,
    chacune avec erreur type et IC à 95 % ; surfaces planes, projetées (SCR de la carte).
    overall_accuracy porte sur toute l'emprise (la strate « 0 » compte comme fausse) ;
    overall_accuracy_classified sur la surface classée seulement (comparable à
    evaluate_landcover). Strates et poids relus dans le manifeste du plan. Points non
    annotés, codés « 0 » ou hors strate : avertis. Ne modifie rien."""
    points = get_vector_layer(points_layer_id)
    if geometry_kind(points) != "point":
        raise ToolError(ErrorCode.INVALID_PARAMS, f"{points.name()} n'est pas une couche "
                        "de points.")
    manifest = _manifest(points)
    reference_field = require_field(points, reference_field)
    point_id = require_field(points, POINT_ID)
    map_layer = _polygons(map_layer_id, manifest["config"].get("expected_crs", []))
    code_field = require_field(map_layer, manifest["map"]["code_field"])

    index, codes = QgsSpatialIndex(), {}
    pace = Pacer("lecture de la carte", map_layer.featureCount())
    for count, (feature, geometry) in enumerate(iter_geometries(
            map_layer, feature_request(map_layer, None, [code_field]), points.crs())):
        yield from pace(count)
        codes[feature.id()] = (_stratum(feature[code_field]), geometry)
        index.addFeature(feature.id(), geometry.boundingBox())

    strata_of = manifest["points"]
    counts: dict[tuple[str, str], int] = {}
    excluded = {code: 0 for code in manifest["strata"]}
    unannotated = unknown_ids = outside = 0
    invalid: set[str] = set()
    pace = Pacer("lecture des points", points.featureCount())
    for count, (feature, geometry) in enumerate(iter_geometries(
            points, feature_request(points, None, [point_id, reference_field]))):
        yield from pace(count)
        stratum = strata_of.get(str(to_json_value(feature[point_id])))
        if stratum is None:
            unknown_ids += 1
            continue
        here = next((codes[fid][0] for fid in index.intersects(geometry.boundingBox())
                     if codes[fid][1].contains(geometry)), None)
        if here != stratum:
            outside += 1
        raw = to_json_value(feature[reference_field])
        if raw is None or str(raw).strip() == "":
            unannotated += 1
            continue
        code = str(raw).strip()
        if code == UNDETERMINED:
            excluded[stratum] += 1
            continue
        if nomenclature.get_class(code) is None:
            invalid.add(code)
            continue
        key = (stratum, group_of(code))
        counts[key] = counts.get(key, 0) + 1
    if invalid:
        listed = ", ".join(sorted(invalid)[:10])
        raise ToolError(ErrorCode.INVALID_PARAMS, f"Codes de référence hors nomenclature "
                        f"({listed}) : les corriger dans « {reference_field} ».")

    config = manifest["config"]
    weights = {code: s["weight"] for code, s in manifest["strata"].items()}
    try:
        out = design.estimate(counts, weights, manifest["total_area_m2"], config["z_95"])
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc

    warnings = []
    if unannotated:
        warnings.append(f"{unannotated} point(s) non annoté(s), ignorés : l'échantillon "
                        "réalisé est plus petit que prévu, les IC s'élargissent.")
    for code, n_excluded in excluded.items():
        usable = out["n_per_stratum"].get(code, 0)
        if n_excluded and n_excluded / (n_excluded + usable) > float(
                config["reference_excluded_warning_rate"]):
            warnings.append(f"Strate {code} : {n_excluded} point(s) indéterminable(s) "
                            f"(« 0 ») sur {n_excluded + usable} : exclusion non aléatoire "
                            "possible, risque de biais.")
    if outside:
        warnings.append(f"{outside} point(s) hors de leur strate dans la carte actuelle "
                        "(carte modifiée depuis le plan ?) : la strate du plan est gardée.")
    if unknown_ids:
        warnings.append(f"{unknown_ids} point(s) absents du manifeste, ignorés.")
    if any(v["se"] is None for v in out["user_accuracy"].values()):
        warnings.append("Strate(s) avec moins de 2 points utilisables : erreurs types non "
                        "estimables (null).")

    def ha(value):
        return None if value is None else round(value / HA, 4)

    return ToolResult({
        "method": "Olofsson et al. 2014 (estimateur stratifié, IC à 95 %)",
        "points_used": sum(counts.values()), "points_unannotated": unannotated,
        "points_excluded": {k: v for k, v in excluded.items() if v},
        "n_per_stratum": out["n_per_stratum"],
        "strata_weights": weights,
        "map_undetermined_weight": weights.get(UNDETERMINED, 0.0),
        "areas": {k: {"area_ha": ha(v["area_m2"]), "se_ha": ha(v["se_m2"]),
                      "ci95_ha": ha(v["ci_m2"]), "proportion": _round(v["proportion"])}
                  for k, v in out["areas"].items()},
        "overall_accuracy": {k: _round(v) for k, v in out["overall_accuracy"].items()},
        "overall_accuracy_classified": {
            k: _round(v) for k, v in out["overall_accuracy_classified"].items()},
        "user_accuracy": {c: {k: _round(v) for k, v in d.items()}
                          for c, d in out["user_accuracy"].items()},
        "producer_accuracy": {c: {k: _round(v) for k, v in d.items()}
                              for c, d in out["producer_accuracy"].items()},
        "area_method": manifest["area_method"],
    }, warnings)
