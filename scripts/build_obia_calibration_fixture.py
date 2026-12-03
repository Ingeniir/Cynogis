"""Construit tests/unit/fixtures/obia_calibration_saint_pierre.csv (non-régression OBIA).

Usage (venv du projet, sans QGIS) :
    .venv/Scripts/python scripts/build_obia_calibration_fixture.py FEATURES_DIR [...]

FEATURES_DIR : dossiers features_* de la zone de calage (Saint-Pierre, 64 ha à 1 m et
extrait à 0,5 m). Les objets sont fusionnés comme à la délimitation, avec les
paramètres du domaine de validité des règles livrées. Les caractéristiques par unité
(texture intra-objet) et la classe donnée par les règles livrées sont écrites, sans
coordonnée ni géométrie. À relancer après toute modification de config/obia_rules.json
dont l'effet est voulu.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "plugin"))

from cynogis.core.landcover_classify import (  # noqa: E402
    DEFAULT_RULES_FILE,
    classify,
    load_rules,
    unit_features,
)
from cynogis.landcover_processing.merge import merge_segments  # noqa: E402

FIXTURE = ROOT / "tests" / "unit" / "fixtures" / "obia_calibration_saint_pierre.csv"
COLUMNS = ("pixel_size_m", "area_m2", "brightness", "exg", "blue_ratio", "saturation",
           "texture", "expected_code")


def rules_sha256() -> str:
    """Empreinte des règles livrées, fins de ligne normalisées (core.autocrlf)."""
    return hashlib.sha256(DEFAULT_RULES_FILE.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def unit_rows(features_dir: Path, rules) -> list[dict]:
    """Unités d'un dossier features_* : caractéristiques et classe des règles livrées."""
    manifest = json.loads((features_dir / "features.json").read_text(encoding="utf-8"))
    pixel = float(manifest["pixel_size_m"])
    objects = np.load(features_dir / "objects.npy", allow_pickle=False)
    edges = np.load(features_dir / "edges.npy", allow_pickle=False)
    color, area = (rules.validity.ranges[name][0]
                   for name in ("color_distance_max", "min_mapping_area_m2"))
    merged = merge_segments(objects, edges, pixel_area_m2=pixel * pixel,
                            color_distance_max=color, min_mapping_area_m2=area)
    _, index = np.unique(np.asarray(merged.roots), return_inverse=True)
    unit = index.reshape(-1)
    count = int(unit.max()) + 1
    weights = objects["pixel_count"].astype("f8")
    pixels = np.bincount(unit, weights=weights, minlength=count)
    means = np.stack([np.bincount(unit, weights=objects["rgb_mean"][:, c] * weights,
                                  minlength=count) / pixels for c in range(3)], axis=1)
    # Texture intra-objet, comme delineate.py : Var = somme n_i s_i² / N par bande.
    stds = np.sqrt(np.stack([np.bincount(unit, weights=objects["rgb_std"][:, c] ** 2 * weights,
                                         minlength=count) for c in range(3)], axis=1)
                   / pixels[:, None])
    rows = []
    for i in range(count):
        values = unit_features(means[i], stds[i], None, float(pixels[i] * pixel * pixel))
        rows.append({"pixel_size_m": pixel, "area_m2": values["area_m2"],
                     **{name: round(values[name], 6) for name in COLUMNS[2:7]},
                     "expected_code": classify(values, rules)[0]})
    return rows


def main(directories: list[str]) -> None:
    if not directories:
        raise SystemExit(__doc__)
    rules = load_rules()
    rows = [row for name in directories for row in unit_rows(Path(name), rules)]
    FIXTURE.parent.mkdir(parents=True, exist_ok=True)
    with FIXTURE.open("w", encoding="utf-8", newline="") as stream:
        stream.write(
            "# Non-régression des règles OBIA sur le jeu de calage de Saint-Pierre "
            "(La Réunion, EPSG:2975, ortho RGB).\n"
            "# expected_code = classe donnée par les règles livrées à la génération, PAS une "
            "étiquette experte indépendante : ce test détecte un changement, il ne valide rien.\n"
            "# Caractéristiques d'unité et surfaces planes seulement ; aucune coordonnée.\n"
            f"# rules_version: {rules.version}\n"
            f"# rules_sha256: {rules_sha256()}\n"
            "# Régénérer : .venv/Scripts/python scripts/build_obia_calibration_fixture.py "
            "<dossiers features_* du calage>\n")
        writer = csv.DictWriter(stream, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} unités écrites dans {FIXTURE}")


if __name__ == "__main__":
    main(sys.argv[1:])
