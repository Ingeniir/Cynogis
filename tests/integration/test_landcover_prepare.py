import json
from pathlib import Path
from threading import Event

import pytest

from cynogis.core.landcover import PreparationConfig
from cynogis.core.landcover_execution import (
    LandcoverCancelledError,
    LandcoverControl,
)

np = pytest.importorskip("numpy")
gdal = pytest.importorskip("osgeo.gdal")
ogr = pytest.importorskip("osgeo.ogr")
osr = pytest.importorskip("osgeo.osr")

from cynogis.landcover_processing import prepare as preparation  # noqa: E402

GRID = (341000.0, 0.5, 0.0, 7642400.0, 0.0, -0.5)


def _crs(epsg=2975):
    reference = osr.SpatialReference()
    assert reference.ImportFromEPSG(epsg) == 0
    return reference.ExportToWkt()


def _rectangle(xmin, ymin, xmax, ymax):
    return (
        f"POLYGON (({xmin} {ymin}, {xmax} {ymin}, "
        f"{xmax} {ymax}, {xmin} {ymax}, {xmin} {ymin}))"
    )


def _wkb(wkt):
    geometry = ogr.CreateGeometryFromWkt(wkt)
    assert geometry is not None
    return bytes(geometry.ExportToWkb())


@pytest.fixture
def sample(tmp_path):
    source = tmp_path / "source.tif"
    output = tmp_path / "outputs"
    output.mkdir()

    values = np.empty((3, 4, 4), dtype=np.uint8)
    values[0].fill(10)
    values[1].fill(20)
    values[2].fill(30)

    values[0, 0, 0] = 255
    values[:, 1, 1] = 255
    values[2, 2, 2] = 0

    dataset = gdal.GetDriverByName("GTiff").Create(
        str(source), 4, 4, 3, gdal.GDT_Byte
    )
    assert dataset is not None
    try:
        dataset.SetGeoTransform(GRID)
        dataset.SetProjection(_crs())
        for index in range(3):
            band = dataset.GetRasterBand(index + 1)
            band.WriteArray(values[index])
            band.SetNoDataValue(255)
    finally:
        dataset.Close()

    full_aoi = _wkb(_rectangle(341000, 7642398, 341002, 7642400))

    return {
        "source": source,
        "output": output,
        "values": values,
        "wkb": full_aoi,
    }


def _run(sample, **overrides):
    arguments = {
        "raster_path": sample["source"],
        "aoi_wkb": sample["wkb"],
        "aoi_crs_wkt": _crs(),
        "rgb_bands": [1, 2, 3],
        "output_parent": sample["output"],
        "config": PreparationConfig(validity_policy="respect_source_masks"),
    }
    arguments.update(overrides)
    return preparation.prepare_native_inputs(**arguments)


def _read(path):
    dataset = gdal.OpenEx(str(path), gdal.OF_RASTER | gdal.OF_READONLY)
    assert dataset is not None
    try:
        return dataset.ReadAsArray()
    finally:
        dataset.Close()


def test_preparation_preserves_pixels_and_masks(sample):
    original = sample["source"].read_bytes()

    report = _run(sample)
    run = Path(report["output_directory"])

    assert sample["source"].read_bytes() == original
    np.testing.assert_array_equal(
        _read(run / "image_rgb.tif"), sample["values"]
    )

    expected_validity = np.all(sample["values"] != 255, axis=0)
    np.testing.assert_array_equal(
        _read(run / "validity_mask.tif"), expected_validity.astype(np.uint8)
    )
    np.testing.assert_array_equal(
        _read(run / "analysis_mask.tif"), expected_validity.astype(np.uint8)
    )

    assert report["counts"] == {
        "total_pixels": 16,
        "aoi_pixels": 16,
        "valid_pixels_whole_raster": 14,
        "invalid_pixels_whole_raster": 2,
        "analysis_pixels": 14,
        "invalid_pixels_inside_aoi": 2,
        "valid_pixels_outside_aoi": 0,
    }

    saved = json.loads((run / "preparation.json").read_text(encoding="utf-8"))
    assert saved == report
    assert sorted(report["files"]) == sorted(
        str(path.relative_to(run))
        for path in run.rglob("*")
        if path.is_file()
    )


def test_reordered_bands(sample):
    report = _run(sample, rgb_bands=[3, 2, 1])
    run = Path(report["output_directory"])

    np.testing.assert_array_equal(
        _read(run / "image_rgb.tif"), sample["values"][[2, 1, 0]]
    )


