"""Non-régression des règles OBIA livrées sur le jeu de calage de Saint-Pierre, sans QGIS.

La fixture (scripts/build_obia_calibration_fixture.py) donne, par unité, les
caractéristiques et la classe des règles au moment de la génération : ce n'est pas une
étiquette experte, le test détecte un changement de comportement, il ne valide rien.
"""
import csv
import hashlib
from pathlib import Path

from cynogis.core.landcover_classify import DEFAULT_RULES_FILE, classify, load_rules

FIXTURE = Path(__file__).parent / "fixtures" / "obia_calibration_saint_pierre.csv"
FEATURES = ("brightness", "exg", "blue_ratio", "saturation", "texture")
REGENERATE = ("Si le changement des règles est voulu : relancer "
              "scripts/build_obia_calibration_fixture.py sur les dossiers features_* du "
              "calage, vérifier l'écart de classes produit, puis commiter la fixture.")


def _fixture():
    lines = FIXTURE.read_text(encoding="utf-8").splitlines()
    header = dict(line[2:].split(": ", 1) for line in lines
                  if line.startswith("# ") and ": " in line[2:])
    rows = list(csv.DictReader(line for line in lines if not line.startswith("#")))
    return header, rows


def test_fixture_correspond_aux_regles_livrees():
    header, _ = _fixture()
    digest = hashlib.sha256(
        DEFAULT_RULES_FILE.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    assert header["rules_sha256"] == digest, (
        f"config/obia_rules.json (v{load_rules().version}) a changé depuis la fixture "
        f"(v{header['rules_version']}). {REGENERATE}")


def test_accord_surfacique_sur_le_calage():
    _, rows = _fixture()
    rules = load_rules()
    assert {row["pixel_size_m"] for row in rows} == {"0.5", "1.0"}
    agree = total = 0.0
    for row in rows:
        features: dict[str, float | None] = {name: float(row[name]) for name in FEATURES}
        features.update(ndvi_mean=None, area_m2=float(row["area_m2"]))
        area = float(row["area_m2"])
        total += area
        agree += area * (classify(features, rules)[0] == row["expected_code"])
    rate = agree / total
    assert rate >= 0.99, f"Accord surfacique {rate:.4f} < 0,99 sur le calage. {REGENERATE}"
