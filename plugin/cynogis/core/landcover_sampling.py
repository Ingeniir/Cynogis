"""Échantillonnage stratifié d'une carte OBIA et estimateur d'Olofsson et al. (2014).

Pur Python. Référence : Olofsson P., Foody G. M., Herold M., Stehman S. V., Woodcock C. E.,
Wulder M. A. (2014), « Good practices for estimating area and assessing accuracy of land
change », Remote Sensing of Environment 148:42-57 (équations 4 à 7 et 10 à 13).

Strates i = classes de la carte (grands postes, dont « 0 » non classé) ; classes de
référence j (jamais « 0 » : un point indéterminable est exclu avant l'estimation).
W_i = A_i / A (surfaces de la carte au moment du plan), n_ij = points de la strate i dont
la référence vaut j, n_i. = points utilisables de la strate i.

La strate « 0 » n'a pas de classe de référence « 0 » : elle ne compte jamais comme juste
dans la précision globale, mais ses points répartissent la surface non classée entre les
classes de référence (surfaces ajustées) et comptent comme omissions (précision
producteur).
"""

from __future__ import annotations

import json
import math
from collections.abc import Mapping
from pathlib import Path

from .landcover_quality import UNDETERMINED

DEFAULT_CONFIG_FILE = (Path(__file__).resolve().parents[1] / "config"
                       / "landcover_sampling.json")
_KEYS = ("target_standard_error_overall", "alternative_standard_error_overall",
         "expected_user_accuracy", "min_per_stratum", "z_95",
         "reference_excluded_warning_rate", "default_seed", "expected_crs")


def load_config(path: Path = DEFAULT_CONFIG_FILE) -> dict:
    """Paramètres de l'échantillonnage (jamais écrits en dur) ; ValueError si incomplets."""
    config = json.loads(Path(path).read_text(encoding="utf-8"))
    missing = [key for key in _KEYS if key not in config]
    if missing:
        raise ValueError(f"{path} : clé(s) manquante(s) {', '.join(missing)}.")
    for key in ("target_standard_error_overall", "alternative_standard_error_overall"):
        if not 0 < float(config[key]) < 1:
            raise ValueError(f"{path} : {key} doit être dans ]0, 1[.")
    accuracy = config["expected_user_accuracy"]
    for value in (accuracy["default"], *accuracy.get("by_code", {}).values()):
        if not 0 < float(value) < 1:
            raise ValueError(f"{path} : précision utilisateur attendue hors de ]0, 1[.")
    if int(config["min_per_stratum"]) < 2:
        raise ValueError(f"{path} : min_per_stratum doit valoir au moins 2.")
    return config


def expected_accuracy(config: Mapping, code: str) -> float:
    accuracy = config["expected_user_accuracy"]
    return float(accuracy.get("by_code", {}).get(code, accuracy["default"]))


def sample_size(weights: Mapping[str, float], user_accuracy: Mapping[str, float],
                target_se: float) -> float:
    """Équation 13, forme approchée (terme en 1/N négligé) : n = (Σ W_i·S_i / S(Ô))²,
    S_i = √(U_i·(1 - U_i)), U_i = précision utilisateur attendue de la strate i."""
    # U s'applique aussi à la strate « 0 » (jamais juste) : échantillon surdimensionné
    # par prudence.
    spread = math.fsum(w * math.sqrt(user_accuracy[k] * (1 - user_accuracy[k]))
                       for k, w in weights.items() if w > 0)
    return (spread / target_se) ** 2


def _ratio(n_ij: float, n_i: int) -> float:
    return n_ij / n_i if n_i else 0.0


def _variance_term(w: float, p: float, n_i: int) -> float | None:
    """W²·p·(1 - p) / (n_i. - 1) ; None si n_i. < 2 (variance non estimable)."""
    if w == 0:
        return 0.0
    if n_i < 2:
        return None
    return w * w * p * (1 - p) / (n_i - 1)


def _sum(terms) -> float | None:
    terms = list(terms)
    return None if any(t is None for t in terms) else math.fsum(terms)


def _sqrt(value: float | None) -> float | None:
    return None if value is None else math.sqrt(max(value, 0.0))