def test_output_metadata(sample):
    report = _run(sample)
    run = Path(report["output_directory"])

    for name in (
        "image_rgb.tif",
        "aoi_mask.tif",
        "validity_mask.tif",
        "analysis_mask.tif",
    ):
        dataset = gdal.Open(str(run / name))
        assert dataset is not None
        try:
            assert tuple(dataset.GetGeoTransform()) == GRID
            for index in range(1, dataset.RasterCount + 1):
                band = dataset.GetRasterBand(index)
                assert band.GetNoDataValue() is None

                if name == "image_rgb.tif":
                    assert band.GetMaskFlags() & gdal.GMF_PER_DATASET
                    np.testing.assert_array_equal(
                        band.GetMaskBand().ReadAsArray() != 0,
                        np.all(sample["values"] != 255, axis=0),
                    )
                else:
                    assert set(np.unique(band.ReadAsArray())) <= {0, 1}
                    assert np.all(band.GetMaskBand().ReadAsArray() != 0)
        finally:
            dataset.Close()


def test_polygon_hole(sample):
    aoi = _wkb(
        "POLYGON ("
        "(341000 7642398, 341002 7642398, 341002 7642400, "
        "341000 7642400, 341000 7642398),"
        "(341000.5 7642398.5, 341000.5 7642399.5, "
        "341001.5 7642399.5, 341001.5 7642398.5, 341000.5 7642398.5)"
        ")"
    )
    report = _run(sample, aoi_wkb=aoi)

    assert report["counts"]["aoi_pixels"] == 12
    assert report["counts"]["invalid_pixels_inside_aoi"] == 1


def test_multipolygon(sample):
    geometry = ogr.Geometry(ogr.wkbMultiPolygon)
    for bounds in (
        (341001.5, 7642399.5, 341002, 7642400),
        (341000, 7642398, 341000.5, 7642398.5),
    ):
        polygon = ogr.CreateGeometryFromWkt(_rectangle(*bounds))
        assert geometry.AddGeometry(polygon) == 0

    report = _run(sample, aoi_wkb=bytes(geometry.ExportToWkb()))

    assert report["counts"]["aoi_pixels"] == 2
    assert report["counts"]["analysis_pixels"] == 2


@pytest.mark.parametrize(
    ("bounds", "message"),
    [
        ((342000, 7642398, 342002, 7642400), "ne recouvre pas"),
        ((341000, 7642399.5, 341000.5, 7642400), "aucun pixel analysable"),
    ],
)
def test_empty_analysis_is_rejected(sample, bounds, message):
    with pytest.raises(ValueError, match=message):
        _run(sample, aoi_wkb=_wkb(_rectangle(*bounds)))

    assert list(sample["output"].iterdir()) == []


def test_different_crs_is_rejected(sample):
    with pytest.raises(ValueError, match="même SCR"):
        _run(sample, aoi_crs_wkt=_crs(4326))


def test_pixel_limit_is_enforced(sample):
    config = PreparationConfig(
        validity_policy="respect_source_masks", max_pixels=15
    )
    with pytest.raises(ValueError, match="max_pixels"):
        _run(sample, config=config)


def test_four_band_orthophoto_uses_declared_rgb_bands(tmp_path):
    # Orthophoto RGB + PIR : la bande 4 est ignorée, l'ordre RGB est respecté.
    source = tmp_path / "rgbi.tif"
    output = tmp_path / "outputs"
    output.mkdir()
    values = np.stack([np.full((4, 4), v, np.uint8) for v in (10, 20, 30, 200)])
    dataset = gdal.GetDriverByName("GTiff").Create(str(source), 4, 4, 4, gdal.GDT_Byte)
    try:
        dataset.SetGeoTransform(GRID)
        dataset.SetProjection(_crs())
        for index in range(4):
            dataset.GetRasterBand(index + 1).WriteArray(values[index])
    finally:
        dataset.Close()

    report = _run(
        {"source": source, "output": output,
         "wkb": _wkb(_rectangle(341000, 7642398, 341002, 7642400))},
        rgb_bands=[3, 2, 1],
    )

    image = _read(Path(report["output_directory"]) / "image_rgb.tif")
    np.testing.assert_array_equal(image, values[[2, 1, 0]])
    assert [b["band"] for b in report["source"]["bands"]] == [3, 2, 1]


