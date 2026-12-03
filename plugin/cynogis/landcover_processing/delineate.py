"""Délimitation OBIA : fusion des objets puis unités vectorielles, schéma 1.

API synchrone, sans QGIS ni MCP ; ne pas importer depuis __init__.py.
Entrées : préparation, segmentation et caractéristiques complètes, identifiées par
contenu (SHA-256). Sortie : nouveau dossier delineation_* contenant regions.tif
(identifiant d'unité par pixel, 0 hors masque), delineation.gpkg (un polygone par
unité, limites en marches d'escalier sur la grille, non simplifiées) et
delineation.json, publié en dernier comme marqueur de succès.

Les unités sont des zones homogènes en couleur, pas des classes d'occupation du sol.
Surface : comptage de pixels fois surface d'un pixel, dans le SCR projeté de la grille
(surface plane projetée 2D) ; égale à l'aire des polygones produits.

NDVI : si la préparation contient image_nir.tif, champ ndvi_mean par unité = moyenne
des NDVI pixel (PIR - R) / (PIR + R) calculés sur les valeurs brutes 8 bits de
l'orthophoto (pas des réflectances) : indicateur relatif, comparable au sein d'une
même image seulement.
"""
from __future__ import annotations

import json
import shutil
import tempfile
from dataclasses import asdict
from pathlib import Path
from typing import Any

from ..core.landcover import DelineationConfig
from ..core.landcover_classify import check_validity, classify, load_rules, unit_features
from ..core.landcover_execution import LandcoverControl, landcover_control
from ..core.landcover_simplify import node_grid_rings
from ..core.landcover_trace import library_versions, traceability, unit_provenance
from ..core.landscape import BY_CODE, GROUPS
from .merge import merge_segments
from .persist_features import _directory, _schema
from .persist_features import _snapshot as _source_snapshot

_FEATURE_FILES = ("objects.npy", "edges.npy", "features.json")
LAYER_NAME = "units"
# Champs de classe (pays_* : mêmes noms que classify_landscape) ; score entre les deux.
CLASS_TEXT_FIELDS = ("pays_code", "pays_lib", "pays_grp", "pays_detail",
                     "statut", "regle", "provenance")


def _snapshot(prep: Path, seg: Path, feat: Path) -> dict:
    from . import persist as io

    return {
        "sources": _source_snapshot(prep, seg),
        "features": {name: io._sha256(feat / name) for name in _FEATURE_FILES},
    }


def _authority(crs_wkt: str) -> str | None:
    """Code « EPSG:… » d'un SCR WKT, ou None s'il n'est pas identifiable."""
    from osgeo import osr

    reference = osr.SpatialReference()
    if reference.ImportFromWkt(crs_wkt) != 0:
        return None
    reference.AutoIdentifyEPSG()
    name, code = reference.GetAuthorityName(None), reference.GetAuthorityCode(None)
    return f"{name}:{code}" if name == "EPSG" and code else None


def _load_features(feat: Path, before: dict):
    import numpy as np

    from . import persist as io

    manifest = io._read_json(feat / "features.json")
    version = manifest.get("schema_version")
    if (type(version) is not int or version != 1 or manifest.get("status") != "complete"
            or manifest.get("scope") != "unclassified_object_features"):
        raise ValueError("Manifeste des caractéristiques incomplet ou incompatible.")
    if manifest.get("inputs_sha256") != before["sources"]:
        raise ValueError("Les caractéristiques ne proviennent pas de ces sources.")
    tables = manifest.get("tables")
    if not isinstance(tables, dict):
        raise ValueError("Tables absentes du manifeste des caractéristiques.")
    arrays = []
    for key, dtype in zip(("objects", "edges"), _schema(), strict=True):
        name = f"{key}.npy"
        entry = tables.get(key)
        if not isinstance(entry, dict) or entry.get("sha256") != before["features"][name]:
            raise ValueError(f"L'empreinte de {name} diffère du manifeste.")
        with (feat / name).open("rb") as stream:
            array = np.load(stream, allow_pickle=False)
        if array.ndim != 1 or array.dtype != dtype:
            raise ValueError(f"Schéma de {name} incorrect.")
        arrays.append(array)
    return manifest, arrays[0], arrays[1]


