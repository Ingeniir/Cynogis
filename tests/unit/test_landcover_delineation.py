"""Configuration, étapes de job et annulations de la délimitation OBIA (sans QGIS)."""
from pathlib import Path

import pytest

from cynogis.core.jobs import (
    LANDCOVER_STEPS,
    DelineateLandcover,
    ExtractLandcoverFeatures,
)
from cynogis.core.landcover import DelineationConfig
from cynogis.core.landcover_execution import (
    LANDCOVER_CANCELLED,
    LandcoverCancelledError,
    LandcoverControl,
)

ABS = Path(__file__).resolve().parent


@pytest.mark.parametrize("kwargs", [
    {"color_distance_max": -1}, {"color_distance_max": 443}, {"color_distance_max": True},
    {"min_mapping_area_m2": -0.1}, {"min_mapping_area_m2": float("nan")},
])
def test_config_refusee(kwargs):
    with pytest.raises(ValueError):
        DelineationConfig(**kwargs)


def test_config_bornes_acceptees():
    assert DelineationConfig(0, 0).to_dict() == {"color_distance_max": 0,
                                                 "min_mapping_area_m2": 0}
    DelineationConfig(442, 1e6)


def test_etapes_chemins_absolus():
    with pytest.raises(ValueError, match="absolu"):
        ExtractLandcoverFeatures(Path("relatif"), ABS, ABS)
    with pytest.raises(ValueError, match="DelineationConfig"):
        DelineateLandcover(ABS, ABS, ABS, ABS, config={"color_distance_max": 1})
    step = DelineateLandcover(ABS, ABS, ABS, ABS, DelineationConfig())
    assert isinstance(step, LANDCOVER_STEPS)
    assert isinstance(ExtractLandcoverFeatures(ABS, ABS, ABS), LANDCOVER_STEPS)


@pytest.mark.parametrize(("control", "error"), [
    (LandcoverControl, LandcoverCancelledError),
    (LandcoverControl, LandcoverCancelledError),
])
def test_annulation_specifique(control, error):
    received = []
    with pytest.raises(error):
        control(on_progress=received.append, is_cancelled=lambda: bool(received)).checkpoint(5)
    assert received == [5.0]
    assert error in LANDCOVER_CANCELLED


def test_unit_ndvi_means():
    np = pytest.importorskip("numpy")
    from cynogis.landcover_processing.delineate import unit_ndvi_means

    regions = np.array([[1, 1, 2], [0, 2, 3]], dtype=np.uint32)
    red = np.array([[10, 30, 0], [99, 50, 0]], dtype=np.uint8)
    nir = np.array([[30, 10, 0], [99, 150, 0]], dtype=np.uint8)
    means, undefined = unit_ndvi_means(red, nir, regions, 3)

    # Unité 1 : (0.5 + -0.5) / 2 ; unité 2 : pixel (0, 2) indéfini, reste 0.5 ;
    # unité 3 : seul pixel indéfini ; pixel hors analyse (99, 99) ignoré.
    assert means == [0.0, 0.5, None]
    assert undefined == 2
    # uint8 : pas de débordement sur nir + red > 255.
    big, _ = unit_ndvi_means(np.full((1, 1), 200, np.uint8), np.full((1, 1), 250, np.uint8),
                             np.ones((1, 1), np.uint32), 1)
    assert big == [pytest.approx(50 / 450)]


def test_doctests_des_caracteristiques_d_objets():
    """Les exemples de la docstring de object_features.py sont exécutés et justes."""
    pytest.importorskip("numpy")
    import doctest

    from cynogis.landcover_processing import object_features

    result = doctest.testmod(object_features)
    assert result.attempted > 0 and result.failed == 0, result
