"""Configuration métier de la délimitation OBIA.

Ce module ne dépend ni de QGIS ni du moteur d'imagerie.

Les surfaces et les distances sont exprimées dans les unités terrain.
Le contrôle du SCR et de la résolution réelle appartient à la préparation
des données, pas à ce module.
"""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from pathlib import Path


def _validate_number(
        name: str,
        value: object,
        *,
        allow_zero: bool = False,
) -> None:
    """Refuse les valeurs non numériques, infinies ou hors domaine."""
    # bool hérite de int: le rejeter explicitement.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} doit être un nombre.")

    try:
        finite = math.isfinite(value)
    except OverflowError as exc:
        raise ValueError(f"{name} est trop grand.") from exc

    if not finite:
        raise ValueError(f"{name} doit être fini.")

    if allow_zero:
        if value < 0:
            raise ValueError(f"{name} doit être positif ou nul.")
    elif value <= 0:
        raise ValueError(f"{name} doit être strictement positif.")

def validate_rgb_bands(
        rgb_bands: list[int],
        band_count: int,
) -> tuple[int, int, int]:
    """Valide les indices des bandes dans l'ordre rouge, vert, bleu.

    Cette fonction vérifie uniquement les indices.
    Elle ne prouve pas que ces bandes correspondent réellement au RGB.
    """
    if (
        isinstance(band_count, bool)
        or not isinstance(band_count, int)
        or band_count < 1
    ):
        raise ValueError("band_count doit être un entier strictement positif.")

    if not isinstance(rgb_bands, list) or len(rgb_bands) != 3:
        raise ValueError("rgb_bands doit contenir exactement trois indices.")

    if any(
        isinstance(band, bool) or not isinstance(band, int)
        for band in rgb_bands
    ):
        raise ValueError("Les indices de rgb_bands doivent être des entiers.")

    if len(set(rgb_bands)) != 3:
        raise ValueError("Les trois indices de rgb_bands doivent être distincts.")

    if any(band < 1 or band > band_count for band in rgb_bands):
        raise ValueError(
            f"Les indices de rgb_bands doivent être compris entre 1 et {band_count}."
        )

    return rgb_bands[0], rgb_bands[1], rgb_bands[2]

def validate_nir_band(nir_band: object, rgb_bands, band_count: int) -> int | None:
    """Indice facultatif de la bande proche infrarouge, distinct des bandes RGB.

    None : pas de bande PIR. Ne prouve pas que la bande est réellement du PIR.
    """
    if nir_band is None:
        return None
    if isinstance(nir_band, bool) or not isinstance(nir_band, int):
        raise ValueError("nir_band doit être un entier ou omis.")
    if not 1 <= nir_band <= band_count:
        raise ValueError(f"nir_band doit être compris entre 1 et {band_count}.")
    if nir_band in rgb_bands:
        raise ValueError("nir_band doit être distinct des bandes RGB.")
    return nir_band


def aoi_window(envelope, geotransform, width: int, height: int) -> tuple[int, int, int, int]:
    """Fenêtre pixel (xoff, yoff, largeur, hauteur) couvrant l'emprise du périmètre.

    envelope : (xmin, xmax, ymin, ymax), ordre d'OGR GetEnvelope, dans le SCR de la grille.
    geotransform : grille GDAL nord en haut, sans rotation (transform[5] < 0).
    Bornée au raster ; tout pixel dont le centre est dans le périmètre y figure
    (arrondi vers l'extérieur). ValueError si le périmètre ne recouvre pas le raster.
    """
    xmin, xmax, ymin, ymax = (float(v) for v in envelope)
    x0, step_x, _, y0, _, step_y = geotransform
    col0 = max(0, math.floor((xmin - x0) / step_x))
    col1 = min(width, math.ceil((xmax - x0) / step_x))
    row0 = max(0, math.floor((ymax - y0) / step_y))
    row1 = min(height, math.ceil((ymin - y0) / step_y))
    if col1 <= col0 or row1 <= row0:
        raise ValueError("Le périmètre ne recouvre pas l'emprise du raster.")
    return col0, row0, col1 - col0, row1 - row0