def unit_ndvi_means(red, nir, regions, units: int):
    """NDVI moyen de chaque unité 1..units : moyenne des NDVI pixel (nir - red) / (nir + red).

    red, nir : tableaux (H, W) de valeurs brutes ; regions : (H, W) entiers, 0 hors analyse.
    Pixels où nir + red = 0 exclus (NDVI indéfini). Retour : (liste de float ou None
    par unité, nombre de pixels exclus).
    """
    import numpy as np

    red = np.asarray(red, dtype=np.float64)
    nir = np.asarray(nir, dtype=np.float64)
    total = red + nir
    inside = regions > 0
    usable = inside & (total > 0)
    ndvi = (nir[usable] - red[usable]) / total[usable]
    sums = np.bincount(regions[usable], weights=ndvi, minlength=units + 1)[1:units + 1]
    counts = np.bincount(regions[usable], minlength=units + 1)[1:units + 1]
    means = [float(t / n) if n else None for t, n in zip(sums, counts, strict=True)]
    return means, int(inside.sum() - usable.sum())


def _write_units(path: Path, regions, grid: dict, fields: list[tuple[str, str]],
                 rows: dict[int, dict]) -> int:
    """Vectorise regions dans un GeoPackage neuf ; renvoie le nombre de polygones.

    fields : (nom, "int" | "real" | "text") dans l'ordre des colonnes, unit_id en tête ;
    rows : valeurs par unité (None = NULL).
    """
    from osgeo import gdal, ogr, osr

    from . import persist as io

    reference = osr.SpatialReference()
    io._check(reference.ImportFromWkt(grid["crs_wkt"]), "lecture du SCR")
    reference.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)

    memory = gdal.GetDriverByName("MEM")
    vector = gdal.GetDriverByName("GPKG")
    if memory is None or vector is None:
        raise RuntimeError("Pilote MEM ou GPKG indisponible.")
    with io._dataset(memory.Create("", grid["width"], grid["height"], 1,
                                   gdal.GDT_UInt32)) as raster, \
            io._dataset(vector.Create(str(path), 0, 0, 0, gdal.GDT_Unknown)) as output:
        io._check(raster.SetGeoTransform(grid["geotransform"]), "géotransformation")
        io._check(raster.SetProjection(grid["crs_wkt"]), "projection")
        band = raster.GetRasterBand(1)
        io._check(band.WriteArray(regions), "écriture des unités")

        layer = output.CreateLayer(LAYER_NAME, reference, ogr.wkbPolygon)
        if layer is None:
            raise RuntimeError("Création de la couche des unités impossible.")
        kinds = {"int": ogr.OFTInteger64, "real": ogr.OFTReal, "text": ogr.OFTString}
        for name, kind in fields:
            io._check(layer.CreateField(ogr.FieldDefn(name, kinds[kind])), f"champ {name}")
        # La bande sert de masque : 0 (hors analyse) n'est pas vectorisé ; 4 voisins.
        io._check(gdal.Polygonize(band, band, layer, 0, [], callback=None), "vectorisation")
        band = None

        # Polygonize ne garde que les sommets où la limite tourne : à une jonction en T,
        # l'unité d'en face n'a pas le sommet et GEOS juge la couverture invalide. On
        # réinsère ces sommets colinéaires (géométries et surfaces inchangées).
        layer.ResetReading()
        fids, shapes = [], []
        for feature in layer:
            geometry = feature.GetGeometryRef()
            fids.append(feature.GetFID())
            shapes.append([[(x, y) for x, y, *_ in geometry.GetGeometryRef(i).GetPoints()]
                           for i in range(geometry.GetGeometryCount())])
        noded = node_grid_rings(shapes)
        io._check(layer.StartTransaction(), "début de transaction")
        polygons = 0
        for fid, rings in zip(fids, noded, strict=True):
            feature = layer.GetFeature(fid)
            unit = feature.GetFieldAsInteger64("unit_id")
            for name, value in rows[unit].items():
                if value is not None:                   # None : champ laissé NULL
                    feature.SetField(name, value)
            polygon = ogr.Geometry(ogr.wkbPolygon)
            for points in rings:
                ring = ogr.Geometry(ogr.wkbLinearRing)
                for x, y in points:
                    ring.AddPoint_2D(x, y)
                polygon.AddGeometry(ring)
            io._check(feature.SetGeometry(polygon), "géométrie d'une unité")
            io._check(layer.SetFeature(feature), "mise à jour d'une unité")
            polygons += 1
        io._check(layer.CommitTransaction(), "fin de transaction")
        layer = None
    return polygons


