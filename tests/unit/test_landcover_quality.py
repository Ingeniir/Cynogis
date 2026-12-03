"""Indicateurs de qualité de la classification OBIA (core/landcover_quality.py)."""
import pytest

from cynogis.core.landcover_quality import confusion_metrics, group_of


def test_group_of():
    assert group_of("2.1.1") == "2" and group_of("3") == "3" and group_of(" 0 ") == "0"


def test_matrice_calculee_a_la_main():
    # Proposé x référence, m² : 2/2 = 60, 2/3 = 20, 3/3 = 15, 3/2 = 5 ; indéterminé 25.
    metrics = confusion_metrics({("2", "2"): 60, ("2", "3"): 20, ("3", "3"): 15,
                                 ("3", "2"): 5, ("0", "2"): 25})
    assert metrics["classified_m2"] == 100 and metrics["undetermined_m2"] == 25
    assert metrics["compared_m2"] == 125
    assert metrics["undetermined_share"] == pytest.approx(0.2)
    assert metrics["overall_agreement"] == pytest.approx(0.75)
    # Accord attendu par hasard : (80*65 + 20*35) / 100² = 0.59 ; kappa = 0.16/0.41.
    assert metrics["kappa"] == pytest.approx((0.75 - 0.59) / (1 - 0.59))
    two = metrics["per_class"]["2"]
    assert two["precision"] == pytest.approx(60 / 80) and two["recall"] == pytest.approx(60 / 65)
    three = metrics["per_class"]["3"]
    assert three["precision"] == pytest.approx(15 / 20)
    assert three["recall"] == pytest.approx(15 / 35)


def test_cas_limites():
    empty = confusion_metrics({})
    assert empty["overall_agreement"] is None and empty["kappa"] is None
    assert empty["undetermined_share"] is None
    only_undetermined = confusion_metrics({("0", "1"): 10})
    assert only_undetermined["undetermined_share"] == 1.0
    assert only_undetermined["overall_agreement"] is None
    perfect = confusion_metrics({("1", "1"): 10})
    assert perfect["overall_agreement"] == 1.0 and perfect["kappa"] is None  # hasard = 1
    # Classe de référence jamais proposée : rappel nul, précision indéfinie.
    missed = confusion_metrics({("1", "1"): 10, ("1", "5"): 10})
    assert missed["per_class"]["5"]["precision"] is None
    assert missed["per_class"]["5"]["recall"] == 0.0


def test_reference_indeterminee_exclue_symetriquement():
    # 1 ha proposé 1 / référence 1, 1 ha proposé 1 / référence « 0 » : le contrôle ne
    # tranche pas sur le second, qui n'est ni accord ni erreur.
    metrics = confusion_metrics({("1", "1"): 10_000, ("1", "0"): 10_000})
    assert metrics["overall_agreement"] == 1.0
    assert metrics["reference_undetermined_m2"] == 10_000
    assert metrics["compared_m2"] == 20_000 and "0" not in metrics["per_class"]