def _rgbi(tmp_path):
    """Orthophoto RGB + PIR 4x4 ; pixel (0, 3) NoData sur la bande PIR seule."""
    source = tmp_path / "rgbi.tif"
    output = tmp_path / "outputs"
    output.mkdir()
    values = np.stack([np.full((4, 4), v, np.uint8) for v in (10, 20, 30, 200)])
    values[3, 0, 3] = 0
    dataset = gdal.GetDriverByName("GTiff").Create(str(source), 4, 4, 4, gdal.GDT_Byte)
    try:
        dataset.SetGeoTransform(GRID)
        dataset.SetProjection(_crs())
        for index in range(4):
            dataset.GetRasterBand(index + 1).WriteArray(values[index])
        dataset.GetRasterBand(4).SetNoDataValue(0)
    finally:
        dataset.Close()
    sample = {"source": source, "output": output,
              "wkb": _wkb(_rectangle(341000, 7642398, 341002, 7642400))}
    return sample, values


def test_nir_band_is_exported_with_common_validity(tmp_path):
    sample, values = _rgbi(tmp_path)
    report = _run(sample, nir_band=4)
    run = Path(report["output_directory"])

    assert "image_nir.tif" in report["files"]
    assert report["source"]["nir_band"] == 4
    np.testing.assert_array_equal(_read(run / "image_nir.tif"), values[3])
    np.testing.assert_array_equal(_read(run / "image_rgb.tif"), values[:3])

    expected = np.ones((4, 4), dtype=bool)
    expected[0, 3] = False                    # NoData PIR : exclu partout
    np.testing.assert_array_equal(_read(run / "validity_mask.tif"), expected)
    dataset = gdal.Open(str(run / "image_nir.tif"))
    try:
        band = dataset.GetRasterBand(1)
        assert band.GetNoDataValue() is None
        assert band.GetMaskFlags() & gdal.GMF_PER_DATASET
        np.testing.assert_array_equal(band.GetMaskBand().ReadAsArray() != 0, expected)
    finally:
        dataset.Close()
    assert report["counts"]["analysis_pixels"] == 15


def test_without_nir_band_no_nir_output(tmp_path):
    sample, _ = _rgbi(tmp_path)
    report = _run(sample)
    assert "image_nir.tif" not in report["files"]
    assert report["counts"]["analysis_pixels"] == 16    # masque PIR ignoré


def test_nir_band_among_rgb_is_rejected(tmp_path):
    sample, _ = _rgbi(tmp_path)
    with pytest.raises(ValueError, match="distinct"):
        _run(sample, nir_band=3)
    assert list(sample["output"].iterdir()) == []


def test_working_resolution_block_mean(sample):
    # 4x4 à 0,5 m → 2x2 à 1 m. NoData 255 : (0,0) bande 1 ; (1,1) toutes bandes.
    config = PreparationConfig(validity_policy="respect_source_masks",
                               working_resolution_m=1.0)
    report = _run(sample, config=config)
    run = Path(report["output_directory"])

    assert report["grid"]["width"] == report["grid"]["height"] == 2
    assert report["grid"]["geotransform"] == [341000.0, 1.0, 0.0, 7642400.0, 0.0, -1.0]
    assert report["source_window"]["resampling_factor"] == 2
    assert report["configuration"]["working_resolution_m"] == 1.0
    image = _read(run / "image_rgb.tif")
    # Bloc haut-gauche : pixels (0,0) et (1,1) invalides, 2 valides sur 4 → valide ;
    # moyenne des seuls valides : bandes 10/20/30 constantes.
    np.testing.assert_array_equal(image[:, 0, 0], [10, 20, 30])
    # Bloc bas-droite : bande 3 vaut 0 en (2,2) → moyenne (0+30+30+30)/4 = 22,5 → 22.
    np.testing.assert_array_equal(image[:, 1, 1], [10, 20, 22])
    np.testing.assert_array_equal(_read(run / "validity_mask.tif"), np.ones((2, 2)))
    assert report["counts"]["total_pixels"] == 4


def test_working_resolution_not_multiple_is_rejected(sample):
    config = PreparationConfig(validity_policy="respect_source_masks",
                               working_resolution_m=0.7)
    with pytest.raises(ValueError, match="multiple entier"):
        _run(sample, config=config)
    assert list(sample["output"].iterdir()) == []