def estimate(counts: Mapping[tuple[str, str], int], weights: Mapping[str, float],
             total_area: float, z: float) -> dict:
    """Estimateur stratifié d'Olofsson (2014).

    counts : {(strate de la carte, classe de référence): nombre de points utilisables}.
    weights : {strate: W_i}, toutes les strates de la carte (somme 1).
    total_area : A, surface totale de la carte (m²). z : quantile de l'IC (1,96 à 95 %).

    ValueError si une strate de poids non nul n'a aucun point utilisable. Une strate à un
    seul point garde ses proportions mais rend les variances qui la touchent non
    estimables (None).
    """
    unknown = sorted({i for i, _ in counts} - set(weights))
    if unknown:
        raise ValueError(f"Strate(s) des points absente(s) des poids : {', '.join(unknown)}.")
    strata = sorted(k for k, w in weights.items() if w > 0)
    if abs(math.fsum(weights.values()) - 1) > 1e-9:
        raise ValueError("Les poids W_i des strates ne somment pas à 1.")
    n_i = {i: sum(c for (s, _), c in counts.items() if s == i) for i in strata}
    empty = [i for i in strata if n_i[i] == 0]
    if empty:
        raise ValueError(f"Strate(s) sans point utilisable : {', '.join(empty)} ; "
                         "estimation impossible.")
    if any(j == UNDETERMINED for _, j in counts):
        raise ValueError("Une référence « 0 » doit être exclue avant l'estimation.")
    classes = sorted({j for (_, j), c in counts.items() if c > 0}
                     | {i for i in strata if i != UNDETERMINED})

    def n(i, j):
        return counts.get((i, j), 0)

    # (4) proportions de surface p̂_ij = W_i·n_ij / n_i.
    p = {(i, j): weights[i] * n(i, j) / n_i[i] for i in strata for j in classes}
    column = {j: math.fsum(p[(i, j)] for i in strata) for j in classes}

    areas = {}
    for k in classes:
        # (10) S(p̂_.k) ; (11) S(Â_k) = A·S(p̂_.k) ; (12) IC = Â_k ± z·S(Â_k)
        se_p = _sqrt(_sum(_variance_term(weights[i], _ratio(n(i, k), n_i[i]), n_i[i])
                          for i in strata))
        se_a = None if se_p is None else total_area * se_p
        areas[k] = {"proportion": column[k], "area_m2": total_area * column[k],
                    "se_m2": se_a, "ci_m2": None if se_a is None else z * se_a}

    users = {}
    for i in strata:
        if i == UNDETERMINED:
            continue
        u = _ratio(n(i, i), n_i[i])
        # (6) V(Û_i) = Û_i·(1 - Û_i) / (n_i. - 1)
        se = _sqrt(_variance_term(1.0, u, n_i[i]))
        users[i] = {"accuracy": u, "se": se, "ci": None if se is None else z * se,
                    "n": n_i[i]}

    producers = {}
    for j in classes:
        if column[j] == 0:
            producers[j] = {"accuracy": None, "se": None, "ci": None}
            continue
        accuracy = p.get((j, j), 0.0) / column[j]
        # (7), surfaces à la place des nombres de pixels (l'échelle se simplifie) :
        # V(P̂_j) = [W_j²·(1 - P̂_j)²·Û_j(1 - Û_j)/(n_j. - 1)
        #           + P̂_j²·Σ_{i≠j} W_i²·(n_ij/n_i.)(1 - n_ij/n_i.)/(n_i. - 1)] / p̂_.j²
        own = 0.0
        if j in strata:
            term = _variance_term(weights[j], _ratio(n(j, j), n_i[j]), n_i[j])
            own = None if term is None else (1 - accuracy) ** 2 * term
        others = _sum(_variance_term(weights[i], _ratio(n(i, j), n_i[i]), n_i[i])
                      for i in strata if i != j)
        variance = (None if own is None or others is None
                    else (own + accuracy ** 2 * others) / column[j] ** 2)
        se = _sqrt(variance)
        producers[j] = {"accuracy": accuracy, "se": se, "ci": None if se is None else z * se}

    # (5) Ô = Σ p̂_jj ; V(Ô) = Σ W_i²·Û_i(1 - Û_i)/(n_i. - 1), strate « 0 » sans terme.
    overall = math.fsum(p.get((j, j), 0.0) for j in classes)
    se_overall = _sqrt(_sum(_variance_term(weights[i], users[i]["accuracy"], n_i[i])
                            for i in users))
    # Sur la seule surface classée : W'_i = W_i / (1 - W_0), 1 - W_0 connu (carte).
    classified_share = 1 - weights.get(UNDETERMINED, 0.0)
    overall_classified = overall / classified_share if classified_share else None
    se_classified = (None if se_overall is None or not classified_share
                     else se_overall / classified_share)
    return {
        "strata": strata, "classes": classes, "n_per_stratum": n_i,
        "proportions": {f"{i}|{j}": p[(i, j)] for i in strata for j in classes},
        "areas": areas,
        "overall_accuracy": {"accuracy": overall, "se": se_overall,
                             "ci": None if se_overall is None else z * se_overall},
        "overall_accuracy_classified": {
            "accuracy": overall_classified, "se": se_classified,
            "ci": None if se_classified is None else z * se_classified},
        "user_accuracy": users, "producer_accuracy": producers,
    }
