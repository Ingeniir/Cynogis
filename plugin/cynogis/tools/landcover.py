"""Outils de préparation de la délimitation OBIA."""

from __future__ import annotations

import math
from dataclasses import replace
from pathlib import Path
from typing import NoReturn

from qgis.core import (
    Qgis,
    QgsCoordinateTransform,
    QgsCsException,
    QgsFeatureRequest,
    QgsGeometry,
    QgsProject,
)

from ..core.dispatcher import ToolResult
from ..core.errors import ErrorCode, ToolError
from ..core.jobs import (
    DelineateLandcover,
    ExtractLandcoverFeatures,
    Pacer,
    PrepareLandcover,
    SegmentLandcover,
    Steps,
)
from ..core.landcover import (
    DelineationConfig,
    PreparationConfig,
    aoi_window,
    coarse_window,
    resampling_factor,
    resolve_output_parent,
    validate_nir_band,
    validate_rgb_bands,
)
from ..core.landcover_classify import load_rules
from ..core.landcover_trace import parse_acquisition_date
from ..core.registry import Level, tool
from ..core.schema import Param
from .common import (
    area_m2,
    area_method,
    clean_number,
    crs_info,
    distance_area,
    get_raster_layer,
    get_vector_layer,
    source_path,
)
from .outputs import add_to_project, obia_output_root

_OUTPUT_PARENT_HELP = (
    "Facultatif. Omis : <projet>/mcp_outputs/obia/ choisi par Cynogis. Fourni : "
    "dossier existant dans cette racine ; une valeur extérieure est refusée."
)


def _output_parent(value: str | None) -> tuple[Path, list[str]]:
    """Destination imposée par Cynogis (voir core.landcover.resolve_output_parent)."""
    root, warnings = obia_output_root()
    try:
        return resolve_output_parent(value, root), warnings
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc

# Garde-fou pour cette inspection synchrone.
# Les géométries plus complexes seront prises en charge par un job dédié.
MAX_INSPECTION_VERTICES = 50_000

def _reject(message: str) -> NoReturn:
    raise ToolError(ErrorCode.INVALID_PARAMS, message)

def _read_aoi_geometry(layer, feature_id: int) -> QgsGeometry:
    """Lit et contrôle une copie du périmètre, sans modifier la couche."""
    request = QgsFeatureRequest().setFilterFid(feature_id)
    request.setNoAttributes()

    feature = next(layer.getFeatures(request), None)
    if feature is None:
        _reject(f"Entité {feature_id} introuvable dans {layer.name()}.")

    geometry = QgsGeometry(feature.geometry())

    if geometry.isNull() or geometry.isEmpty():
        _reject("Le périmètre possède une géométrie vide.")

    if geometry.type() != Qgis.GeometryType.Polygon:
        _reject("Le périmètre doit être un polygone ou un multipolygone.")

    # Arrêt anticipé sans matérialiser tous les sommets en mémoire.
    for count, _vertex in enumerate(geometry.vertices(), start=1):
        if count > MAX_INSPECTION_VERTICES:
            _reject(
                "Périmètre trop complexe pour cette inspection synchrone : "
                f"plus de {MAX_INSPECTION_VERTICES} sommets."
            )

    if not geometry.isGeosValid():
        _reject(
            "Le périmètre possède une géométrie invalide. "
            "La corriger séparément avant de poursuivre."
        )

    return geometry

