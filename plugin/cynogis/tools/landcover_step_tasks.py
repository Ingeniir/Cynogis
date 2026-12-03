"""Étapes OBIA exécutées dans une tâche QGIS : une seule classe pour les quatre étapes.

Règles de terminaison : une seule remise au job, erreur technique prioritaire sur
l'annulation, résultat complet conservé après une annulation tardive.
Moteurs (GDAL, NumPy, scikit-image) importés dans le worker seulement : démarrer le
plugin ne les charge pas.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from qgis.core import QgsTask

from ..core.jobs import (
    DelineateLandcover,
    Done,
    ExtractLandcoverFeatures,
    LandcoverStep,
    PrepareLandcover,
    SegmentLandcover,
)
from ..core.landcover_execution import LandcoverCancelledError, LandcoverControl


def _run_preparation(step: PrepareLandcover, control) -> dict[str, Any]:
    from ..landcover_processing.prepare import prepare_native_inputs

    return prepare_native_inputs(
        raster_path=step.raster_path,
        aoi_wkb=step.aoi_wkb,
        aoi_crs_wkt=step.aoi_crs_wkt,
        rgb_bands=list(step.rgb_bands),
        nir_band=step.nir_band,
        source_label=step.source_label,
        acquisition_date=step.acquisition_date,
        aoi_area_m2=step.aoi_area_m2,
        aoi_area_method=step.aoi_area_method,
        output_parent=step.output_parent,
        config=step.config,
        control=control,
    )


def _run_segmentation(step: SegmentLandcover, control) -> dict[str, Any]:
    from ..landcover_processing.persist import persist_segmentation

    return persist_segmentation(
        preparation_directory=step.preparation_directory,
        output_parent=step.output_parent,
        config=step.config,
        control=control,
    )


def _run_features(step: ExtractLandcoverFeatures, control) -> dict[str, Any]:
    from ..landcover_processing.persist_features import persist_object_features

    return persist_object_features(
        preparation_directory=step.preparation_directory,
        segmentation_directory=step.segmentation_directory,
        output_parent=step.output_parent,
        control=control,
    )


def _run_delineation(step: DelineateLandcover, control) -> dict[str, Any]:
    from ..landcover_processing.delineate import persist_delineation

    return persist_delineation(
        preparation_directory=step.preparation_directory,
        segmentation_directory=step.segmentation_directory,
        features_directory=step.features_directory,
        output_parent=step.output_parent,
        config=step.config,
        control=control,
        rules_path=step.rules_path,
    )


# Type d'étape → exécution du moteur.
_KINDS: dict[type, Callable[[Any, LandcoverControl], dict[str, Any]]] = {
    PrepareLandcover: _run_preparation,
    SegmentLandcover: _run_segmentation,
    ExtractLandcoverFeatures: _run_features,
    DelineateLandcover: _run_delineation,
}


class LandcoverStepTask(QgsTask):
    """Exécute l'étape hors du thread principal et rappelle le job une seule fois."""

    def __init__(
        self,
        step: LandcoverStep,
        done: Done,
        forget: Callable[[Any], None],
    ) -> None:
        run = _KINDS.get(type(step))
        if run is None:
            raise TypeError(f"Étape OBIA non prise en charge : {type(step).__name__}.")
        super().__init__(f"Cynogis : {step.label}", QgsTask.Flag.CanCancel)
        self.step = step
        self.done = done
        self.forget = forget
        self._run = run
        self.result: dict[str, Any] | None = None
        self.error: Exception | None = None
        self._delivered = False

    def run(self) -> bool:
        try:
            control = LandcoverControl(on_progress=self.setProgress,
                                       is_cancelled=self.isCanceled, label=self.step.label)
            control.check_cancelled()
            self.result = self._run(self.step, control)
        except Exception as error:
            self.error = error
            return False
        return True

    def finished(self, success: bool) -> None:
        if self._delivered:
            return
        self._delivered = True

        try:
            self.forget(self)
        except Exception as cleanup_error:
            # Retrait du suivi ou libération du verrou OBIA impossible.
            original = self.error
            message = (
                f"Finalisation impossible ({self.step.label}) : "
                f"{type(cleanup_error).__name__}: {cleanup_error}"
            )
            if original is not None:
                message += (
                    f" ; erreur initiale du calcul : {type(original).__name__}: {original}"
                )
            combined = RuntimeError(message)
            combined.__cause__ = original if original is not None else cleanup_error
            self.error = combined

        if self.error is not None:
            self.done(None, self.error)
        elif self.isCanceled():
            # Tâche annulée avant run(), ou juste après un résultat complet : celui-ci
            # est conservé (annulation tardive).
            self.done(self.result,
                      LandcoverCancelledError(f"{self.step.label} annulée depuis QGIS."))
        elif not success or self.result is None:
            self.done(None, RuntimeError(
                f"{self.step.label} : tâche terminée sans résultat ni erreur explicite."))
        else:
            self.done(self.result, None)
