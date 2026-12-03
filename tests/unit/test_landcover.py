import json
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from cynogis.core.landcover import (
    LandcoverConfig,
    PreparationConfig,
    aoi_window,
    resolve_output_parent,
    validate_nir_band,
    validate_rgb_bands,
)

GRID = (341000.0, 0.5, 0.0, 7642400.0, 0.0, -0.5)


def test_validate_nir_band():
    assert validate_nir_band(None, (1, 2, 3), 3) is None
    assert validate_nir_band(4, (1, 2, 3), 4) == 4


@pytest.mark.parametrize(("nir", "message"), [
    (5, "entre 1 et 4"), (0, "entre 1 et 4"), (2, "distinct"),
    (True, "entier"), (4.0, "entier"), ("4", "entier"),
])
def test_validate_nir_band_rejects(nir, message):
    with pytest.raises(ValueError, match=message):
        validate_nir_band(nir, (1, 2, 3), 4)


@pytest.mark.parametrize(("envelope", "expected"), [
    ((341000, 341002, 7642398, 7642400), (0, 0, 4, 4)),        # aligné sur la grille
    ((341001.2, 341001.8, 7642398.1, 7642399.4), (2, 1, 2, 3)),  # arrondi vers l'extérieur
    ((340990, 341010, 7642390, 7642410), (0, 0, 10, 10)),      # borné au raster
    ((341004, 341010, 7642395, 7642396), (8, 8, 2, 2)),        # déborde en bas à droite
])
def test_aoi_window(envelope, expected):
    assert aoi_window(envelope, GRID, 10, 10) == expected


@pytest.mark.parametrize("envelope", [
    (341010, 341020, 7642398, 7642400),   # à droite du raster
    (340990, 341000, 7642398, 7642400),   # bord commun seulement
])
def test_aoi_window_outside_raster(envelope):
    with pytest.raises(ValueError, match="ne recouvre pas"):
        aoi_window(envelope, GRID, 10, 10)


def test_default_config():
    config = LandcoverConfig()

    assert config.working_resolution_m == 0.5
    assert config.segment_min_area_m2 == 5.0
    assert config.min_mapping_area_m2 == 150.0
    assert config.simplification_m == 0.75
    assert config.preserve_linear_features is True


@pytest.mark.parametrize(
    "field",
    [
        "working_resolution_m",
        "segment_min_area_m2",
        "min_mapping_area_m2",
    ],
)
@pytest.mark.parametrize(
    "value",
    [0, -1, float("nan"), float("inf"), float("-inf"), True, "1", None],
)
def test_positive_parameters_reject_invalid_values(field, value):
    with pytest.raises(ValueError, match=field):
        LandcoverConfig(**{field: value})


@pytest.mark.parametrize(
    "value",
    [-1, float("nan"), float("inf"), float("-inf"), True, "1", None],
)
def test_simplification_rejects_invalid_values(value):
    with pytest.raises(ValueError, match="simplification_m"):
        LandcoverConfig(simplification_m=value)


def test_zero_simplification_is_allowed():
    config = LandcoverConfig(simplification_m=0)

    assert config.simplification_m == 0


@pytest.mark.parametrize("value", [0, 1, "true", None])
def test_linear_protection_requires_boolean(value):
    with pytest.raises(ValueError, match="preserve_linear_features"):
        LandcoverConfig(preserve_linear_features=value)


def test_linear_protection_can_be_disabled():
    config = LandcoverConfig(preserve_linear_features=False)

    assert config.preserve_linear_features is False


def test_segments_cannot_be_coarser_than_mapping_units():
    with pytest.raises(ValueError, match="segment_min_area_m2"):
        LandcoverConfig(
            segment_min_area_m2=200,
            min_mapping_area_m2=100,
        )


def test_equal_area_thresholds_are_allowed():
    config = LandcoverConfig(
        segment_min_area_m2=100,
        min_mapping_area_m2=100,
    )

    assert config.segment_min_area_m2 == config.min_mapping_area_m2


def test_config_is_immutable():
    config = LandcoverConfig()

    with pytest.raises(FrozenInstanceError):
        config.working_resolution_m = 2.0


def test_config_is_json_serializable():
    config = LandcoverConfig()

    payload = json.dumps(config.to_dict(), allow_nan=False)

    assert json.loads(payload) == {
        "working_resolution_m": 0.5,
        "segment_min_area_m2": 5.0,
        "min_mapping_area_m2": 150.0,
        "simplification_m": 0.75,
        "preserve_linear_features": True,
    }


def test_serialized_data_is_independent():
    config = LandcoverConfig()
    data = config.to_dict()

    data["working_resolution_m"] = 20

    assert config.working_resolution_m == 0.5


def test_extremely_large_number_is_rejected():
    with pytest.raises(ValueError, match="working_resolution_m"):
        LandcoverConfig(working_resolution_m=10**1000)

def test_rgb_bands_accepts_three_band_raster():
    assert validate_rgb_bands([1, 2, 3], 3) == (1, 2, 3)

def test_rgb_bands_preserves_explicit_order():
    assert validate_rgb_bands([3, 2, 1], 4) == (3, 2, 1)

@pytest.mark.parametrize(
    "bands",
    [
        [],
        [1, 2],
        [1, 2, 3, 4],
        [1, 1, 2],
        [0, 1, 2],
        [1, 2, 5],
        [True, 2, 3],
        [1.0, 2, 3],
        ["1", 2, 3],
        None,
    ],
)
def test_rgb_bands_rejects_invalid_indices(bands):
    with pytest.raises(ValueError):
        validate_rgb_bands(bands, 4)