def _inspect_landcover_inputs(
    raster_layer_id: str,
    aoi_layer_id: str,
    aoi_feature_id: int,
    rgb_bands: list[int],
) -> ToolResult:
    """Contrôles préalables de prepare_landcover_inputs, sans lire les pixels.

    Fonction interne (plus un outil MCP) : get_raster_info couvre les métadonnées.

    Version initiale : GeoTIFF local et une entité polygonale.
    Vérifie les métadonnées, les bandes, le périmètre et son intersection
    avec le rectangle d'emprise du raster. Ne lit pas les pixels et ne
    garantit ni leur validité, ni le contenu spectral des bandes.
    """
    raster = get_raster_layer(raster_layer_id)
    aoi = get_vector_layer(aoi_layer_id)

    for layer in (raster, aoi):
        if not layer.isValid():
            _reject(f"Couche invalide : {layer.name()}.")
        if not layer.crs().isValid():
            _reject(f"SCR absent ou invalide : {layer.name()}.")

    if aoi.geometryType() != Qgis.GeometryType.Polygon:
        _reject("La couche du périmètre doit être polygonale.")

    if raster.providerType() != "gdal":
        _reject("Cette version nécessite un raster local lu par GDAL.")

    path_text = source_path(raster)
    if not path_text:
        _reject("Impossible d'identifier le fichier local de l'orthophoto.")

    path = Path(path_text)
    if path.suffix.lower() not in {".tif", ".tiff"}:
        _reject("Cette première version accepte uniquement les fichiers TIFF.")

    if not path.is_file():
        _reject("Le fichier TIFF n'est pas accessible sur cette machine.")

    if raster.width() <= 0 or raster.height() <= 0:
        _reject("Les dimensions du raster sont invalides.")

    try:
        bands = validate_rgb_bands(rgb_bands, raster.bandCount())
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc

    pixel_x = abs(raster.rasterUnitsPerPixelX())
    pixel_y = abs(raster.rasterUnitsPerPixelY())
    if not all(math.isfinite(v) and v > 0 for v in (pixel_x, pixel_y)):
        _reject("La taille des pixels du raster est invalide.")

    geometry = _read_aoi_geometry(aoi, aoi_feature_id)

    # On transforme une copie, jamais la géométrie stockée dans la couche.
    if aoi.crs() != raster.crs():
        transform = QgsCoordinateTransform(
            aoi.crs(),
            raster.crs(),
            QgsProject.instance(),
        )
        try:
            status = geometry.transform(transform)
        except QgsCsException as exc:
            raise ToolError(
                ErrorCode.INVALID_PARAMS,
                "Impossible de transformer le périmètre vers le SCR du raster.",
            ) from exc

        if status != Qgis.GeometryOperationResult.Success:
            _reject("La transformation du périmètre a échoué.")

    if (
        geometry.isNull()
        or geometry.isEmpty()
        or not geometry.isGeosValid()
    ):
        _reject("Le périmètre est invalide après transformation.")

    raster_extent = raster.extent()
    if raster_extent.isEmpty():
        _reject("L'emprise du raster est vide.")

    footprint = QgsGeometry.fromRect(raster_extent)
    overlap = geometry.intersection(footprint)

    if overlap.lastError():
        _reject(f"Échec du contrôle de recouvrement : {overlap.lastError()}")

    if overlap.isNull() or overlap.isEmpty() or overlap.area() <= 0:
        _reject("Le périmètre ne recouvre pas l'emprise du raster en surface.")

    outside = geometry.difference(footprint)
    if outside.lastError():
        _reject(f"Échec du contrôle de couverture : {outside.lastError()}")

    extends_outside = not outside.isEmpty()
    metric_crs = (
        not raster.crs().isGeographic()
        and raster.crs().mapUnits() == Qgis.DistanceUnit.Meters
    )

    warnings = [
        "Le masque des pixels valides, les zones NoData internes et le canal "
        "alpha n'ont pas été analysés.",
        "L'ordre RGB est déclaré par l'utilisateur, pas reconnu automatiquement.",
        "Un SCR déclaré ne garantit pas l'exactitude du géoréférencement.",
    ]



    if extends_outside:
        warnings.append(
            "Une partie du périmètre dépasse le rectangle d'emprise du raster."
        )
    if not metric_crs:
        warnings.append(
            "Une grille de travail dans un SCR projeté métrique sera nécessaire."
        )
    if aoi.isEditable():
        warnings.append(
            "Le périmètre est en mode édition : l'inspection utilise son état courant."
        )

    provider = raster.dataProvider()

    return ToolResult({
        "inspection_passed": True,
        "scope": "metadata_and_geometry_only",
        "raster": {
            "layer_id": raster.id(),
            "name": raster.name(),
            "crs": crs_info(raster.crs()),
            "width": raster.width(),
            "height": raster.height(),
            "band_count": raster.bandCount(),
            "pixel_size_crs_units": [pixel_x, pixel_y],
            "pixel_size_m": [pixel_x, pixel_y] if metric_crs else None,
            "rgb_bands": list(bands),
            "selected_bands": [
                {
                    "band": band,
                    "name": raster.bandName(band),
                    "source_has_nodata": provider.sourceHasNoDataValue(band),
                    "source_nodata": (
                        clean_number(provider.sourceNoDataValue(band))
                        if provider.sourceHasNoDataValue(band)
                        else None
                    ),
                }
                for band in bands
            ],
        },
        "aoi": {
            "layer_id": aoi.id(),
            "feature_id": aoi_feature_id,
            "crs": crs_info(aoi.crs()),
            "geometry_valid": True,
            "overlaps_raster_extent": True,
            "extends_outside_raster_extent": extends_outside,
        },
        "requires_metric_working_crs": not metric_crs,
        "pixel_validity_checked": False,
        "model_checked": False,
    }, warnings)

