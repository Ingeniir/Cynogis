import subprocess
import sys
from pathlib import Path
from threading import Event

import pytest

from cynogis.core.landcover_execution import (
    LANDCOVER_CANCELLED,
    LandcoverCancelledError,
    LandcoverControl,
    landcover_control,
)


def test_default_control_does_nothing():
    control = LandcoverControl()

    assert control.on_progress is None and control.is_cancelled is None
    control.checkpoint(0)
    control.checkpoint(50)
    control.checkpoint(99)


def test_progress_is_forwarded_as_float():
    received = []
    control = LandcoverControl(on_progress=received.append)

    control.checkpoint(0)
    control.checkpoint(35)
    control.checkpoint(99)

    assert received == [0.0, 35.0, 99.0]
    assert all(type(value) is float for value in received)


def test_cancellation_before_callback():
    received = []
    control = LandcoverControl(on_progress=received.append, is_cancelled=lambda: True)

    with pytest.raises(LandcoverCancelledError):
        control.checkpoint(20)

    assert received == []


def test_cancellation_requested_during_callback():
    cancelled = Event()
    received = []

    def progress(value):
        received.append(value)
        cancelled.set()

    control = LandcoverControl(on_progress=progress, is_cancelled=cancelled.is_set)

    with pytest.raises(LandcoverCancelledError):
        control.checkpoint(20)
    assert received == [20.0]


@pytest.mark.parametrize("label", [
    "Préparation OBIA", "Segmentation OBIA",
    "Extraction des caractéristiques OBIA", "Délimitation OBIA",
])
def test_message_reprend_le_libelle(label):
    with pytest.raises(LandcoverCancelledError, match=f"^{label} annulée.$"):
        LandcoverControl(is_cancelled=lambda: True, label=label).check_cancelled()


def test_callback_failure_is_not_hidden():
    def progress(_value):
        raise RuntimeError("Échec du callback")

    with pytest.raises(RuntimeError, match="Échec du callback") as caught:
        LandcoverControl(on_progress=progress).checkpoint(20)
    assert not isinstance(caught.value, LandcoverCancelledError)


def test_cancellation_check_failure_is_not_hidden():
    def cancelled():
        raise RuntimeError("Contrôle indisponible")

    with pytest.raises(RuntimeError, match="Contrôle indisponible"):
        LandcoverControl(is_cancelled=cancelled).checkpoint(20)


def test_landcover_control_par_defaut_et_refus():
    default = landcover_control(None, "Segmentation OBIA")
    assert default.label == "Segmentation OBIA" and default.is_cancelled is None

    given = LandcoverControl(label="Autre")
    assert landcover_control(given, "Segmentation OBIA") is given

    with pytest.raises(ValueError, match="LandcoverControl"):
        landcover_control(object(), "Segmentation OBIA")


def test_annulation_reconnue_par_les_jobs():
    assert (LandcoverCancelledError,) == LANDCOVER_CANCELLED


def test_import_du_controle_sans_dependances_lourdes():
    script = (
        "import sys; sys.path.insert(0, sys.argv[1]);"
        "from cynogis.core.landcover_execution import LandcoverControl;"
        "print(sorted(m for m in ('qgis', 'osgeo', 'numpy', 'skimage') if m in sys.modules))"
    )
    plugin = Path(__file__).resolve().parents[2] / "plugin"
    # -I : ignore PYTHONHOME/PYTHONPATH éventuellement hérités (stdlib d'un autre Python).
    result = subprocess.run([sys.executable, "-I", "-c", script, str(plugin)],
                            capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "[]"