def test_working_resolution_limit_and_partial_block(sample):
    # Facteur 3 sur 4x4 : blocs [0,3) et [3,6) ; le second déborde (1 colonne native).
    config = PreparationConfig(validity_policy="respect_source_masks",
                               working_resolution_m=1.5, max_pixels=4)
    report = _run(sample, config=config)
    assert (report["grid"]["width"], report["grid"]["height"]) == (2, 2)
    validity = _read(Path(report["output_directory"]) / "validity_mask.tif")
    # Blocs de bord : 3 ou 1 pixels natifs réels sur 9 → moins de 50 % → invalides.
    assert validity.tolist() == [[1, 0], [0, 0]]
    too_small = PreparationConfig(validity_policy="respect_source_masks",
                                  working_resolution_m=1.5, max_pixels=3)
    with pytest.raises(ValueError, match="max_pixels"):
        _run(sample, config=too_small)


def test_two_band_raster_is_rejected(tmp_path):
    source = tmp_path / "two.tif"
    output = tmp_path / "outputs"
    output.mkdir()
    dataset = gdal.GetDriverByName("GTiff").Create(str(source), 4, 4, 2, gdal.GDT_Byte)
    try:
        dataset.SetGeoTransform(GRID)
        dataset.SetProjection(_crs())
    finally:
        dataset.Close()
    with pytest.raises(ValueError, match="au moins trois bandes"):
        _run({"source": source, "output": output,
              "wkb": _wkb(_rectangle(341000, 7642398, 341002, 7642400))})


def test_only_aoi_window_is_read_and_limited(sample):
    # Raster 4x4 (16 px) au-delà de max_pixels=4 ; le périmètre ne couvre que
    # les pixels (lignes 2-3, colonnes 1-2) : seule cette fenêtre est lue.
    config = PreparationConfig(validity_policy="respect_source_masks", max_pixels=4)
    report = _run(
        sample,
        config=config,
        aoi_wkb=_wkb(_rectangle(341000.5, 7642398, 341001.5, 7642399)),
    )
    run = Path(report["output_directory"])

    assert report["source_window"] == {
        "xoff": 1, "yoff": 2, "width": 2, "height": 2,
        "source_width": 4, "source_height": 4,
        "resampling_factor": 1, "resampling": None,
    }
    assert report["grid"]["geotransform"] == [341000.5, 0.5, 0.0, 7642399.0, 0.0, -0.5]
    np.testing.assert_array_equal(
        _read(run / "image_rgb.tif"), sample["values"][:, 2:4, 1:3]
    )
    # Pixel (2, 2) : bleu = 0, valide ; aucune valeur 255 dans la fenêtre.
    assert report["counts"]["total_pixels"] == 4
    assert report["counts"]["analysis_pixels"] == 4


def test_rotated_grid_is_rejected(sample):
    dataset = gdal.Open(str(sample["source"]), gdal.GA_Update)
    assert dataset is not None
    try:
        rotated = list(GRID)
        rotated[2] = 0.1
        dataset.SetGeoTransform(rotated)
    finally:
        dataset.Close()

    with pytest.raises(ValueError, match="sans rotation"):
        _run(sample)


def test_successive_runs_do_not_overwrite(sample):
    first = _run(sample)
    second = _run(sample)

    assert first["output_directory"] != second["output_directory"]
    assert Path(first["output_directory"], "preparation.json").is_file()
    assert Path(second["output_directory"], "preparation.json").is_file()


def test_failed_write_cleans_only_its_directory(sample, monkeypatch):
    sentinel = sample["output"] / "keep.txt"
    sentinel.write_text("conserver", encoding="utf-8")

    original_writer = preparation._write_raster

    def failing_writer(path, values, grid, *, validity=None):
        original_writer(path, values, grid, validity=validity)
        raise OSError("Échec simulé après écriture")

    monkeypatch.setattr(preparation, "_write_raster", failing_writer)

    with pytest.raises(OSError, match="Échec simulé"):
        _run(sample)

    assert sentinel.read_text(encoding="utf-8") == "conserver"
    assert list(sample["output"].iterdir()) == [sentinel]

def test_preparation_reports_progress(sample):
    received = []

    report = _run(
        sample,
        control=LandcoverControl(on_progress=received.append),
    )

    assert received == [
        0.0,
        20.0,
        30.0,
        35.0,
        40.0,
        50.0,
        60.0,
        70.0,
        80.0,
        84.0,
        88.0,
        92.0,
        97.0,
        99.0,
    ]
    assert report["status"] == "complete"

    manifest = Path(report["output_directory"]) / "preparation.json"
    assert manifest.is_file()