def _build_preparation_step(
        raster_layer_id: str,
        aoi_layer_id: str,
        aoi_feature_id: int,
        rgb_bands: list[int],
        output_parent: str | None,
        validity_policy: str,
        nir_band: int | None = None,
        working_resolution_m: float | None = None,
) -> tuple[PrepareLandcover, list[str]]:
    """Capture les entrées sans transmettre d'objet QGIS à la tâche."""
    try:
        config = PreparationConfig(
            validity_policy=validity_policy,
            max_pixels=1_000_000,
            working_resolution_m=working_resolution_m,
        )
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc

    inspection = _inspect_landcover_inputs(
        raster_layer_id=raster_layer_id,
        aoi_layer_id=aoi_layer_id,
        aoi_feature_id=aoi_feature_id,
        rgb_bands=rgb_bands,
    )

    raster = get_raster_layer(raster_layer_id)
    aoi = get_vector_layer(aoi_layer_id)

    if raster.crs() != aoi.crs():
        _reject(
            "Cette préparation native exige un périmètre déjà dans le "
            "même SCR que le raster. Aucune projection automatique."
        )

    if inspection.data["requires_metric_working_crs"]:
        _reject("Cette préparation exige un SCR projeté exprimé en mètres.")

    if raster.bandCount() < 3:
        _reject("Cette préparation exige au moins trois bandes raster.")

    geometry = _read_aoi_geometry(aoi, aoi_feature_id)
    # Même fenêtre que prepare.py : seule l'emprise du périmètre est lue.
    extent, box = raster.extent(), geometry.boundingBox()
    try:
        factor = resampling_factor(working_resolution_m, raster.rasterUnitsPerPixelX())
        window = aoi_window(
            (box.xMinimum(), box.xMaximum(), box.yMinimum(), box.yMaximum()),
            (extent.xMinimum(), raster.rasterUnitsPerPixelX(), 0.0,
             extent.yMaximum(), 0.0, -raster.rasterUnitsPerPixelY()),
            raster.width(), raster.height(),
        )
    except ValueError as exc:
        _reject(str(exc))
    _, _, win_width, win_height = coarse_window(*window, factor)
    if win_width * win_height > config.max_pixels:
        limit = f"{config.max_pixels:_}".replace("_", " ")
        native = raster.rasterUnitsPerPixelX()
        _reject(
            f"La fenêtre du périmètre couvre {win_width} x {win_height} pixels de "
            f"travail : cette version est limitée à {limit} pixels dans l'emprise du "
            "périmètre (le raster entier peut être plus grand). Réduire le périmètre "
            f"ou augmenter working_resolution_m (ex. {native * 2 * factor:g} m)."
        )
    bands = validate_rgb_bands(rgb_bands, raster.bandCount())
    try:
        nir = validate_nir_band(nir_band, bands, raster.bandCount())
    except ValueError as exc:
        _reject(str(exc))
    path_text = source_path(raster)
    if not path_text:
        _reject("Impossible de retrouver le fichier source du raster.")

    warnings = [
        "L'ordre RGB est déclaré par l'utilisateur.",
        "Le géoréférencement est contrôlé techniquement, "
        "pas validé par des points de contrôle terrain.",
        "Les masques source sont respectés : une valeur déclarée NoData "
        "peut exclure un pixel sans prouver une absence réelle de donnée.",
        "Préparation uniquement : aucune segmentation ni classification.",
    ]

    ignored = sorted(set(range(1, raster.bandCount() + 1)) - {*bands, nir})
    if ignored:
        warnings.append(
            f"Bandes {ignored} non utilisées : seules les bandes RGB "
            "(et nir_band si fourni) déclarées sont préparées."
        )
    if nir:
        warnings.append(
            f"La bande {nir} est déclarée proche infrarouge par l'utilisateur, "
            "pas reconnue ; son masque NoData restreint aussi validity_mask."
        )

    if factor > 1:
        warnings.append(
            f"Résolution de travail {working_resolution_m:g} m (blocs de {factor} x "
            f"{factor} pixels natifs, moyenne des pixels valides) : les éléments plus "
            "fins que ce pixel ne sont plus distingués.")

    if inspection.data["aoi"]["extends_outside_raster_extent"]:
        warnings.append(
            "Une partie du périmètre est hors de l'emprise du raster ; "
            "elle ne sera pas représentée dans les masques produits."
        )

    if aoi.isEditable():
        warnings.append(
            "Le périmètre provient de l'état courant du tampon d'édition."
        )

    # En dernier : la racine n'est créée que pour un appel par ailleurs valide.
    parent, root_warnings = _output_parent(output_parent)
    warnings.extend(root_warnings)

    # Surface du périmètre (ellipsoïdale si l'ellipsoïde du projet est défini),
    # comparée par la préparation à la surface d'analyse rastérisée.
    da = distance_area(aoi.crs())
    step = PrepareLandcover(
        raster_path=Path(path_text),
        aoi_wkb=bytes(geometry.asWkb()),
        aoi_crs_wkt=aoi.crs().toWkt(),
        rgb_bands=bands,
        output_parent=parent,
        config=config,
        nir_band=nir,
        aoi_area_m2=area_m2(da, geometry),
        aoi_area_method=area_method(da),
    )
    return step, warnings

