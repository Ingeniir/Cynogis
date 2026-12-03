"""Classification déterministe des unités OBIA (core/landcover_classify.py), sans QGIS."""
import copy
import json

import pytest

from cynogis.core.landcover_classify import (
    DEFAULT_RULES_FILE,
    FEATURES,
    check_validity,
    classify,
    load_rules,
    parse_rules,
    unit_features,
)
from cynogis.core.landscape import BY_CODE, GROUPS

BASE = {
    "schema_version": 1, "name": "essai", "version": "1", "status": "test",
    "default_code": "0",
    "validity": {
        "calibration_area": "Saint-Pierre, La Réunion",
        "pixel_size_m": {"min": 0.5, "max": 1.0}, "smoothing_m": {"min": 2, "max": 2},
        "target_segment_area_m2": {"min": 100, "max": 100},
        "vintage_check": {"crs": ["EPSG:4471"], "event": "cyclone Chido",
                          "event_date": "2024-12-14"},
        "color_distance_max": {"min": 15, "max": 15},
        "min_mapping_area_m2": {"min": 500, "max": 500}, "crs": ["EPSG:2975"],
        "radiometry_warning_only": {
            "brightness_median_by_pixel_size_m": {"0.5": 86.0, "1.0": 94.0},
            "tolerance": 0.05, "gain_sensitivity": "10 % de gain : 6 à 16 % de surface"},
    },
    "scales": {"exg": 0.1, "brightness": 50, "ndvi_mean": 0.2},
    "rules": [
        {"id": "vert_pir", "code": "3", "all": [{"feature": "ndvi_mean", "min": 0.4}]},
        {"id": "vert_rgb", "code": "2", "only_without": ["ndvi_mean"],
         "all": [{"feature": "exg", "min": 0.1}, {"feature": "brightness", "max": 150}]},
    ],
}


def _features(**values):
    base = dict.fromkeys(FEATURES)
    base.update(values)
    return base


def test_regles_livrees_valides_et_dans_la_nomenclature():
    rules = load_rules()
    assert DEFAULT_RULES_FILE.name == "obia_rules.json"
    assert rules.default_code == "0" and len(rules.sha256) == 64
    assert all(rule.code in BY_CODE for rule in rules.rules)
    assert {rule.code for rule in rules.rules} <= set(GROUPS)  # grands postes seulement
    assert "4" not in {rule.code for rule in rules.rules}      # zones humides : jamais
    assert "expérimental" in rules.status


def test_premiere_regle_satisfaite_et_score():
    rules = parse_rules(BASE)
    # Marge min : exg (0.2-0.1)/0.1 = 1 ; luminosité (150-100)/50 = 1 → score 1.
    assert classify(_features(exg=0.2, brightness=100), rules) == ("2", 1.0, "vert_rgb")
    # Au ras du seuil : score 0 ; marge bornée à 1 au-delà.
    assert classify(_features(exg=0.1, brightness=100), rules) == ("2", 0.0, "vert_rgb")
    assert classify(_features(exg=0.9, brightness=0), rules)[1] == 1.0
    assert classify(_features(exg=0.05, brightness=100), rules) == ("0", None, None)


def test_regles_pir_et_repli_rgb():
    rules = parse_rules(BASE)
    # Avec NDVI : la règle RGB de repli n'est jamais évaluée.
    assert classify(_features(ndvi_mean=0.5, exg=0.3, brightness=100), rules)[0] == "3"
    assert classify(_features(ndvi_mean=0.1, exg=0.3, brightness=100), rules)[0] == "0"
    # Sans NDVI : la règle PIR est ignorée, le repli RGB s'applique.
    assert classify(_features(exg=0.3, brightness=100), rules)[0] == "2"


