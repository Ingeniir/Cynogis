"""Classification déterministe des unités OBIA en grands postes de paysage (v1).

Pur Python : ni QGIS, ni NumPy. Les seuils viennent d'un fichier de règles JSON
(config/obia_rules.json par défaut), jamais du code. Les règles sont évaluées dans
l'ordre ; la première dont toutes les conditions sont remplies donne le code. Une règle
qui utilise une caractéristique absente (ex. ndvi_mean sans bande PIR) est ignorée ;
une règle marquée « only_without » (ex. ["ndvi_mean"]) n'est évaluée que si ces
caractéristiques sont absentes (règles de repli RGB quand la bande PIR manque).
Aucune règle satisfaite : classe par défaut (« Indéterminé »).

Domaine de validité (« validity ») : paramètres du calage (taille de pixel, lissage,
fusion, SCR). Hors domaine, les classes restent proposées mais marquées
« proposé_hors_domaine » (voir check_validity).

Score : marge de la condition la plus juste, rapportée à l'échelle de la caractéristique,
bornée à [0, 1]. 0 = au ras du seuil, 1 = loin du seuil. Ce n'est PAS une probabilité.

Caractéristiques par unité (voir unit_features) :
    brightness   moyenne de R, G, B (0..255)
    exg          excès de vert normalisé (2G - R - B) / (R + G + B), -1..2
    blue_ratio   B / (R + G + B)
    saturation   (max - min) / max des moyennes RGB, 0..1
    texture      écart-type intra-objet de l'unité sqrt(Σ n_i·s_i² / N), moyen sur
                 R, G, B (0..255) ; l'écart entre moyennes des objets n'y entre pas
    ndvi_mean    NDVI moyen (valeurs brutes), si la préparation a une bande PIR
    area_m2      surface plane de l'unité
"""
from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .landscape import BY_CODE

FEATURES = ("brightness", "exg", "blue_ratio", "saturation", "texture", "ndvi_mean",
            "area_m2")
DEFAULT_RULES_FILE = Path(__file__).resolve().parents[1] / "config" / "obia_rules.json"
# Paramètres de délimitation bornés par le bloc « validity » des règles.
VALIDITY_RANGES = ("pixel_size_m", "target_segment_area_m2", "smoothing_m",
                   "color_distance_max", "min_mapping_area_m2")
STATUS_IN_DOMAIN = "proposé"
STATUS_OUT_OF_DOMAIN = "proposé_hors_domaine"


@dataclass(frozen=True)
class Condition:
    feature: str
    minimum: float | None
    maximum: float | None


@dataclass(frozen=True)
class Rule:
    id: str
    code: str
    conditions: tuple[Condition, ...]
    only_without: tuple[str, ...] = ()


@dataclass(frozen=True)
class Validity:
    calibration_area: str
    ranges: Mapping[str, tuple[float, float]]
    crs: tuple[str, ...]
    radiometry: Radiometry | None = None
    vintage: VintageCheck | None = None


@dataclass(frozen=True)
class VintageCheck:
    """SCR où le millésime de l'ortho est comparé à un événement (ex. cyclone Chido)."""
    crs: tuple[str, ...]
    event: str
    event_date: str                               # AAAA-MM-JJ


@dataclass(frozen=True)
class Radiometry:
    """Luminosité médiane de calage : écart au-delà de la tolérance = avertissement seul."""
    brightness_median: Mapping[float, float]      # taille de pixel (m) → médiane 0..255
    tolerance: float
    gain_sensitivity: str


@dataclass(frozen=True)
class Rules:
    name: str
    version: str
    status: str
    default_code: str
    scales: Mapping[str, float]
    rules: tuple[Rule, ...]
    sha256: str
    validity: Validity | None = None

    def provenance(self) -> str:
        return f"OBIA règles {self.name} v{self.version} ({self.status})"


