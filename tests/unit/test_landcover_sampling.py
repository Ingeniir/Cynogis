"""Estimateur d'Olofsson et al. (2014), RSE 148:42-57, contre l'exemple publié (section 5).

Strates et classes dans l'ordre du papier : 1 déforestation, 2 gain forestier,
3 forêt stable, 4 non-forêt stable. A = 900 000 ha (surfaces en ha ici).
"""

import json
import math

import pytest

from cynogis.core import landcover_sampling as ls
from cynogis.core import sampling

ROWS = [[66, 0, 5, 4], [0, 55, 8, 12], [1, 0, 153, 11], [2, 1, 9, 313]]
CODES = ["1", "2", "3", "4"]
COUNTS = {(CODES[i], CODES[j]): ROWS[i][j] for i in range(4) for j in range(4)}
WEIGHTS = {"1": 0.02, "2": 0.015, "3": 0.32, "4": 0.645}
A_HA = 900_000.0


@pytest.fixture(scope="module")
def result():
    return ls.estimate(COUNTS, WEIGHTS, A_HA, 1.96)


def test_published_areas_and_ci(result):
    published = {"1": (21_158, 6_158), "2": (11_686, 3_756), "3": (285_770, 15_510),
                 "4": (581_386, 16_282)}
    for code, (area, ci) in published.items():
        assert abs(result["areas"][code]["area_m2"] - area) <= 0.5
        assert abs(result["areas"][code]["ci_m2"] - ci) <= 0.5


def test_published_overall_accuracy_and_sample_size(result):
    assert abs(result["overall_accuracy"]["accuracy"] - 0.95) <= 0.005
    assert abs(result["overall_accuracy"]["ci"] - 0.02) <= 0.005
    n = ls.sample_size(WEIGHTS, {"1": 0.7, "2": 0.6, "3": 0.9, "4": 0.95}, 0.01)
    assert math.ceil(n) == 641


def test_full_computation_of_cynogis_5e(result):
    """Valeurs calculées à 1e-5 près. Précision producteur et son IC : NON recoupés avec
    la publication (calcul complet de la formule 7)."""
    rel = 1e-5
    expected_areas = [21_157.762, 11_686.154, 285_769.930, 581_386.154]
    expected_se = [3_141.650, 1_916.238, 7_913.182, 8_306.968]
    for code, area, se in zip(CODES, expected_areas, expected_se, strict=True):
        assert result["areas"][code]["area_m2"] == pytest.approx(area, rel=rel)
        assert result["areas"][code]["se_m2"] == pytest.approx(se, rel=rel)
    assert result["overall_accuracy"]["accuracy"] == pytest.approx(0.946512, rel=rel)
    assert result["overall_accuracy"]["se"] == pytest.approx(0.009430, rel=1e-4)
    users = [(0.880000, 0.037776), (0.733333, 0.051407), (0.927273, 0.020278),
             (0.963077, 0.010476)]
    producers = [(0.748661, 0.108832), (0.847156, 0.129800), (0.934509, 0.017512),
                 (0.961609, 0.009368)]
    for code, (u, su), (pr, sp) in zip(CODES, users, producers, strict=True):
        assert result["user_accuracy"][code]["accuracy"] == pytest.approx(u, rel=rel)
        assert result["user_accuracy"][code]["se"] == pytest.approx(su, rel=1e-4)
        assert result["producer_accuracy"][code]["accuracy"] == pytest.approx(pr, rel=rel)
        assert result["producer_accuracy"][code]["se"] == pytest.approx(sp, rel=1e-4)


def test_properties(result):
    assert math.fsum(result["proportions"].values()) == pytest.approx(1.0, abs=1e-12)
    assert math.fsum(a["area_m2"] for a in result["areas"].values()) == pytest.approx(A_HA)
    for code in CODES:  # P̂_j = A·p̂_jj / Â_j
        p_jj = result["proportions"][f"{code}|{code}"]
        assert result["producer_accuracy"][code]["accuracy"] == pytest.approx(
            A_HA * p_jj / result["areas"][code]["area_m2"])
    # Sans strate « 0 », les deux précisions globales sont égales.
    assert result["overall_accuracy_classified"] == result["overall_accuracy"]


def test_undetermined_stratum_never_correct_and_redistributes_area():
    weights = {"0": 0.2, "1": 0.4, "2": 0.4}
    counts = {("0", "1"): 30, ("0", "2"): 20, ("1", "1"): 45, ("1", "2"): 5,
              ("2", "2"): 50}
    out = ls.estimate(counts, weights, 1000.0, 1.96)
    assert "0" not in out["user_accuracy"] and "0" not in out["classes"]
    assert out["areas"]["1"]["area_m2"] == pytest.approx(1000 * (0.2 * 0.6 + 0.4 * 0.9))
    overall = out["overall_accuracy"]["accuracy"]
    assert overall == pytest.approx(0.4 * 0.9 + 0.4 * 1.0)
    assert out["overall_accuracy_classified"]["accuracy"] == pytest.approx(overall / 0.8)
    assert out["overall_accuracy_classified"]["se"] == pytest.approx(
        out["overall_accuracy"]["se"] / 0.8)
    # Les points de la strate 0 sont des omissions pour la classe 1.
    assert out["producer_accuracy"]["1"]["accuracy"] < 1


def test_refusals_and_unestimable_variance():
    with pytest.raises(ValueError, match="sans point"):
        ls.estimate({("1", "1"): 5}, {"1": 0.5, "2": 0.5}, 1.0, 1.96)
    with pytest.raises(ValueError, match="« 0 »"):
        ls.estimate({("1", "0"): 5, ("1", "1"): 5}, {"1": 1.0}, 1.0, 1.96)
    with pytest.raises(ValueError, match="absente"):
        ls.estimate({("1", "1"): 5, ("9", "1"): 5}, {"1": 1.0}, 1.0, 1.96)
    out = ls.estimate({("1", "1"): 1, ("2", "2"): 10}, {"1": 0.5, "2": 0.5}, 1.0, 1.96)
    assert out["user_accuracy"]["1"]["se"] is None
    assert out["overall_accuracy"]["se"] is None
    assert out["user_accuracy"]["2"]["se"] == 0.0


def test_shipped_config_and_allocation(tmp_path):
    config = ls.load_config()
    assert config["target_standard_error_overall"] == 0.02
    assert ls.expected_accuracy(config, "3") == 0.80
    weights = {"0": 0.1, "1": 0.2, "2": 0.3, "3": 0.25, "5": 0.15}
    n = math.ceil(ls.sample_size(weights, {k: 0.8 for k in weights}, 0.02))
    assert n == 400
    total = max(n, 5 * config["min_per_stratum"])
    allocated = sampling.allocate(total, weights, "proportional", config["min_per_stratum"])
    assert sum(allocated.values()) == 400 and min(allocated.values()) >= 50
    broken = tmp_path / "c.json"
    broken.write_text(json.dumps({"version": "1"}), encoding="utf-8")
    with pytest.raises(ValueError, match="manquante"):
        ls.load_config(broken)