@pytest.mark.parametrize(("change", "message"), [
    (lambda d: d.update(schema_version=2), "schema_version"),
    (lambda d: d["scales"].update(inconnue=1), "scales"),
    (lambda d: d["scales"].update(exg=0), "strictement positives"),
    (lambda d: d["rules"][0].update(code="9.9.9"), "hors nomenclature"),
    (lambda d: d.update(default_code="x"), "hors nomenclature"),
    (lambda d: d["rules"][1].update(id="vert_pir"), "double"),
    (lambda d: d["rules"][0]["all"][0].update(feature="texture"), "échelle manquante"),
    (lambda d: d["rules"][0]["all"][0].update(feature="pente"), "inconnue"),
    (lambda d: d["rules"][0]["all"][0].update(min=None), "min et/ou max"),
    (lambda d: d["rules"][0]["all"][0].update(max=0.1), "min et/ou max"),
    (lambda d: d["rules"][0]["all"][0].update(min=True), "nombre fini"),
    (lambda d: d["rules"][0].update(all=[]), "au moins une condition"),
    (lambda d: d["rules"][1].update(only_without=["pente"]), "only_without"),
    (lambda d: d.update(rules=[]), "aucune règle"),
    (lambda d: d.update(status=""), "status"),
    (lambda d: d.pop("validity"), "validity"),
    (lambda d: d["validity"].pop("smoothing_m"), "smoothing_m"),
    (lambda d: d["validity"]["pixel_size_m"].update(min=2), "min <= max"),
    (lambda d: d["validity"].update(crs=[]), "validity.crs"),
    (lambda d: d["validity"].update(crs=["2975"]), "validity.crs"),
    (lambda d: d["validity"].update(calibration_area=""), "calibration_area"),
    (lambda d: d["validity"].pop("target_segment_area_m2"), "target_segment_area_m2"),
    (lambda d: d["validity"]["vintage_check"].update(event_date="déc. 2024"), "event_date"),
    (lambda d: d["validity"]["vintage_check"].update(crs=[]), "vintage_check.crs"),
    (lambda d: d["validity"]["radiometry_warning_only"].update(tolerance=0), "tolerance"),
    (lambda d: d["validity"]["radiometry_warning_only"].update(
        brightness_median_by_pixel_size_m={}), "objet non vide"),
    (lambda d: d["validity"]["radiometry_warning_only"].update(
        brightness_median_by_pixel_size_m={"x": 90}), "taille de pixel"),
])
def test_regles_invalides_refusees(change, message):
    data = copy.deepcopy(BASE)
    change(data)
    with pytest.raises(ValueError, match=message):
        parse_rules(data)


def test_fichier_illisible(tmp_path):
    bad = tmp_path / "regles.json"
    bad.write_text("{", encoding="utf-8")
    with pytest.raises(ValueError, match="illisibles"):
        load_rules(bad)
    good = tmp_path / "ok.json"
    good.write_text(json.dumps(BASE), encoding="utf-8")
    assert load_rules(good).name == "essai"


def test_caracteristiques_d_unite():
    features = unit_features([100, 150, 50], [10, 20, 30], 0.42, 250.0)
    assert features["brightness"] == 100
    assert features["exg"] == pytest.approx((300 - 150) / 300)
    assert features["blue_ratio"] == pytest.approx(50 / 300)
    assert features["saturation"] == pytest.approx((150 - 50) / 150)
    assert features["texture"] == 20
    assert features["ndvi_mean"] == 0.42 and features["area_m2"] == 250.0
    black = unit_features([0, 0, 0], [0, 0, 0], None, 1.0)
    assert black["exg"] == black["blue_ratio"] == black["saturation"] == 0.0
    assert black["ndvi_mean"] is None


REUNION_1M = {"pixel_size_m": 1.0, "target_segment_area_m2": 100.0, "smoothing_m": 2.0,
              "color_distance_max": 15.0, "min_mapping_area_m2": 500.0, "crs": "EPSG:2975"}


def test_regles_livrees_domaine_du_calage_v2():
    validity = load_rules().validity
    assert validity.crs == ("EPSG:2975",)
    assert validity.ranges["pixel_size_m"] == (0.5, 1.0)
    for pixel in (0.5, 1.0):
        assert check_validity(load_rules(), {**REUNION_1M, "pixel_size_m": pixel})["in_domain"]


def test_dans_le_domaine():
    report = check_validity(parse_rules(BASE), REUNION_1M, ortho_source="ortho.tif")
    assert report["in_domain"] and report["unit_status"] == "proposé"
    assert report["gaps"] == [] and report["warnings"] == []
    assert report["parameters"]["crs"] == "EPSG:2975"


