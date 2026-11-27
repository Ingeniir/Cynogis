"""Classification déterministe des unités OBIA en grands postes de paysage (v1).

Pur Python : ni QGIS, ni NumPy. Les seuils viennent d'un fichier de règles JSON
(config/obia_rules.json par défaut), jamais du code. Les règles sont évaluées dans
l'ordre ; la première dont toutes les conditions sont remplies donne le code. Une règle
qui utilise une caractéristique absente (ex. ndvi_mean sans bande PIR) est ignorée ;
une règle marquée « only_without » (ex. ["ndvi_mean"]) n'est évaluée que si ces
caractéristiques sont absentes (règles de repli RGB quand la bande PIR manque).
Aucune règle satisfaite : classe par défaut (« Indéterminé »).

Score : marge de la condition la plus juste, rapportée à l'échelle de la caractéristique,
bornée à [0, 1]. 0 = au ras du seuil, 1 = loin du seuil. Ce n'est PAS une probabilité.

Caractéristiques par unité (voir unit_features) :
    brightness   moyenne de R, G, B (0..255)
    exg          excès de vert normalisé (2G - R - B) / (R + G + B), -1..2
    blue_ratio   B / (R + G + B)
    saturation   (max - min) / max des moyennes RGB, 0..1
    texture      écart-type des pixels de l'unité, moyen sur R, G, B (0..255)
    ndvi_mean    NDVI moyen (valeurs brutes), si la préparation a une bande PIR
    area_m2      surface plane de l'unité
"""
from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from .landscape import BY_CODE

FEATURES = ("brightness", "exg", "blue_ratio", "saturation", "texture", "ndvi_mean",
            "area_m2")
DEFAULT_RULES_FILE = Path(__file__).resolve().parents[1] / "config" / "obia_rules.json"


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
class Rules:
    name: str
    version: str
    status: str
    default_code: str
    scales: Mapping[str, float]
    rules: tuple[Rule, ...]
    sha256: str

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
                 tuple(rules), sha256)


def load_rules(path: Path | None = None) -> Rules:
    """Lit et valide un fichier de règles (par défaut, celui livré avec le plugin)."""
    path = Path(path) if path is not None else DEFAULT_RULES_FILE
    raw = path.read_bytes()
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise ValueError(f"Règles OBIA illisibles ({path.name}) : {exc}") from exc
    return parse_rules(data, hashlib.sha256(raw).hexdigest())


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
