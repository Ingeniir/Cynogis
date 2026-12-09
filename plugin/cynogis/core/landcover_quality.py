"""Indicateurs de qualité d'une classification OBIA contre une référence de contrôle.

Pur Python. Entrée : surfaces d'intersection (m²) par couple (classe proposée, classe de
référence), mesurées ailleurs (intersections réelles). La référence sert de CONTRÔLE,
jamais d'entrée de la classification.

Les unités « Indéterminé » (code 0) ne sont ni justes ni fausses : leur surface est
rapportée à part (part non classée) et exclue du taux d'accord, qui porte sur la surface
classée et comparable.
"""
from __future__ import annotations

import math
from collections.abc import Mapping

UNDETERMINED = "0"


def group_of(code: str) -> str:
    """Grand poste d'un code de nomenclature : « 2.1.1 » → « 2 », « 0 » → « 0 »."""
    return str(code).strip().split(".")[0]


def confusion_metrics(matrix: Mapping[tuple[str, str], float]) -> dict:
    """Taux d'accord, précision et rappel par classe, kappa, désaccords de Pontius.

    Désaccord (Pontius et Millones, 2011), sur la même surface classée que le taux
    d'accord : quantité Q = Σ|proposé_c - référence_c| / 2N (erreur sur la part de chaque
    classe) ; allocation A = Σ 2·min(commission_c, omission_c) / 2N (bonne part, mauvais
    endroit). Q + A = 1 - taux d'accord.

    matrix : {(classe proposée, classe de référence): surface m²}. Classes proposées
    « 0 » : part non classée, hors du calcul d'accord. Référence « 0 » sous une unité
    classée : rapportée à part (reference_undetermined_m2), hors du calcul d'accord.
    """
    classified = {key: area for key, area in matrix.items()
                  if UNDETERMINED not in key and area > 0}
    undetermined = math.fsum(area for (pred, _), area in matrix.items()
                             if pred == UNDETERMINED and area > 0)
    # Référence « 0 » : le contrôle ne tranche pas, ni accord ni erreur (symétrique).
    reference_undetermined = math.fsum(area for (pred, ref), area in matrix.items()
                                       if pred != UNDETERMINED and ref == UNDETERMINED
                                       and area > 0)
    total = math.fsum(classified.values())
    classes = sorted({c for key in classified for c in key})
    predicted = {c: math.fsum(a for (p, _), a in classified.items() if p == c)
                 for c in classes}
    reference = {c: math.fsum(a for (_, r), a in classified.items() if r == c)
                 for c in classes}
    agreed = math.fsum(classified.get((c, c), 0.0) for c in classes)
    overall = agreed / total if total else None
    expected = (math.fsum(predicted[c] * reference[c] for c in classes) / total ** 2
                if total else None)
    if total:
        quantity = math.fsum(abs(predicted[c] - reference[c]) for c in classes) / (2 * total)
        allocation = math.fsum(
            2 * min(predicted[c] - classified.get((c, c), 0.0),
                    reference[c] - classified.get((c, c), 0.0))
            for c in classes) / (2 * total)
    else:
        quantity = allocation = None
    kappa = (None if overall is None or expected is None or expected == 1
             else (overall - expected) / (1 - expected))
    per_class = {
        c: {
            "predicted_m2": predicted[c],
            "reference_m2": reference[c],
            "agreement_m2": classified.get((c, c), 0.0),
            # précision (« user's accuracy ») : part de la surface proposée c qui est c ;
            # rappel (« producer's accuracy ») : part de la référence c retrouvée.
            "precision": classified.get((c, c), 0.0) / predicted[c] if predicted[c] else None,
            "recall": classified.get((c, c), 0.0) / reference[c] if reference[c] else None,
        }
        for c in classes
    }
    compared = total + undetermined + reference_undetermined
    return {
        "compared_m2": compared,
        "classified_m2": total,
        "undetermined_m2": undetermined,
        "reference_undetermined_m2": reference_undetermined,
        "undetermined_share": undetermined / compared if compared else None,
        "overall_agreement": overall,
        "kappa": kappa,
        "quantity_disagreement": quantity,
        "allocation_disagreement": allocation,
        "per_class": per_class,
    }
