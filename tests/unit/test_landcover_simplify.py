"""Contrôles de simplify_landcover (core/landcover_simplify.py), sans QGIS."""
import math

import pytest

from cynogis.core.landcover_simplify import (
    area_drift,
    compare_units,
    node_grid_rings,
    resolve_tolerance,
    total_preserved,
)


def test_default_tolerance_is_one_pixel():
    assert resolve_tolerance(None, 0.5) == 0.5
    assert resolve_tolerance(None, 1.0) == 1.0


def test_tolerance_bounds_in_pixels():
    assert resolve_tolerance(5.0, 0.5) == 5.0        # 10 pixels : borne incluse
    with pytest.raises(ValueError, match="10 pixels"):
        resolve_tolerance(5.01, 0.5)


@pytest.mark.parametrize("tolerance", [0, -1, math.inf, math.nan, True, "1"])
def test_bad_tolerance_is_refused(tolerance):
    with pytest.raises(ValueError):
        resolve_tolerance(tolerance, 1.0)


@pytest.mark.parametrize("pixel", [None, 0, -0.5, math.nan, True])
def test_bad_pixel_size_is_refused(pixel):
    with pytest.raises(ValueError, match="pixel"):
        resolve_tolerance(None, pixel)


def test_area_drift_per_class_and_two_percent_threshold():
    raw = {"1": 1000.0, "2": 1000.0, "3": 1000.0}
    simplified = {"1": 1020.0, "2": 979.0, "3": 1000.0}  # +2 % juste, -2,1 %, 0
    per_class, flagged = area_drift(raw, simplified)
    assert flagged == ["2"]
    assert per_class["1"]["delta_m2"] == pytest.approx(20.0)
    assert per_class["2"]["delta_pct"] == pytest.approx(-2.1)
    assert per_class["3"]["delta_pct"] == 0


def test_class_appearing_or_vanishing_is_flagged():
    per_class, flagged = area_drift({"1": 500.0}, {"2": 10.0})
    assert flagged == ["1", "2"]
    assert per_class["1"]["simplified_m2"] == 0.0 and per_class["2"]["delta_pct"] is None


def test_total_preserved_within_calculation_noise():
    assert total_preserved(1_000_000.0, 1_000_000.005)
    assert not total_preserved(1_000_000.0, 1_000_010.0)


def test_compare_units_detects_missing_added_and_changed_attributes():
    raw = {1: {"pays_code": "3", "status": "proposé"}, 2: {"pays_code": "2"},
           3: {"pays_code": "1"}}
    simplified = {1: {"pays_code": "3", "status": "proposé"}, 2: {"pays_code": "1"},
                  4: {"pays_code": "1"}}
    assert compare_units(raw, simplified) == {
        "missing": [3], "added": [4], "attributes_changed": [2]}


def test_node_grid_rings_inserts_t_junction_vertices():
    """A sous B et C : la limite B|C tombe sur le bord haut de A, qui n'a pas ce sommet."""
    a = [[(0, 0), (2, 0), (2, 1), (0, 1), (0, 0)]]
    b = [[(0, 1), (1, 1), (1, 2), (0, 2), (0, 1)]]
    c = [[(1, 1), (2, 1), (2, 2), (1, 2), (1, 1)]]
    d = [[(3, 0), (4, 0), (4, 3), (3, 3), (3, 0)]]          # à l'écart : inchangé
    noded_a, noded_b, noded_c, noded_d = node_grid_rings([a, b, c, d])
    assert noded_a == [[(0, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 0)]]
    assert (noded_b, noded_c, noded_d) == ([b[0]], [c[0]], [d[0]])


def test_node_grid_rings_handles_vertical_edges_and_holes():
    outer = [(0, 0), (3, 0), (3, 3), (0, 3), (0, 0)]
    hole = [(1, 1), (1, 2), (2, 2), (2, 1), (1, 1)]
    left = [[(1, 1), (1.5, 1), (1.5, 2), (1, 2), (1, 1)]]   # remplit la moitié du trou
    right = [[(1.5, 1), (2, 1), (2, 2), (1.5, 2), (1.5, 1)]]
    noded = node_grid_rings([[outer, hole], left, right])
    assert noded[0][1] == [(1, 1), (1, 2), (1.5, 2), (2, 2), (2, 1), (1.5, 1), (1, 1)]


def test_node_grid_rings_is_idempotent():
    """Une couverture déjà exacte (sortie neuve de delineate) : aucun sommet ajouté."""
    polygons = [[[(0, 0), (2, 0), (2, 1), (0, 1), (0, 0)]],
                [[(0, 1), (1, 1), (1, 2), (0, 2), (0, 1)]],
                [[(1, 1), (2, 1), (2, 2), (1, 2), (1, 1)]]]
    once = node_grid_rings(polygons)
    assert node_grid_rings(once) == once