@dataclass(frozen=True)
class PreparationConfig:
    """Configuration de la préparation native des entrées OBIA.

    La politique de validité est obligatoire.
    Cette première version ne permet pas d'ignorer les masques source.
    max_pixels porte sur la grille de travail couvrant le périmètre, pas sur le
    raster entier.

    working_resolution_m :
        None = résolution native. Sinon taille de pixel de travail en mètres, multiple
        entier de la résolution native (voir resampling_factor) : moyenne par blocs.
    """

    validity_policy: str
    max_pixels: int = 1_000_000
    working_resolution_m: float | None = None

    def __post_init__(self) -> None:
        if self.validity_policy != "respect_source_masks":
            raise ValueError(
                "validity_policy doit être 'respect_source_masks'. "
                "Les autres politiques ne sont pas encore implémentées."
            )

        if (
            isinstance(self.max_pixels, bool)
            or not isinstance(self.max_pixels, int)
            or self.max_pixels <= 0
        ):
            raise ValueError("max_pixels doit être un entier strictement positif.")

        if self.working_resolution_m is not None:
            _validate_number("working_resolution_m", self.working_resolution_m)

    def to_dict(self) -> dict:
        return asdict(self)


MAX_RESAMPLING_FACTOR = 20


def resampling_factor(working_resolution_m: float | None, native_m: float) -> int:
    """Facteur entier k entre la résolution de travail et la résolution native.

    None : 1 (pas de rééchantillonnage). Sinon working_resolution_m doit valoir k fois
    la taille du pixel natif (tolérance relative 1e-6), avec 1 <= k <= 20 : un bloc de
    k x k pixels natifs devient un pixel de travail, sans décalage de grille.
    """
    if working_resolution_m is None:
        return 1
    _validate_number("working_resolution_m", working_resolution_m)
    factor = round(working_resolution_m / native_m)
    if factor < 1 or not math.isclose(factor * native_m, working_resolution_m,
                                      rel_tol=1e-6, abs_tol=0):
        raise ValueError(
            f"working_resolution_m doit être un multiple entier de la résolution native "
            f"({native_m:g} m), par exemple {native_m * 2:g} ou {native_m * 4:g} m.")
    if factor > MAX_RESAMPLING_FACTOR:
        raise ValueError(f"working_resolution_m : au plus {MAX_RESAMPLING_FACTOR} fois la "
                         f"résolution native ({native_m * MAX_RESAMPLING_FACTOR:g} m).")
    return factor