def persist_delineation(
    *, preparation_directory: Path, segmentation_directory: Path,
    features_directory: Path, output_parent: Path,
    config: DelineationConfig | None = None, control: LandcoverControl | None = None,
    rules_path: Path | None = None,
) -> dict[str, Any]:
    """Fusionne les objets et publie les unités dans un nouveau dossier delineation_*.

    Les trois sources doivent être distinctes et complètes (schéma 1) ; le parent de
    sortie existe et n'est dans aucune d'elles. En cas d'échec, seul le dossier créé
    est supprimé. Annulation coopérative aux checkpoints (LandcoverCancelledError) ;
    aucun callback après publication de delineation.json.

    Chaque unité reçoit une classe proposée (grand poste de la nomenclature ou
    « Indéterminé ») par les règles déterministes de rules_path (par défaut
    config/obia_rules.json), avec score, statut et provenance. Statut « proposé » ;
    « proposé_hors_domaine » pour les unités classées si les paramètres réels (pixel,
    lissage, fusion, SCR) sortent du domaine de validité des règles (report["validity"]).
    """
    control = landcover_control(control, "Délimitation OBIA")
    control.checkpoint(0)
    rules = load_rules(rules_path)
    if config is None:
        config = DelineationConfig()
    if not isinstance(config, DelineationConfig):
        raise ValueError("config doit être une DelineationConfig.")

    import numpy as np
    from osgeo import gdal

    from . import persist as io

    prep = _directory(preparation_directory)
    seg = _directory(segmentation_directory)
    feat = _directory(features_directory)
    parent = _directory(output_parent)
    sources = (prep, seg, feat)
    if len(set(sources)) != 3 or any(parent.is_relative_to(src) for src in sources):
        raise ValueError("Sources distinctes requises ; sortie interdite dans les sources.")

    control.checkpoint(10)
    before = _snapshot(prep, seg, feat)
    manifest, objects, edges = _load_features(feat, before)
    labels, grid, label_masks, _ = io._read_raster(
        seg / "segments.tif", bands=1, data_type=gdal.GDT_UInt32,
    )
    io._same_grid(grid, manifest["grid"])
    resolution = float(grid["geotransform"][1])
    if manifest.get("pixel_size_m") != resolution:
        raise ValueError("Résolution des caractéristiques incohérente avec la grille.")
    mask = labels > 0
    if not np.all(label_masks[0]):
        raise ValueError("Masque implicite inattendu sur segments.tif.")
    ids = objects["segment_id"]
    if not np.array_equal(np.unique(labels[mask]), ids):
        raise ValueError("Les objets des caractéristiques ne correspondent pas aux labels.")
    # Domaine de validité des règles : paramètres réels de toute la chaîne.
    preparation_meta = io._read_json(prep / "preparation.json")
    segmentation_meta = io._read_json(seg / "segmentation.json")
    slic = segmentation_meta.get("configuration") or {}
    observed = {
        "pixel_size_m": resolution,
        "target_segment_area_m2": slic.get("target_segment_area_m2"),
        "smoothing_m": slic.get("smoothing_m"),
        "color_distance_max": float(config.color_distance_max),
        "min_mapping_area_m2": float(config.min_mapping_area_m2),
        "crs": _authority(grid["crs_wkt"]),
    }
    # Traçabilité de la préparation recopiée (préparations antérieures : champs nuls).
    prep_trace = preparation_meta.get("traceability") or {}
    trace = traceability(prep_trace.get("ortho"), prep_trace.get("source_label"),
                         prep_trace.get("acquisition_date"))
    provenance = unit_provenance(rules.provenance(), trace["acquisition_date"])
    control.checkpoint(30)

    pixel_area = resolution * resolution
    merged = merge_segments(
        objects, edges, pixel_area_m2=pixel_area,
        color_distance_max=float(config.color_distance_max),
        min_mapping_area_m2=float(config.min_mapping_area_m2),
    )
    roots = np.asarray(merged.roots, dtype=np.uint32)
    unique_roots, unit_index = np.unique(roots, return_inverse=True)
    unit_of_object = (unit_index.reshape(-1) + 1).astype(np.uint32)  # unités 1..U
    regions = np.zeros(labels.shape, dtype=np.uint32)
    regions[mask] = unit_of_object[np.searchsorted(ids, labels[mask])]
    units = len(unique_roots)

    weights = objects["pixel_count"].astype("f8")
    counts = np.bincount(unit_of_object, weights=weights, minlength=units + 1)
    segments = np.bincount(unit_of_object, minlength=units + 1)
    means = np.stack([
        np.bincount(unit_of_object, weights=objects["rgb_mean"][:, c] * weights,
                    minlength=units + 1)[1:] / counts[1:]
        for c in range(3)
    ], axis=1)
    # Texture : écart-type intra-objet de l'unité, Var = somme n_i s_i² / N par bande
    # (s : écart-type de l'objet). L'écart entre moyennes des objets (m_i - m)² est
    # exclu : il mesurerait la mosaïque d'objets, pas la texture fine (règles v3).
    spread = objects["rgb_std"] ** 2 * weights[:, None]
    stds = np.sqrt(np.stack([
        np.bincount(unit_of_object, weights=spread[:, c], minlength=units + 1)[1:]
        for c in range(3)], axis=1) / counts[1:, None])
    areas = counts[1:] * pixel_area
    # Luminosité médiane des unités pondérée par la surface : contrôle radiométrique
    # (avertissement seul).
    brightness = means.mean(axis=1)
    order = np.argsort(brightness, kind="stable")
    cumulated = np.cumsum(areas[order])
    observed["brightness_median"] = float(
        brightness[order][np.searchsorted(cumulated, cumulated[-1] / 2)])
    validity = check_validity(rules, observed,
                              ortho_source=(preparation_meta.get("source") or {}).get("path"),
                              acquisition_date=trace["acquisition_date"])

    ndvi, ndvi_report = None, None
    nir_path = prep / "image_nir.tif"
    if nir_path.is_file():
        before["nir"] = io._sha256(nir_path)
        nir, nir_grid, nir_masks, _ = io._read_raster(nir_path, bands=1, data_type=gdal.GDT_Byte)
        rgb, rgb_grid, _, _ = io._read_raster(prep / "image_rgb.tif", bands=3,
                                              data_type=gdal.GDT_Byte)
        io._same_grid(nir_grid, grid)
        io._same_grid(rgb_grid, grid)
        if not np.all(nir_masks[0][mask]):
            raise ValueError("image_nir.tif masque des pixels du masque d'analyse.")
        ndvi, undefined = unit_ndvi_means(rgb[..., 0], nir, regions, units)
        known = [v for v in ndvi if v is not None]
        ndvi_report = {
            "field": "ndvi_mean",
            "formula": "mean over unit pixels of (NIR - R) / (NIR + R)",
            "values": "raw 8-bit digital numbers, not reflectance: relative index",
            "undefined_pixels": undefined,
            "units_without_ndvi": units - len(known),
            "unit_ndvi": ({"min": min(known), "median": float(np.median(known)),
                           "max": max(known)} if known else None),
        }

    fields = [("unit_id", "int"), ("pixel_count", "int"), ("area_plan_m2", "real"),
              ("segment_count", "int"), ("red_mean", "real"), ("green_mean", "real"),
              ("blue_mean", "real"), *((("ndvi_mean", "real"),) if ndvi is not None else ()),
              ("brightness", "real"), ("exg", "real"), ("saturation", "real"),
              ("texture", "real"), *((name, "text") for name in CLASS_TEXT_FIELDS[:4]),
              ("score", "real"), *((name, "text") for name in CLASS_TEXT_FIELDS[4:])]
    rows, classified = {}, {}
    for unit in range(1, units + 1):
        mean = [float(v) for v in means[unit - 1]]
        unit_ndvi = None if ndvi is None else ndvi[unit - 1]
        features = unit_features(mean, stds[unit - 1], unit_ndvi, float(areas[unit - 1]))
        code, score, rule_id = classify(features, rules)
        item = BY_CODE[code]
        classified.setdefault(code, [0, 0.0])
        classified[code][0] += 1
        classified[code][1] += float(areas[unit - 1])
        rows[unit] = {
            "pixel_count": int(counts[unit]), "area_plan_m2": float(areas[unit - 1]),
            "segment_count": int(segments[unit]), "red_mean": mean[0],
            "green_mean": mean[1], "blue_mean": mean[2],
            **({"ndvi_mean": unit_ndvi} if ndvi is not None else {}),
            **{name: round(features[name], 4)
               for name in ("brightness", "exg", "saturation", "texture")},
            "pays_code": code, "pays_lib": item.label, "pays_grp": GROUPS[item.group],
            "pays_detail": None, "score": score,
            "statut": "proposé" if rule_id is None else validity["unit_status"],
            "regle": rule_id,
            "provenance": provenance,
        }
    classification = {
        "fields": [*CLASS_TEXT_FIELDS[:4], "score", *CLASS_TEXT_FIELDS[4:]],
        "rules": {"name": rules.name, "version": rules.version, "status": rules.status,
                  "file": str(rules_path) if rules_path else "config/obia_rules.json",
                  "sha256": rules.sha256},
        "status": validity["unit_status"],
        "score": "marge au seuil le plus juste, rapportée à l'échelle (0..1) ; "
                 "pas une probabilité",
        "by_code": {code: {"units": n, "area_plan_m2": area, "label": BY_CODE[code].label}
                    for code, (n, area) in sorted(classified.items())},
    }
    control.checkpoint(60)

    run = Path(tempfile.mkdtemp(prefix="delineation_", dir=parent))
    try:
        raster_path = run / "regions.tif"
        io._write_segments(raster_path, regions, grid)
        reread, reread_grid, masks, _ = io._read_raster(
            raster_path, bands=1, data_type=gdal.GDT_UInt32)
        io._same_grid(reread_grid, grid)
        if not np.array_equal(reread, regions) or not np.all(masks[0]):
            raise RuntimeError("Les unités relues sont incorrectes.")
        control.checkpoint(75)

        vector_path = run / "delineation.gpkg"
        polygons = _write_units(vector_path, regions, grid, fields, rows)
        if polygons != units:
            raise RuntimeError(
                f"{polygons} polygones pour {units} unités : une unité n'est pas d'un seul tenant.")
        control.checkpoint(90)

        report = {
            "schema_version": 1, "scope": "classified_delineation", "status": "complete",
            "run_id": run.name, "output_directory": str(run),
            "inputs_sha256": before,
            # Dossiers d'entrée : chaîne de dépendances lue par la purge des sorties.
            "input_directories": {"preparation": str(prep), "segmentation": str(seg),
                                  "features": str(feat)},
            "configuration": asdict(config), "grid": grid,
            "pixel_size_m": resolution, "layer_name": LAYER_NAME,
            "versions": {"gdal": gdal.VersionInfo("RELEASE_NAME"), **library_versions()},
            "traceability": trace,
            "diagnostics": {
                "input_objects": len(ids), "units": units,
                "merged_by_similarity": merged.merged_by_similarity,
                "merged_by_area": merged.merged_by_area,
                "isolated_small_units": merged.isolated_small_units,
                "analysis_area_m2": float(mask.sum() * pixel_area),
                "unit_area_m2": {"min": float(areas.min()), "median": float(np.median(areas)),
                                 "max": float(areas.max())},
            },
            "ndvi": ndvi_report,
            "validity": validity,
            "classification": classification,
            "area_method": "plane, surface projetée 2D dans le SCR de la grille "
                           "(pixels fois surface d'un pixel)",
            "regions_sha256": io._sha256(raster_path),
            "delineation_sha256": io._sha256(vector_path),
            "files": ["regions.tif", "delineation.gpkg", "delineation.json"],
        }
        tmp = run / "delineation.tmp"
        tmp.write_text(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2) + "\n",
                       encoding="utf-8")
        if io._read_json(tmp) != report:
            raise RuntimeError("Le manifeste de délimitation n'est pas relu à l'identique.")
        after = _snapshot(prep, seg, feat)
        if "nir" in before:
            after["nir"] = io._sha256(nir_path)
        if after != before:
            raise RuntimeError("Les sources ont changé pendant la délimitation.")
        control.checkpoint(99)
        tmp.replace(run / "delineation.json")
        return report
    except BaseException as original:
        try:
            shutil.rmtree(run)
        except Exception as cleanup:
            raise RuntimeError(
                f"{original} ; nettoyage incomplet de {run} : {cleanup}"
            ) from original
        raise
