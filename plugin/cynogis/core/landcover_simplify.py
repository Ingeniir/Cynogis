"""Contrôles de la simplification topologique des unités OBIA (native:coveragesimplify).

Pur Python : tolérance validée en pixels, écarts de surface par classe, invariants entre
couche brute et couche simplifiée (mêmes unités, mêmes attributs, même surface totale).

Tolérance : coveragesimplify applique Visvalingam-Whyatt aux arêtes partagées. Un sommet
est retiré si le triangle qu'il forme avec ses voisins a une aire inférieure à
tolérance². Le coin d'une marche d'un pixel (aire 0,5 px²) disparaît donc dès ~0,71 px
(vérifié sur une frontière en escalier : 45 → 5 sommets à 1 px, rien à 0,5 px).
Ce n'est pas un déplacement maximal garanti.
"""
from __future__ import annotations

import math
from bisect import bisect_left, bisect_right
from collections import defaultdict
from collections.abc import Mapping, Sequence
from itertools import pairwise

Point = tuple[float, float]
Ring = list[Point]

DEFAULT_TOLERANCE_PX = 1.0     # marches d'un pixel effacées dès ~0,71 px
MAX_TOLERANCE_PX = 10.0
AREA_DRIFT_WARN = 0.02          # écart relatif de surface d'une classe signalé au-delà
TOTAL_ABS_TOL_M2 = 0.01         # bruit de calcul toléré sur la surface totale
TOTAL_REL_TOL = 1e-6


def node_grid_rings(polygons: Sequence[Sequence[Ring]]) -> list[list[Ring]]:
    """Rend exacte une couverture issue d'une polygonisation de raster.

    La polygonisation ne garde que les sommets où la limite tourne : à une jonction en T
    (deux unités voisines qui se rejoignent sur la frontière d'une troisième), la
    troisième n'a pas le sommet et les deux côtés de la frontière diffèrent. GEOS juge
    alors la couverture invalide. On insère dans chaque segment horizontal ou vertical les
    sommets des autres anneaux posés dessus : ajout de sommets colinéaires seulement,
    géométries et surfaces inchangées. Les coordonnées d'un même coin de pixel sont
    égales bit à bit (même géoréférencement), d'où la comparaison exacte.
    polygons : par unité, liste d'anneaux fermés (premier point = dernier).
    """
    by_y: dict[float, set[float]] = defaultdict(set)
    by_x: dict[float, set[float]] = defaultdict(set)
    for rings in polygons:
        for ring in rings:
            for x, y in ring:
                by_y[y].add(x)
                by_x[x].add(y)
    xs_at = {y: sorted(values) for y, values in by_y.items()}
    ys_at = {x: sorted(values) for x, values in by_x.items()}

    def between(values: list[float], start: float, end: float) -> list[float]:
        low, high = min(start, end), max(start, end)
        inside = values[bisect_right(values, low):bisect_left(values, high)]
        return inside if start < end else inside[::-1]

    noded: list[list[Ring]] = []
    for rings in polygons:
        new_rings: list[Ring] = []
        for ring in rings:
            out: Ring = [ring[0]]
            for (x0, y0), (x1, y1) in pairwise(ring):
                if y0 == y1:
                    out += [(x, y0) for x in between(xs_at[y0], x0, x1)]
                elif x0 == x1:
                    out += [(x0, y) for y in between(ys_at[x0], y0, y1)]
                out.append((x1, y1))
            new_rings.append(out)
        noded.append(new_rings)
    return noded


def _positive(value: object) -> bool:
    return (not isinstance(value, bool) and isinstance(value, (int, float))
            and math.isfinite(value) and value > 0)


def resolve_tolerance(tolerance_m: float | None, pixel_size_m: float) -> float:
    """Tolérance en mètres : 1 pixel si omise, sinon ]0, 10 pixels]. ValueError sinon."""
    if not _positive(pixel_size_m):
        raise ValueError("Taille de pixel de la délimitation absente ou invalide.")
    if tolerance_m is None:
        return DEFAULT_TOLERANCE_PX * pixel_size_m
    if not _positive(tolerance_m):
        raise ValueError("tolerance_m doit être un nombre strictement positif.")
    limit = MAX_TOLERANCE_PX * pixel_size_m
    if tolerance_m > limit:
        raise ValueError(f"tolerance_m : au plus {MAX_TOLERANCE_PX:g} pixels, soit {limit:g} m "
                         f"(pixel de {pixel_size_m:g} m).")
    return float(tolerance_m)


def area_drift(raw: Mapping[str, float], simplified: Mapping[str, float],
               threshold: float = AREA_DRIFT_WARN) -> tuple[dict[str, dict], list[str]]:
    """Écart de surface par classe et classes dont |écart relatif| dépasse le seuil."""
    per_class: dict[str, dict] = {}
    flagged: list[str] = []
    for code in sorted(set(raw) | set(simplified)):
        before, after = raw.get(code, 0.0), simplified.get(code, 0.0)
        ratio = (after - before) / before if before else None
        per_class[code] = {"raw_m2": before, "simplified_m2": after,
                           "delta_m2": after - before,
                           "delta_pct": None if ratio is None else 100 * ratio}
        if (ratio is None and after > 0) or (ratio is not None and abs(ratio) > threshold):
            flagged.append(code)
    return per_class, flagged


def total_preserved(raw_m2: float, simplified_m2: float) -> bool:
    """Surface totale inchangée à la précision de calcul près (contour préservé)."""
    return math.isclose(raw_m2, simplified_m2, rel_tol=TOTAL_REL_TOL,
                        abs_tol=TOTAL_ABS_TOL_M2)


def compare_units(raw: Mapping[int, Mapping], simplified: Mapping[int, Mapping]) -> dict:
    """Unités disparues, ajoutées, et unités dont les attributs ont changé (par unit_id)."""
    return {
        "missing": sorted(set(raw) - set(simplified)),
        "added": sorted(set(simplified) - set(raw)),
        "attributes_changed": sorted(uid for uid in set(raw) & set(simplified)
                                     if dict(raw[uid]) != dict(simplified[uid])),
    }