def coarse_window(xoff: int, yoff: int, width: int, height: int,
                  factor: int) -> tuple[int, int, int, int]:
    """Fenêtre de travail (en pixels de travail) couvrant une fenêtre native.

    Les blocs restent alignés sur l'origine du raster : bloc (i, j) = pixels natifs
    [i*k, (i+1)*k). Le dernier bloc peut déborder du raster (complété par l'appelant).
    """
    col0, row0 = xoff // factor, yoff // factor
    col1 = -(-(xoff + width) // factor)
    row1 = -(-(yoff + height) // factor)
    return col0, row0, col1 - col0, row1 - row0


def resolve_output_parent(requested: object, root: Path) -> Path:
    """Dossier parent des sorties OBIA, toujours dans la racine imposée par Cynogis.

    root : racine existante, absolue et déjà résolue par l'appelant.
    requested None (paramètre omis) : la racine elle-même.
    Sinon : chemin absolu d'un dossier existant dont le chemin résolu (liens
    symboliques, jonctions, noms courts, « .. ») est la racine ou un descendant.

    ValueError en cas de refus : jamais de repli ni de redirection silencieuse.
    """
    if not root.is_absolute():
        raise ValueError("La racine de sortie doit être un chemin absolu.")
    if requested is None:
        return root
    if not isinstance(requested, str) or not requested.strip():
        raise ValueError("output_parent doit être omis ou être un chemin non vide.")
    try:
        path = Path(requested).expanduser()
        if not path.is_absolute():
            raise ValueError("output_parent doit être un chemin absolu.")
        resolved = path.resolve(strict=True)
        is_directory = resolved.is_dir()
    except (OSError, RuntimeError) as exc:
        raise ValueError("output_parent : dossier inaccessible ou chemin invalide.") from exc
    if not is_directory:
        raise ValueError("output_parent doit désigner un dossier existant.")
    if resolved != root and root not in resolved.parents:
        raise ValueError(
            f"output_parent est extérieur à la racine de sortie OBIA ({root}) : "
            "refusé, aucune redirection. Omettre output_parent pour utiliser la racine."
        )
    return resolved


@dataclass(frozen=True)
class DelineationConfig:
    """Fusion des objets segmentés en unités délimitées.

    color_distance_max :
        distance euclidienne maximale entre moyennes RGB (unités 0..255) pour
        fusionner deux unités voisines. 0 : aucune fusion par similarité.

    min_mapping_area_m2 :
        une unité plus petite est rattachée à sa voisine la plus proche en
        couleur. Une unité sans voisine (îlot isolé) est conservée et signalée.

    Valeurs par défaut réglées sur l'orthophoto IGN de Saint-Pierre (0,5 m) pour des
    unités de la taille d'une parcelle ; expérimentales, pas une validation terrain.
    """

    color_distance_max: float = 15.0
    min_mapping_area_m2: float = 500.0

    def __post_init__(self) -> None:
        _validate_number("color_distance_max", self.color_distance_max, allow_zero=True)
        _validate_number("min_mapping_area_m2", self.min_mapping_area_m2, allow_zero=True)
        if self.color_distance_max > 442:  # diagonale du cube RGB : tout fusionner
            raise ValueError("color_distance_max doit être au plus 442.")

    def to_dict(self) -> dict:
        return asdict(self)


# Contrôle qualité de la préparation (pas un seuil réglementaire) : écart relatif admis
# entre la surface du périmètre et la surface d'analyse rastérisée.
AOI_AREA_TOLERANCE = 0.01


def compare_aoi_area(aoi_area_m2: float, aoi_area_method: str,
                     analysis_area_m2: float) -> dict:
    """Surface du périmètre (ellipsoïdale) contre surface d'analyse (pixels, plane).

    L'écart vient surtout du périmètre hors emprise du raster, des pixels exclus par
    les masques et de la rastérisation au centre des pixels (périmètre petit ou étroit).
    Le passage plan/ellipsoïde n'y pèse que le facteur d'échelle UTM au carré
    (≈ +0,01 % à La Réunion, ≈ -0,08 % à Mayotte). warning : texte ou None.
    """
    aoi = float(aoi_area_m2)
    analysis = float(analysis_area_m2)
    if not math.isfinite(aoi) or aoi <= 0 or not math.isfinite(analysis) or analysis < 0:
        raise ValueError("Surfaces du périmètre et d'analyse invalides.")
    deviation = analysis / aoi - 1
    warning = None
    if abs(deviation) > AOI_AREA_TOLERANCE:
        warning = (
            f"Surface d'analyse {analysis / 10_000:.4f} ha : {deviation:+.1%} par rapport "
            f"au périmètre ({aoi / 10_000:.4f} ha, {aoi_area_method}) ; tolérance "
            f"±{AOI_AREA_TOLERANCE:.0%}. Vérifier : périmètre hors de l'emprise du raster, "
            "pixels exclus par les masques source, périmètre petit ou étroit par rapport au "
            "pixel (rastérisation au centre des pixels). Le passage plan/ellipsoïde n'explique "
            "que ≈ 0,01 % (La Réunion) à 0,08 % (Mayotte).")
    return {
        "aoi_area_m2": aoi,
        "aoi_area_method": aoi_area_method,
        "analysis_area_m2": analysis,
        "analysis_area_method": "plane, surface projetée 2D (pixels d'analyse fois "
                                "surface d'un pixel de travail)",
        "relative_deviation": deviation,
        "tolerance": AOI_AREA_TOLERANCE,
        "warning": warning,
    }