def test_hors_domaine_mayotte():
    actual = {"pixel_size_m": 2.0, "target_segment_area_m2": 100.0, "smoothing_m": 2.0,
              "color_distance_max": 30.0, "min_mapping_area_m2": 500.0, "crs": "EPSG:4471"}
    report = check_validity(parse_rules(BASE), actual, ortho_source="C:/ortho_2023.tif")
    assert not report["in_domain"] and report["unit_status"] == "proposé_hors_domaine"
    assert {g["parameter"]: g["value"] for g in report["gaps"]} == {
        "pixel_size_m": 2.0, "color_distance_max": 30.0, "crs": "EPSG:4471"}
    text = " | ".join(report["warnings"])
    assert "proposé_hors_domaine" in text and "pixel_size_m = 2.0 (domaine 0.5 à 1)" in text
    assert "Règles calées sur Saint-Pierre, La Réunion" in text
    assert "Chido" in text and "C:/ortho_2023.tif" in text
    assert report["ortho_source"] == "C:/ortho_2023.tif"


def test_parametre_inconnu_ou_autre_scr_hors_domaine():
    rules = parse_rules(BASE)
    report = check_validity(rules, {**REUNION_1M, "smoothing_m": None})
    assert [g["parameter"] for g in report["gaps"]] == ["smoothing_m"]
    other = check_validity(rules, {**REUNION_1M, "crs": "EPSG:32740"})
    assert not other["in_domain"]
    assert not any("Chido" in w for w in other["warnings"])     # Mayotte seulement


def test_radiometrie_dans_la_tolerance_sans_avertissement():
    report = check_validity(parse_rules(BASE), {**REUNION_1M, "brightness_median": 97.0})
    radiometry = report["radiometry"]
    assert radiometry["reference_pixel_size_m"] == 1.0
    assert radiometry["within_tolerance"] and report["warnings"] == []
    assert radiometry["relative_deviation"] == pytest.approx(3 / 94)


def test_radiometrie_hors_tolerance_avertissement_seul():
    rules = parse_rules(BASE)
    report = check_validity(rules, {**REUNION_1M, "pixel_size_m": 0.5,
                                    "brightness_median": 74.0})
    radiometry = report["radiometry"]
    assert radiometry["reference_brightness_median"] == 86.0      # pixel le plus proche
    assert radiometry["within_tolerance"] is False
    assert report["in_domain"] and report["unit_status"] == "proposé"   # statut inchangé
    (warning,) = report["warnings"]
    assert "-14%" in warning and "10 % de gain" in warning
    assert "composition" in warning and "statut des unités inchangé" in warning
    unknown = check_validity(rules, REUNION_1M)                  # médiane absente
    assert unknown["radiometry"]["within_tolerance"] is None and unknown["warnings"] == []


def test_regles_livrees_radiometrie_du_calage():
    radiometry = load_rules().validity.radiometry
    assert radiometry.tolerance == 0.05
    assert set(radiometry.brightness_median) == {0.5, 1.0}


MAYOTTE = {**REUNION_1M, "crs": "EPSG:4471"}


@pytest.mark.parametrize(("acquisition", "expected", "absent"), [
    ("2022", "Ortho antérieure au cyclone Chido (2024-12-14)", "postérieure"),
    ("2024-06-30", "végétation potentiellement disparue", "défoliée ou"),
    ("2025-03-01", "Ortho postérieure au cyclone Chido", "potentiellement disparue"),
    ("2026", "défoliée", "potentiellement disparue"),
    ("2024", "millésime 2024 sans date précise, C:/ortho.tif", "Ortho "),
    (None, "millésime inconnu, C:/ortho.tif", "Ortho "),
])
def test_millesime_et_cyclone_chido(acquisition, expected, absent):
    report = check_validity(parse_rules(BASE), MAYOTTE, ortho_source="C:/ortho.tif",
                            acquisition_date=acquisition)
    (chido,) = [w for w in report["warnings"] if "Chido" in w]
    assert expected in chido and absent not in chido
    assert report["acquisition_date"] == acquisition


def test_regles_livrees_chido_et_cible_slic_en_configuration():
    validity = load_rules().validity
    assert validity.vintage.event_date == "2024-12-14"
    assert validity.vintage.crs == ("EPSG:4471",)
    assert validity.ranges["target_segment_area_m2"] == (100.0, 100.0)
    report = check_validity(load_rules(), {**REUNION_1M, "target_segment_area_m2": 400.0})
    assert [g["parameter"] for g in report["gaps"]] == ["target_segment_area_m2"]
