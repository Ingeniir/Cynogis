"""Contrôle coopératif de l'exécution des traitements OBIA.

Une seule classe pour toutes les étapes (préparation, segmentation, caractéristiques,
délimitation) : seul le libellé du message d'annulation change.

Les callbacks sont exécutés dans le thread qui effectue le traitement.
Ils ne doivent pas manipuler directement l'interface graphique.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


class LandcoverCancelledError(Exception):
    """Annulation coopérative d'une étape OBIA, détectée à un checkpoint."""


@dataclass(frozen=True)
class LandcoverControl:
    """Callbacks facultatifs de progression et d'annulation.

    on_progress :
        Reçoit un pourcentage de progression (float).

    is_cancelled :
        Retourne True lorsqu'une annulation est demandée.

    label :
        Nom de l'étape, repris dans le message d'annulation (« <label> annulée. »).

    Une exception provenant d'un callback n'est pas ignorée ni convertie en
    annulation : elle fait échouer le traitement et déclenche son nettoyage.
    Les opérations en cours (GDAL, SLIC) ne sont pas interrompues : le contrôle
    intervient aux points de passage du moteur.
    """

    on_progress: Callable[[float], None] | None = None
    is_cancelled: Callable[[], bool] | None = None
    label: str = "Traitement OBIA"

    def check_cancelled(self) -> None:
        if self.is_cancelled is not None and self.is_cancelled():
            raise LandcoverCancelledError(f"{self.label} annulée.")

    def checkpoint(self, progress: float) -> None:
        """Contrôle l'annulation avant et après la notification."""
        self.check_cancelled()

        if self.on_progress is not None:
            self.on_progress(float(progress))

        # Une annulation peut arriver pendant le callback.
        self.check_cancelled()


def landcover_control(control: object, label: str) -> LandcoverControl:
    """Contrôle d'un moteur : celui fourni, ou un contrôle neutre libellé.

    ValueError si l'objet fourni n'est pas un LandcoverControl.
    """
    if control is None:
        return LandcoverControl(label=label)
    if not isinstance(control, LandcoverControl):
        raise ValueError("control doit être un LandcoverControl.")
    return control


# Annulations coopératives reconnues par le gestionnaire de jobs.
LANDCOVER_CANCELLED = (LandcoverCancelledError,)