@pytest.mark.parametrize(
    "cancel_at",
    [0, 20, 30, 35, 40, 50, 60, 70, 80, 84, 88, 92, 97, 99],
)
def test_cancellation_cleans_own_outputs(sample, cancel_at):
    cancelled = Event()
    received = []

    sentinel = sample["output"] / "keep.txt"
    sentinel.write_text("conserver", encoding="utf-8")
    original_source = sample["source"].read_bytes()

    def progress(value):
        received.append(value)
        if value >= cancel_at:
            cancelled.set()

    control = LandcoverControl(
        on_progress=progress,
        is_cancelled=cancelled.is_set,
    )

    with pytest.raises(LandcoverCancelledError):
        _run(sample, control=control)

    assert received[-1] == float(cancel_at)
    assert sample["source"].read_bytes() == original_source
    assert sentinel.read_text(encoding="utf-8") == "conserver"
    assert list(sample["output"].iterdir()) == [sentinel]


def test_progress_error_also_cleans_outputs(sample):
    sentinel = sample["output"] / "keep.txt"
    sentinel.write_text("conserver", encoding="utf-8")

    def progress(value):
        # Le premier raster a déjà été écrit et fermé.
        if value == 50:
            raise RuntimeError("Notification impossible")

    with pytest.raises(RuntimeError, match="Notification impossible"):
        _run(
            sample,
            control=LandcoverControl(on_progress=progress),
        )

    assert sentinel.read_text(encoding="utf-8") == "conserver"
    assert list(sample["output"].iterdir()) == [sentinel]


def test_already_cancelled_preparation_creates_no_output(sample):
    cancelled = Event()
    cancelled.set()

    with pytest.raises(LandcoverCancelledError):
        _run(
            sample,
            control=LandcoverControl(
                is_cancelled=cancelled.is_set,
            ),
        )

    assert list(sample["output"].iterdir()) == []


def test_cleanup_failure_after_cancellation_is_reported(sample, monkeypatch):
    cancelled = Event()
    original_source = sample["source"].read_bytes()

    sentinel = sample["output"] / "keep.txt"
    sentinel.write_text("conserver", encoding="utf-8")

    # Conserver la fonction réelle pour nettoyer les fichiers du test.
    real_rmtree = preparation.shutil.rmtree

    def progress(value):
        # Le premier raster a déjà été écrit et fermé.
        if value == 50:
            cancelled.set()

    def failing_cleanup(_path):
        raise PermissionError("Suppression bloquée pour le test")

    control = LandcoverControl(
        on_progress=progress,
        is_cancelled=cancelled.is_set,
    )

    try:
        with monkeypatch.context() as patch:
            patch.setattr(preparation.shutil, "rmtree", failing_cleanup)

            with pytest.raises(
                RuntimeError,
                match="nettoyage incomplet",
            ) as caught:
                _run(sample, control=control)

        assert isinstance(
            caught.value.__cause__,
            LandcoverCancelledError,
        )

        residual_directories = [
            path
            for path in sample["output"].iterdir()
            if path.is_dir()
        ]

        assert len(residual_directories) == 1
        residual = residual_directories[0]

        assert residual.name.startswith("obia_")
        assert str(residual) in str(caught.value)
        assert not (residual / "preparation.json").exists()

        assert sentinel.read_text(encoding="utf-8") == "conserver"
        assert sample["source"].read_bytes() == original_source

    finally:
        # Nettoyage réel après la simulation d'échec.
        for path in sample["output"].iterdir():
            if path.is_dir() and path.name.startswith("obia_"):
                real_rmtree(path)


class _DuckControl:
    """Imite l'interface sans être un LandcoverControl : refusé avant toute lecture."""

    def __init__(self, received, cancelled):
        self.received, self.cancelled = received, cancelled

    def checkpoint(self, value):
        self.received.append(value)

    def check_cancelled(self):
        if self.cancelled:
            raise LandcoverCancelledError("ne doit pas être levée")


@pytest.mark.parametrize("already_cancelled", [False, True])
def test_control_of_another_type_is_refused_before_reading(
    sample, monkeypatch, already_cancelled
):
    received = []
    original_source = sample["source"].read_bytes()

    def forbidden_read(*args, **kwargs):
        raise AssertionError("aucune lecture attendue")

    monkeypatch.setattr(preparation, "_read_source", forbidden_read)

    with pytest.raises(ValueError, match="LandcoverControl") as caught:
        _run(sample, control=_DuckControl(received, already_cancelled))

    # Refus de type, jamais converti en annulation.
    assert not isinstance(caught.value, LandcoverCancelledError)
    assert received == []
    assert list(sample["output"].iterdir()) == []
    assert sample["source"].read_bytes() == original_source