@tool(level=Level.CREATE, params={
    "raster_layer_id": Param(
        "string",
        "Identifiant du GeoTIFF local chargé dans QGIS.",
    ),
    "aoi_layer_id": Param(
        "string",
        "Identifiant de la couche polygonale du périmètre.",
    ),
    "aoi_feature_id": Param(
        "integer",
        "Identifiant QGIS de l'entité polygonale à analyser.",
    ),
    "rgb_bands": Param(
        "array",
        "Trois indices distincts dans l'ordre rouge, vert, bleu, parmi les "
        "bandes du raster (ex. [1, 2, 3] pour une orthophoto RGB + PIR).",
        items="integer",
    ),
    "validity_policy": Param(
        "string",
        "Politique explicite de validité des pixels.",
        enum=("respect_source_masks",),
    ),
    "nir_band": Param(
        "integer",
        "Indice facultatif de la bande proche infrarouge (ex. 4 pour une "
        "orthophoto IRC RGB + PIR), exportée dans image_nir.tif.",
        required=False, minimum=1,
    ),
    "working_resolution_m": Param(
        "number",
        "Taille de pixel de travail facultative en mètres, multiple entier de la "
        "résolution native (ex. 2 pour une orthophoto à 0,5 m) : moyenne par blocs, "
        "pour couvrir une zone plus grande sous la limite d'un million de pixels.",
        required=False,
    ),
    "output_parent": Param("string", _OUTPUT_PARENT_HELP, required=False),
    "source_label": Param(
        "string",
        "Nom de l'orthophoto source pour la traçabilité (ex. « BD ORTHO IRC 2022 "
        "La Réunion »), recopié dans les manifestes.",
        required=False),
    "acquisition_date": Param(
        "string",
        "Millésime de l'orthophoto : année « AAAA » ou date de prise de vue "
        "« AAAA-MM-JJ » ; repris dans l'attribut provenance des unités.",
        required=False),
})
def prepare_landcover_inputs(
    raster_layer_id: str,
    aoi_layer_id: str,
    aoi_feature_id: int,
    rgb_bands: list[int],
    validity_policy: str,
    nir_band: int | None = None,
    working_resolution_m: float | None = None,
    output_parent: str | None = None,
    source_label: str | None = None,
    acquisition_date: str | None = None,
) -> Steps:
    """Prépare les entrées OBIA dans un nouveau dossier, sans segmentation.

    GeoTIFF local d'au moins trois bandes (une orthophoto 4 bandes RGB + PIR
    est acceptée ; rgb_bands est préparée dans image_rgb.tif, nir_band si
    fourni dans image_nir.tif, les autres bandes sont ignorées), de taille
    quelconque : seule la fenêtre
    couvrant l'emprise du périmètre est lue, limitée à un million de pixels
    (≈ 25 ha à 0,5 m natifs, ≈ 400 ha avec working_resolution_m = 2). Les sorties
    sont sur la grille de travail de cette fenêtre.
    Le périmètre doit déjà partager le SCR projeté métrique du raster.
    Résultat : areas (surface du périmètre, ellipsoïdale, contre surface d'analyse
    rastérisée ; avertissement au-delà de 1 % d'écart) et slic (surface cible SLIC
    minimale pour la segmentation, à comparer aux 100 m² du calage des règles).
    Produit les rasters de préparation et leur manifeste, sans modifier
    la source ni charger de couche. Exécution par job avec annulation
    coopérative. Sorties dans <projet>/mcp_outputs/obia/ (repli
    ~/.cynogis/mcp_outputs/obia/ si le projet n'est pas enregistré).
    """
    # Avant _build_preparation_step, qui crée la racine de sortie en dernier.
    try:
        acquisition_date = parse_acquisition_date(acquisition_date)
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc
    source_label = (source_label or "").strip() or None
    step, warnings = _build_preparation_step(
        raster_layer_id=raster_layer_id,
        aoi_layer_id=aoi_layer_id,
        aoi_feature_id=aoi_feature_id,
        rgb_bands=rgb_bands,
        output_parent=output_parent,
        validity_policy=validity_policy,
        nir_band=nir_band,
        working_resolution_m=working_resolution_m,
    )
    step = replace(step, source_label=source_label, acquisition_date=acquisition_date)
    if source_label is None:
        warnings.append("source_label absent : orthophoto source non nommée dans les "
                        "manifestes (seule son empreinte est tracée).")
    if acquisition_date is None:
        warnings.append("acquisition_date absent : millésime de l'orthophoto inconnu, "
                        "noté « inconnu » dans la provenance des unités.")

    report = yield step

    excluded = report["counts"]["invalid_pixels_inside_aoi"]
    if excluded:
        warnings.append(
            f"{excluded} pixels du périmètre sont exclus "
            "par les masques source."
        )
    if report["areas"] and report["areas"]["warning"]:
        warnings.append(report["areas"]["warning"])
    # Taille cible SLIC : la valeur de calage des règles doit passer la limite de graines.
    calibrated = load_rules().validity.ranges["target_segment_area_m2"][0]
    minimum = report["slic"]["min_target_segment_area_m2"]
    if minimum > calibrated:
        warnings.append(
            f"Segmentation : target_segment_area_m2 devra valoir au moins {minimum:g} m² "
            f"(limite de 10 000 graines) ; la valeur de calage des règles ({calibrated:g} m²) "
            "sera refusée, et "
            "toute autre valeur place les classes hors du domaine de validité "
            "(« proposé_hors_domaine »). Réduire le périmètre pour rester dans le domaine.")

    directory = Path(report["output_directory"])
    outputs = [
        str(directory / filename)
        for filename in report["files"]
    ]


    return ToolResult(
        data=report,
        warnings=warnings,
        outputs=outputs,
    )