@pytest.mark.parametrize("band_count", [0, -1, True, 3.0, None])
def test_rgb_bands_rejects_invalid_band_count(band_count):
    with pytest.raises(ValueError, match="band_count"):
        validate_rgb_bands([1, 2, 3], band_count)

def test_preparation_requires_explicit_policy():
    with pytest.raises(TypeError):
        PreparationConfig()


def test_preparation_default_limit():
    config = PreparationConfig(validity_policy="respect_source_masks")

    assert config.max_pixels == 1_000_000
    assert config.to_dict() == {
        "validity_policy": "respect_source_masks",
        "max_pixels": 1_000_000,
    }


@pytest.mark.parametrize(
    "policy",
    ["ignore_declared_nodata", "explicit_validity_mask", "", None, True],
)
def test_preparation_rejects_unsupported_policy(policy):
    with pytest.raises(ValueError, match="validity_policy"):
        PreparationConfig(validity_policy=policy)


@pytest.mark.parametrize("limit", [0, -1, True, 1.5, "100", None])
def test_preparation_rejects_invalid_limit(limit):
    with pytest.raises(ValueError, match="max_pixels"):
        PreparationConfig(
            validity_policy="respect_source_masks",
            max_pixels=limit,
        )


def test_preparation_is_immutable():
    config = PreparationConfig(validity_policy="respect_source_masks")

    with pytest.raises(FrozenInstanceError):
        config.max_pixels = 10


def test_preparation_json_serialization():
    config = PreparationConfig(validity_policy="respect_source_masks")

    serialized = json.dumps(config.to_dict(), allow_nan=False)

    assert json.loads(serialized) == config.to_dict()


# --- Racine de sortie OBIA imposée (resolve_output_parent) ----------------------------------
def _alias(link, target) -> bool:
    """Lien symbolique, sinon jonction Windows ; False si le système refuse les deux."""
    import os

    try:
        os.symlink(target, link, target_is_directory=True)
        return True
    except (OSError, NotImplementedError):
        pass
    try:
        import _winapi

        _winapi.CreateJunction(str(target), str(link))
        return True
    except (ImportError, OSError):
        return False


@pytest.fixture
def root(tmp_path):
    directory = tmp_path / "projet" / "mcp_outputs" / "obia"
    directory.mkdir(parents=True)
    return directory.resolve()


def test_output_parent_omitted_is_root(root):
    assert resolve_output_parent(None, root) == root


def test_output_parent_inside_root_is_resolved(root):
    inside = root / "lot" / "zone"
    inside.mkdir(parents=True)
    assert resolve_output_parent(str(root), root) == root
    assert resolve_output_parent(str(inside), root) == inside
    # « .. » restant dans la racine : accepté, renvoyé sous forme résolue.
    assert resolve_output_parent(str(inside / ".." / "zone"), root) == inside


@pytest.mark.parametrize("value", ["", "   ", 3, b"bytes", True])
def test_output_parent_blank_or_not_text_is_refused(root, value):
    with pytest.raises(ValueError, match="omis ou être un chemin non vide"):
        resolve_output_parent(value, root)


def test_output_parent_relative_missing_or_file_is_refused(root):
    a_file = root / "fichier.txt"
    a_file.write_text("x", encoding="utf-8")
    with pytest.raises(ValueError, match="absolu"):
        resolve_output_parent("lot", root)
    with pytest.raises(ValueError, match="inaccessible"):
        resolve_output_parent(str(root / "absent"), root)
    with pytest.raises(ValueError, match="dossier existant"):
        resolve_output_parent(str(a_file), root)


def test_output_parent_outside_root_is_refused_without_redirection(root):
    outside = root.parents[2] / "ailleurs"
    outside.mkdir()
    before = sorted(root.iterdir())
    for value in (outside, root.parent, root / ".." / ".." / ".." / "ailleurs"):
        with pytest.raises(ValueError, match="extérieur à la racine"):
            resolve_output_parent(str(value), root)
    # Préfixe textuel commun, mais dossier frère : refusé.
    sibling = root.parent / "obia_bis"
    sibling.mkdir()
    with pytest.raises(ValueError, match="extérieur à la racine"):
        resolve_output_parent(str(sibling), root)
    assert sorted(root.iterdir()) == before          # rien créé dans la racine


def test_output_parent_alias_is_judged_on_resolved_path(root):
    outside = root.parents[2] / "cible_externe"
    outside.mkdir()
    inside = root / "cible_interne"
    inside.mkdir()
    out_link = root / "alias_vers_dehors"            # alias DANS la racine, cible dehors
    in_link = root.parents[2] / "alias_vers_dedans"  # alias DEHORS, cible dans la racine
    if not (_alias(out_link, outside) and _alias(in_link, inside)):
        pytest.skip("ni lien symbolique ni jonction disponibles sur ce système")
    with pytest.raises(ValueError, match="extérieur à la racine"):
        resolve_output_parent(str(out_link), root)
    with pytest.raises(ValueError, match="extérieur à la racine"):
        resolve_output_parent(str(out_link / "."), root)
    assert resolve_output_parent(str(in_link), root) == inside


def test_output_parent_case_variant_on_windows(root):
    import sys

    if sys.platform != "win32":
        pytest.skip("casse significative hors Windows")
    inside = root / "Lot"
    inside.mkdir()
    assert resolve_output_parent(str(inside).upper(), root) == inside


def test_output_root_must_be_absolute():
    with pytest.raises(ValueError, match="absolu"):
        resolve_output_parent(None, Path("relatif"))