def _number(value: object, where: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(
            value):
        raise ValueError(f"{where} : nombre fini attendu.")
    return float(value)


def _code(value: object, where: str) -> str:
    code = str(value or "").strip()
    if code not in BY_CODE:
        raise ValueError(f"{where} : code {code!r} hors nomenclature.")
    return code


def _parse_validity(raw: object) -> Validity:
    if not isinstance(raw, Mapping):
        raise ValueError("Règles OBIA : bloc « validity » (domaine du calage) obligatoire.")
    area = str(raw.get("calibration_area") or "").strip()
    if not area:
        raise ValueError("validity.calibration_area obligatoire.")
    ranges = {}
    for name in VALIDITY_RANGES:
        bounds = raw.get(name)
        if not isinstance(bounds, Mapping):
            raise ValueError(f"validity.{name} : objet {{min, max}} attendu.")
        low = _number(bounds.get("min"), f"validity.{name}.min")
        high = _number(bounds.get("max"), f"validity.{name}.max")
        if low < 0 or low > high:
            raise ValueError(f"validity.{name} : 0 <= min <= max attendu.")
        ranges[name] = (low, high)
    crs = raw.get("crs")
    if (not isinstance(crs, list) or not crs
            or not all(isinstance(c, str) and c.startswith("EPSG:") for c in crs)):
        raise ValueError("validity.crs : liste non vide de codes « EPSG:… » attendue.")
    return Validity(area, ranges, tuple(crs),
                    _parse_radiometry(raw.get("radiometry_warning_only")),
                    _parse_vintage(raw.get("vintage_check")))


def _parse_vintage(raw: object) -> VintageCheck | None:
    if raw is None:
        return None
    where = "validity.vintage_check"
    if not isinstance(raw, Mapping):
        raise ValueError(f"{where} : objet attendu.")
    crs = raw.get("crs")
    event = str(raw.get("event") or "").strip()
    event_date = str(raw.get("event_date") or "")
    if (not isinstance(crs, list) or not crs
            or not all(isinstance(c, str) and c.startswith("EPSG:") for c in crs)):
        raise ValueError(f"{where}.crs : liste non vide de codes « EPSG:… » attendue.")
    try:
        date.fromisoformat(event_date)
    except ValueError:
        raise ValueError(f"{where}.event_date : date « AAAA-MM-JJ » attendue.") from None
    if not event or len(event_date) != 10:
        raise ValueError(f"{where} : event et event_date « AAAA-MM-JJ » obligatoires.")
    return VintageCheck(tuple(crs), event, event_date)


def _vintage_warning(check: VintageCheck, acquisition_date: str | None,
                     ortho_source: str | None) -> str:
    """Rappel du millésime de l'ortho par rapport à l'événement (dates ISO comparables)."""
    event = f"{check.event} ({check.event_date})"
    if acquisition_date and len(acquisition_date) == 10:
        before = acquisition_date < check.event_date
    elif acquisition_date and acquisition_date[:4] != check.event_date[:4]:
        before = acquisition_date[:4] < check.event_date[:4]
    else:
        before = None                             # inconnue ou même année : indécidable
    if before is True:
        return (f"Ortho antérieure au {event} (prise de vue {acquisition_date}) : "
                "végétation potentiellement disparue, bâti potentiellement détruit ; "
                "l'image ne représente plus l'occupation du sol actuelle.")
    if before is False:
        return (f"Ortho postérieure au {event} (prise de vue {acquisition_date}) : "
                "végétation possiblement défoliée ou en reprise, à ne pas confondre "
                "avec une végétation basse ou un sol nu.")
    known = (f"millésime {acquisition_date} sans date précise"
             if acquisition_date else "millésime inconnu")
    source = f", {ortho_source}" if ortho_source else ""
    return (f"Vérifier le millésime de l'orthophoto ({known}{source}) par rapport au "
            f"{event} : antérieure, elle ne représente plus l'occupation du sol actuelle ; "
            "postérieure, la végétation peut être défoliée.")


def _parse_radiometry(raw: object) -> Radiometry | None:
    if raw is None:
        return None
    where = "validity.radiometry_warning_only"
    medians = raw.get("brightness_median_by_pixel_size_m") if isinstance(raw, Mapping) else None
    if not isinstance(medians, Mapping) or not medians:
        raise ValueError(f"{where}.brightness_median_by_pixel_size_m : objet non vide attendu.")
    parsed = {}
    for size, value in medians.items():
        try:
            pixel = float(size)
        except ValueError:
            raise ValueError(f"{where} : taille de pixel {size!r} invalide.") from None
        median = _number(value, f"{where}.brightness_median_by_pixel_size_m.{size}")
        if pixel <= 0 or not 0 < median <= 255:
            raise ValueError(f"{where} : pixel > 0 et médiane dans ]0, 255] attendus.")
        parsed[pixel] = median
    tolerance = _number(raw.get("tolerance"), f"{where}.tolerance")
    if not 0 < tolerance < 1:
        raise ValueError(f"{where}.tolerance : relative, dans ]0, 1[.")
    return Radiometry(parsed, tolerance, str(raw.get("gain_sensitivity") or "").strip())


def _radiometry(radiometry: Radiometry, median: object, pixel: object) -> dict:
    """Écart de la luminosité médiane réelle à celle du calage (pixel le plus proche)."""
    sizes = sorted(radiometry.brightness_median)
    size = (sizes[0] if pixel is None
            else min(sizes, key=lambda s: (abs(s - float(pixel)), s)))
    reference = radiometry.brightness_median[size]
    deviation = None if median is None else float(median) / reference - 1
    return {"brightness_median": median, "reference_brightness_median": reference,
            "reference_pixel_size_m": size, "relative_deviation": deviation,
            "tolerance": radiometry.tolerance,
            "within_tolerance": None if deviation is None
            else abs(deviation) <= radiometry.tolerance,
            "effect": "avertissement seul, statut des unités inchangé"}


def parse_rules(data: Mapping, sha256: str = "") -> Rules:
    """Valide un jeu de règles (objet JSON déjà décodé). ValueError si invalide."""
    if not isinstance(data, Mapping) or data.get("schema_version") != 1:
        raise ValueError("Règles OBIA : schema_version 1 attendu.")
    scales = data.get("scales")
    if not isinstance(scales, Mapping) or set(scales) - set(FEATURES):
        raise ValueError(f"Règles OBIA : « scales » doit couvrir des caractéristiques de "
                         f"{', '.join(FEATURES)}.")
    parsed_scales = {name: _number(value, f"scales.{name}") for name, value in scales.items()}
    if any(value <= 0 for value in parsed_scales.values()):
        raise ValueError("Règles OBIA : les échelles doivent être strictement positives.")
    rules = []
    seen = set()
    for index, raw in enumerate(data.get("rules") or ()):
        where = f"rules[{index}]"
        rule_id = str(raw.get("id") or "").strip() if isinstance(raw, Mapping) else ""
        if not rule_id or rule_id in seen:
            raise ValueError(f"{where} : identifiant absent ou en double.")
        seen.add(rule_id)
        conditions = []
        for position, item in enumerate(raw.get("all") or ()):
            spot = f"{where}.all[{position}]"
            feature = item.get("feature") if isinstance(item, Mapping) else None
            if feature not in FEATURES:
                raise ValueError(f"{spot} : caractéristique inconnue {feature!r}.")
            if feature not in parsed_scales:
                raise ValueError(f"{spot} : échelle manquante pour {feature}.")
            low = item.get("min")
            high = item.get("max")
            low = None if low is None else _number(low, f"{spot}.min")
            high = None if high is None else _number(high, f"{spot}.max")
            if (low is None and high is None) or (low is not None and high is not None
                                                and low > high):
                raise ValueError(f"{spot} : min et/ou max cohérents attendus.")
            conditions.append(Condition(feature, low, high))
        if not conditions:
            raise ValueError(f"{where} : au moins une condition attendue.")
        only_without = tuple(raw.get("only_without") or ())
        if set(only_without) - set(FEATURES):
            raise ValueError(f"{where}.only_without : caractéristique inconnue.")
        rules.append(Rule(rule_id, _code(raw.get("code"), where), tuple(conditions),
                          only_without))
    if not rules:
        raise ValueError("Règles OBIA : aucune règle.")
    for key in ("name", "version", "status"):
        if not str(data.get(key) or "").strip():
            raise ValueError(f"Règles OBIA : « {key} » obligatoire.")
    return Rules(str(data["name"]), str(data["version"]), str(data["status"]),
                 _code(data.get("default_code"), "default_code"), parsed_scales,
                 tuple(rules), sha256, _parse_validity(data.get("validity")))


def load_rules(path: Path | None = None) -> Rules:
    """Lit et valide un fichier de règles (par défaut, celui livré avec le plugin)."""
    path = Path(path) if path is not None else DEFAULT_RULES_FILE
    raw = path.read_bytes()
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise ValueError(f"Règles OBIA illisibles ({path.name}) : {exc}") from exc
    return parse_rules(data, hashlib.sha256(raw).hexdigest())


def check_validity(rules: Rules, actual: Mapping[str, object],
                   ortho_source: str | None = None,
                   acquisition_date: str | None = None) -> dict:
    """Compare les paramètres réels d'une délimitation au domaine de validité des règles.

    actual : valeurs de VALIDITY_RANGES (None = inconnue, donc hors domaine), « crs »
    (« EPSG:… » ou None) et « brightness_median » (luminosité médiane des unités,
    pondérée par la surface) : comparée au calage, avertissement seul, jamais de
    changement de statut. Retour (sérialisable JSON) : in_domain, status des unités
    classées, gaps (paramètre, valeur, domaine) et warnings. SCR hors domaine : rappel
    que les règles viennent d'ailleurs ; SCR de validity.vintage_check (Mayotte) :
    millésime de l'ortho (acquisition_date, « AAAA » ou « AAAA-MM-JJ ») comparé à la
    date de l'événement de la configuration (cyclone Chido).
    """
    validity = rules.validity
    if validity is None:
        raise ValueError("Règles sans domaine de validité.")
    gaps = []
    for name, (low, high) in validity.ranges.items():
        value = actual.get(name)
        if value is None or not low - 1e-9 <= float(value) <= high + 1e-9:
            gaps.append({"parameter": name, "value": value,
                         "expected": {"min": low, "max": high}})
    crs = actual.get("crs")
    if crs not in validity.crs:
        gaps.append({"parameter": "crs", "value": crs, "expected": list(validity.crs)})
    warnings = []
    if gaps:
        detail = " ; ".join(
            f"{gap['parameter']} = {gap['value']} (domaine {_expected(gap['expected'])})"
            for gap in gaps)
        warnings.append(
            f"Hors du domaine de validité des règles {rules.name} v{rules.version} "
            f"(calage : {validity.calibration_area}) : {detail}. Classes marquées "
            f"« {STATUS_OUT_OF_DOMAIN} » : seuils non garantis, à recaler ou à valider "
            "entièrement.")
    if crs not in validity.crs:
        warnings.append(
            f"Règles calées sur {validity.calibration_area} ({', '.join(validity.crs)}) ; "
            f"SCR de la grille : {crs or 'inconnu'}. Les seuils de couleur et de texture "
            "ne sont pas transposables sans recalage local.")
    radiometry = None
    if validity.radiometry is not None:
        radiometry = _radiometry(validity.radiometry, actual.get("brightness_median"),
                                 actual.get("pixel_size_m"))
        if radiometry["within_tolerance"] is False:
            sensitivity = validity.radiometry.gain_sensitivity
            warnings.append(
                f"Luminosité médiane du périmètre {radiometry['brightness_median']:.1f} : "
                f"{radiometry['relative_deviation']:+.0%} par rapport au calage "
                f"({radiometry['reference_brightness_median']:g} à "
                f"{radiometry['reference_pixel_size_m']:g} m ; tolérance "
                f"±{radiometry['tolerance']:.0%}). Les seuils de luminosité sont absolus"
                f"{f' : {sensitivity}' if sensitivity else ''}. Vérifier l'orthophoto "
                "(autre millésime ou mosaïque, ombres, saison) ; l'écart peut aussi venir "
                "de la seule composition du périmètre (zone surtout boisée ou bâtie). "
                "Avertissement seul : statut des unités inchangé.")
    if validity.vintage is not None and crs in validity.vintage.crs:
        warnings.append(_vintage_warning(validity.vintage, acquisition_date, ortho_source))
    return {
        "calibration_area": validity.calibration_area,
        "parameters": {**{name: actual.get(name) for name in VALIDITY_RANGES}, "crs": crs},
        "in_domain": not gaps,
        "unit_status": STATUS_OUT_OF_DOMAIN if gaps else STATUS_IN_DOMAIN,
        "gaps": gaps,
        "ortho_source": ortho_source,
        "acquisition_date": acquisition_date,
        "radiometry": radiometry,
        "warnings": warnings,
    }


def _expected(expected) -> str:
    if isinstance(expected, list):
        return ", ".join(expected)
    low, high = expected["min"], expected["max"]
    return f"{low:g}" if low == high else f"{low:g} à {high:g}"


def unit_features(rgb_mean: Sequence[float], rgb_std: Sequence[float],
                  ndvi_mean: float | None, area_m2: float) -> dict[str, float | None]:
    """Caractéristiques d'une unité à partir de ses moyennes et écarts-types RGB."""
    red, green, blue = (float(v) for v in rgb_mean)
    total = red + green + blue
    highest = max(red, green, blue)
    return {
        "brightness": total / 3,
        "exg": (2 * green - red - blue) / total if total else 0.0,
        "blue_ratio": blue / total if total else 0.0,
        "saturation": (highest - min(red, green, blue)) / highest if highest else 0.0,
        "texture": sum(float(v) for v in rgb_std) / 3,
        "ndvi_mean": None if ndvi_mean is None else float(ndvi_mean),
        "area_m2": float(area_m2),
    }


def classify(features: Mapping[str, float | None],
             rules: Rules) -> tuple[str, float | None, str | None]:
    """(code, score, identifiant de règle) ; (défaut, None, None) si aucune règle."""
    for rule in rules.rules:
        if any(features.get(name) is not None for name in rule.only_without):
            continue
        margins = []
        for condition in rule.conditions:
            value = features.get(condition.feature)
            if value is None:
                break
            scale = rules.scales[condition.feature]
            if condition.minimum is not None:
                margins.append((value - condition.minimum) / scale)
            if condition.maximum is not None:
                margins.append((condition.maximum - value) / scale)
        else:
            if min(margins) >= 0:
                return rule.code, round(min(1.0, min(margins)), 3), rule.id
    return rules.default_code, None, None