def _segmentation_directory(value: str, name: str) -> Path:
    """Résout un dossier existant sans lire son contenu."""
    if not isinstance(value, str) or not value.strip():
        raise ToolError(
            ErrorCode.INVALID_PARAMS,
            f"{name} doit être un chemin non vide.",
        )

    try:
        path = Path(value).expanduser()
        if not path.is_absolute():
            raise ToolError(
                ErrorCode.INVALID_PARAMS,
                f"{name} doit être un chemin absolu.",
            )
        resolved = path.resolve(strict=True)
        is_directory = resolved.is_dir()
    except (OSError, RuntimeError, ValueError) as exc:
        raise ToolError(
            ErrorCode.INVALID_PARAMS,
            f"{name} : dossier inaccessible ou chemin invalide.",
        ) from exc

    if not is_directory:
        raise ToolError(
            ErrorCode.INVALID_PARAMS,
            f"{name} doit désigner un dossier existant.",
        )
    return resolved


def _build_segmentation_step(
    preparation_directory: str,
    target_segment_area_m2: float,
    compactness: float,
    max_num_iter: int,
    smoothing_m: float = 2.0,
) -> tuple[SegmentLandcover, list[str]]:
    """Valide les paramètres publics sans ouvrir de manifeste ou de raster."""
    # Import local : le catalogue ne doit pas charger le module de segmentation.
    # SlicConfig lui-même ne charge pas les dépendances de calcul.
    from ..landcover_processing.segment import SlicConfig

    try:
        config = SlicConfig(
            target_segment_area_m2=target_segment_area_m2,
            compactness=compactness,
            max_num_iter=max_num_iter,
            smoothing_m=smoothing_m,
        )
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc

    source = _segmentation_directory(
        preparation_directory, "preparation_directory"
    )
    # Le parent vient toujours de la racine imposée : pas de paramètre libre ici.
    parent, warnings = _output_parent(None)

    # Même règle que les moteurs, appliquée aux chemins résolus. Les moteurs refont
    # ce contrôle et demeurent responsables de la validité des fichiers.
    if parent == source or source in parent.parents:
        raise ToolError(
            ErrorCode.INVALID_PARAMS,
            "La racine de sortie OBIA ne doit pas être dans le dossier de préparation.",
        )

    step = SegmentLandcover(
        preparation_directory=source,
        output_parent=parent,
        config=config,
    )
    return step, warnings


def _ellipsoidal_total(layer) -> Steps:
    """(surface ellipsoïdale totale en m², méthode) ; rend la main à QGIS (Pacer)."""
    da = distance_area(layer.crs())
    request = QgsFeatureRequest().setNoAttributes()
    pace = Pacer("surface ellipsoïdale des unités", layer.featureCount())
    areas = []
    for i, feature in enumerate(layer.getFeatures(request)):
        yield from pace(i)
        areas.append(area_m2(da, feature.geometry()))
    return math.fsum(areas), area_method(da)


@tool(level=Level.CREATE, params={
    "preparation_directory": Param(
        "string", "Chemin absolu du dossier produit par prepare_landcover_inputs."),
    "target_segment_area_m2": Param(
        "number",
        "Surface cible des objets SLIC en m², strictement positive ; pas un minimum "
        "garanti.",
        required=False, default=100.0),
    "compactness": Param(
        "number", "Compacité SLIC finie et strictement positive.",
        required=False, default=10.0),
    "max_num_iter": Param(
        "integer", "Nombre maximal d'itérations SLIC, entre 1 et 100.",
        required=False, default=10, minimum=1, maximum=100),
    "smoothing_m": Param(
        "number",
        "Flou gaussien (m) avant segmentation, pour ignorer les textures fines "
        "(rangs de canne, feuillage) ; 0 à 20, 0 désactive.",
        required=False, default=2.0, minimum=0, maximum=20),
    "color_distance_max": Param(
        "number",
        "Écart de couleur RGB maximal (0 à 442, unités 0..255) pour fusionner deux "
        "unités voisines ; 0 désactive la fusion par similarité.",
        required=False, default=15.0, minimum=0, maximum=442),
    "min_mapping_area_m2": Param(
        "number",
        "Surface minimale de cartographie en m² : une unité plus petite rejoint sa "
        "voisine la plus proche en couleur ; 0 désactive.",
        required=False, default=500.0, minimum=0),
    "rules_file": Param(
        "string",
        "Chemin absolu facultatif d'un fichier JSON de règles de classification (même "
        "format que config/obia_rules.json du plugin) ; omis : règles livrées.",
        required=False),
})
def delineate_landcover(
    preparation_directory: str,
    target_segment_area_m2: float = 100.0,
    compactness: float = 10.0,
    max_num_iter: int = 10,
    smoothing_m: float = 2.0,
    color_distance_max: float = 15.0,
    min_mapping_area_m2: float = 500.0,
    rules_file: str | None = None,
) -> Steps:
    """Délimite des unités homogènes à partir d'une préparation OBIA, via un job.

    Enchaîne, dans le même job, la segmentation SLIC masquée, le calcul des
    caractéristiques des objets et leur fusion en unités ; chaque étape publie son
    dossier sous <projet>/mcp_outputs/obia/ (repli ~/.cynogis/mcp_outputs/obia/).
    Produit regions.tif, delineation.gpkg (un polygone par unité) et delineation.json,
    puis ajoute la couche des unités au groupe « Cynogis ». Les unités sont des zones
    homogènes en couleur, chacune avec une classe PROPOSÉE par des règles déterministes
    (pays_code : grand poste de la nomenclature ou 0 Indéterminé, score qui n'est pas
    une probabilité, statut « proposé », règle et provenance). Règles calées à
    La Réunion (EPSG:2975) pour un domaine de paramètres (data.validity) : hors de ce
    domaine (autre résolution, lissage, fusion ou SCR, ex. Mayotte), statut
    « proposé_hors_domaine » et avertissement. Surfaces : plane
    projetée 2D par unité (area_plan_m2) et total ellipsoïdal de référence. Si la
    préparation a une bande PIR (nir_band), champ ndvi_mean : NDVI moyen par unité,
    relatif (valeurs brutes de l'image, pas des réflectances). Limites du moteur : un
    million de pixels et dix mille graines SLIC. Valeurs par défaut expérimentales.
    """
    try:
        config = DelineationConfig(color_distance_max=color_distance_max,
                                   min_mapping_area_m2=min_mapping_area_m2)
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc
    rules_path = None if rules_file is None else Path(rules_file).expanduser()
    if rules_path is not None and not rules_path.is_absolute():
        raise ToolError(ErrorCode.INVALID_PARAMS, "rules_file doit être un chemin absolu.")
    try:
        rules = load_rules(rules_path)           # refus anticipé d'un fichier invalide
    except (OSError, ValueError) as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, f"rules_file : {exc}") from exc
    segment_step, warnings = _build_segmentation_step(
        preparation_directory=preparation_directory,
        target_segment_area_m2=target_segment_area_m2,
        compactness=compactness,
        max_num_iter=max_num_iter,
        smoothing_m=smoothing_m,
    )
    preparation, parent = segment_step.preparation_directory, segment_step.output_parent

    # Erreurs et annulations des tâches non interceptées : règles des jobs inchangées.
    segmentation = yield segment_step
    segmentation_dir = Path(segmentation["output_directory"])
    features = yield ExtractLandcoverFeatures(
        preparation_directory=preparation,
        segmentation_directory=segmentation_dir,
        output_parent=parent,
    )
    features_dir = Path(features["output_directory"])
    step = DelineateLandcover(
        preparation_directory=preparation,
        segmentation_directory=segmentation_dir,
        features_directory=features_dir,
        output_parent=parent,
        config=config,
        rules_path=rules_path,
    )
    report = yield step

    directory = Path(report["output_directory"])
    layer = add_to_project(directory / "delineation.gpkg", f"Unités OBIA {report['run_id']}")
    total, method = yield from _ellipsoidal_total(layer)
    diagnostics = report["diagnostics"]
    by_code = report["classification"]["by_code"]
    warnings = [
        *warnings,
        f"Classes PROPOSÉES par des règles automatiques ({rules.provenance()}) : grands "
        "postes seulement, à valider visuellement et sur le terrain avant tout usage "
        "réglementaire ; le score n'est pas une probabilité.",
        "Limites en marches d'escalier sur la grille du raster, non simplifiées.",
        "Paramètres de fusion expérimentaux, pas une validation terrain.",
        *report["validity"]["warnings"],
    ]
    ndvi = report["ndvi"]
    if ndvi:
        warnings.append(
            "ndvi_mean : NDVI calculé sur les valeurs brutes 8 bits de l'orthophoto, pas "
            "sur des réflectances ; indice relatif, comparable seulement dans cette image.")
        if ndvi["units_without_ndvi"]:
            warnings.append(f"{ndvi['units_without_ndvi']} unités sans NDVI défini "
                            "(PIR + rouge nul sur tous leurs pixels).")
    if "0" in by_code:
        undetermined = by_code["0"]
        warnings.append(f"{undetermined['units']} unités « Indéterminé » "
                        f"({undetermined['area_plan_m2'] / 10_000:.2f} ha) : à classer.")
    if report["ndvi"] is None:
        warnings.append("Sans bande PIR : l'eau n'est jamais proposée (ombres et eau se "
                        "confondent en RGB) ; préparer avec nir_band si l'image en a une.")
    if diagnostics["isolated_small_units"]:
        warnings.append(
            f"{diagnostics['isolated_small_units']} unités isolées restent plus petites "
            "que la surface minimale de cartographie.")
    return ToolResult(
        data={
            **report,
            "segmentation": {
                "output_directory": str(segmentation_dir),
                "configuration": segmentation["configuration"],
                "diagnostics": segmentation["diagnostics"],
            },
            "features": {"output_directory": str(features_dir)},
            "layer": {"layer_id": layer.id(), "name": layer.name(),
                      "feature_count": layer.featureCount()},
            "areas": {
                "total_plan_m2": diagnostics["analysis_area_m2"],
                "total_plan_method": report["area_method"],
                "total_ellipsoidal_m2": total,
                "total_ellipsoidal_method": method,
            },
        },
        warnings=warnings,
        outputs=[str(folder / name)
                 for folder, manifest in ((segmentation_dir, segmentation),
                                          (features_dir, features), (directory, report))
                 for name in manifest["files"]],
    )
