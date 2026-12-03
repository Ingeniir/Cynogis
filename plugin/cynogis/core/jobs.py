"""Traitements longs sans geler QGIS. Python pur : testable sans QGIS.

Un outil qui lance des algorithmes Processing ou télécharge est un générateur : il cède une
étape (AlgCall, Fetch) au lieu d'appeler Processing ou le réseau. L'exécuteur (tools/tasks.py)
lance l'étape dans une QgsTask et rappelle quand elle est finie, sur le thread principal ; le
générateur reprend alors avec les résultats. Entre deux étapes, la boucle d'événements de
QGIS est libre.

Une boucle Python longue cède des Pause (via Pacer) : la boucle d'événements traite ce qui
attend (affichage, requêtes du pont) puis la boucle reprend. Un outil qui cède une Pause est
un job comme un autre.

Côté pont, la requête reçoit tout de suite un job_id ; le serveur MCP attend la fin en
interrogeant get_job_status. Un seul job à la fois.
"""
from __future__ import annotations

import time
import uuid
from collections import Counter
from collections.abc import Callable, Generator, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, Protocol

from .cleanup import run_cleanup_steps
from .errors import ErrorCode, ToolError
from .landcover import DelineationConfig, PreparationConfig
from .landcover_execution import LANDCOVER_CANCELLED

if TYPE_CHECKING:
    from ..landcover_processing.segment import SlicConfig

RUNNING, DONE, FAILED, CANCELLED = "running", "done", "failed", "cancelled"
KEEP_FINISHED = 20  # jobs terminés gardés pour get_job_status
PAUSE_INTERVAL_S = 0.1  # une boucle Python rend la main au plus toutes les 100 ms


@dataclass(frozen=True)
class AlgCall:
    """Étape cédée par un outil : un algorithme Processing et ses paramètres."""

    algorithm_id: str
    params: dict[str, Any]


@dataclass(frozen=True)
class Fetch:
    """Étape cédée par un outil : téléchargement HTTP GET (gestionnaire réseau de QGIS).
    Résultat : le contenu (bytes), ou (champs, entités) si geojson."""

    url: str
    authcfg: str | None = None
    label: str = "téléchargement"
    geojson: bool = False

@dataclass(frozen=True)
class PrepareLandcover:
    """Préparation OBIA exécutée hors du thread principal.

    Uniquement des chemins, des valeurs et une copie WKB du périmètre.
    Aucun objet QGIS ne doit être transmis.
    """

    raster_path: Path
    aoi_wkb: bytes
    aoi_crs_wkt: str
    rgb_bands: tuple[int, int, int]
    output_parent: Path
    config: PreparationConfig
    label: str = "Préparation des entrées OBIA"
    nir_band: int | None = None
    source_label: str | None = None
    acquisition_date: str | None = None
    # Surface du périmètre mesurée par l'outil (ellipsoïdale) et sa méthode.
    aoi_area_m2: float | None = None
    aoi_area_method: str | None = None


@dataclass(frozen=True)
class SegmentLandcover:
    """Segmentation d'une préparation existante, sans objet QGIS.

    Construction : chemins absolus et configuration SLIC figée.
    La vérification des fichiers et des grilles reste dans la persistance.
    """

    preparation_directory: Path
    output_parent: Path
    config: SlicConfig
    label: str = "Segmentation des paysages OBIA"

    def __post_init__(self) -> None:
        from ..landcover_processing.segment import SlicConfig

        for name in ("preparation_directory", "output_parent"):
            path = getattr(self, name)
            if not isinstance(path, Path) or not path.is_absolute():
                raise ValueError(f"{name} doit être un Path absolu.")

        if type(self.config) is not SlicConfig:
            raise ValueError("config doit être une SlicConfig exacte.")
        if not isinstance(self.label, str) or not self.label.strip():
            raise ValueError("label doit être un texte non vide.")


def _absolute_paths(step: Any, names: tuple[str, ...]) -> None:
    for name in names:
        path = getattr(step, name)
        if not isinstance(path, Path) or not path.is_absolute():
            raise ValueError(f"{name} doit être un Path absolu.")


@dataclass(frozen=True)
class ExtractLandcoverFeatures:
    """Caractéristiques des objets d'une segmentation existante, sans objet QGIS."""

    preparation_directory: Path
    segmentation_directory: Path
    output_parent: Path
    label: str = "Caractéristiques des objets OBIA"

    def __post_init__(self) -> None:
        _absolute_paths(self, ("preparation_directory", "segmentation_directory",
                               "output_parent"))


@dataclass(frozen=True)
class DelineateLandcover:
    """Fusion des objets et vectorisation des unités délimitées, sans objet QGIS."""

    preparation_directory: Path
    segmentation_directory: Path
    features_directory: Path
    output_parent: Path
    config: DelineationConfig
    label: str = "Délimitation des unités OBIA"
    rules_path: Path | None = None   # None : règles de classification livrées

    def __post_init__(self) -> None:
        _absolute_paths(self, ("preparation_directory", "segmentation_directory",
                               "features_directory", "output_parent"))
        if self.rules_path is not None:
            _absolute_paths(self, ("rules_path",))
        if type(self.config) is not DelineationConfig:
            raise ValueError("config doit être une DelineationConfig exacte.")


# Étapes OBIA : tâche dédiée, verrou inter-instances, attente de l'arrêt effectif.
LANDCOVER_STEPS = (PrepareLandcover, SegmentLandcover, ExtractLandcoverFeatures,
                   DelineateLandcover)


@dataclass(frozen=True)
class Pause:
    """Étape cédée par une boucle Python : rendre la main à la boucle d'événements."""

    label: str
    progress: float | None = None  # 0 à 100 si le total est connu


class Pacer:
    """Points de pause d'une boucle : « yield from pace(i) » cède une Pause si la dernière
    date de plus de interval_s, sinon ne fait rien (coût : une lecture d'horloge)."""

    def __init__(self, label: str, total: int | None = None,
                 interval_s: float = PAUSE_INTERVAL_S) -> None:
        self.label, self.total, self.interval_s = label, total, interval_s
        self._last = time.monotonic()

    def __call__(self, done: int | None = None) -> Generator[Pause, Any, None]:
        if time.monotonic() - self._last < self.interval_s:
            return
        progress = 100.0 * done / self.total if self.total and done is not None else None
        yield Pause(self.label, progress)
        self._last = time.monotonic()


def run_now(steps: Generator[Pause, Any, Any]) -> Any:
    """Déroule d'un coup un générateur qui ne cède que des Pause (appel hors job, sur un
    volume borné), et renvoie son résultat."""
    try:
        while True:
            step = next(steps)
            if not isinstance(step, Pause):
                raise TypeError(f"Étape inattendue hors job : {step!r}")
    except StopIteration as stop:
        return stop.value


# --- Notes d'exécution ---------------------------------------------------------------------
# Un helper partagé (ex. area_m2) signale un fait sans le faire remonter à la main : le
# dispatcher rattache les notes à l'appel en cours (ou à son job) et les ajoute aux warnings.
_notes: Counter[str] | None = None


def note(template: str) -> None:
    """Note à reporter en avertissement ; {n} dans template = nombre d'occurrences.
    Hors appel d'outil (console, script), ne fait rien."""
    if _notes is not None:
        _notes[template] += 1


@contextmanager
def collecting(notes: Counter[str]) -> Iterator[None]:
    """Rattache les note() du code exécuté dans le bloc à notes (imbrication possible)."""
    global _notes
    previous, _notes = _notes, notes
    try:
        yield
    finally:
        _notes = previous


def render_notes(notes: Counter[str]) -> list[str]:
    return [template.format(n=n) for template, n in notes.items()]


LandcoverStep = PrepareLandcover | SegmentLandcover | ExtractLandcoverFeatures | DelineateLandcover
Step = AlgCall | Fetch | Pause | LandcoverStep
# Type de retour des outils et helpers qui cèdent des étapes (appel avec « yield from »).
Steps = Generator[Step, Any, Any]
Done = Callable[[Any, "BaseException | None"], None]  # (résultats, erreur)


class Executor(Protocol):
    def start(
        self,
        step: AlgCall | Fetch | LandcoverStep,
        done: Done,
    ) -> Any:
        """Lance l'étape et renvoie un handle ; done est appelé une fois, sur le thread
        principal, après le retour de start."""
        ...

    def progress(self, handle: Any) -> float:
        """Avancement de l'étape en cours, de 0 à 100."""
        ...

    def cancel(self, handle: Any) -> None: ...

    def pause(self, resume: Callable[[], None]) -> None:
        """Appelle resume depuis la boucle d'événements, une fois ce qui attend traité."""
        ...


Finisher = Callable[[Any, "BaseException | None"], Any]  # (résultat, erreur) → réponse finale


@dataclass
class Job:
    id: str
    tool: str
    generator: Generator[Step, Any, Any]
    finisher: Finisher
    status: str = RUNNING
    step: int = 0
    algorithm: str = ""
    handle: Any = None     # étape Processing en cours, None pendant une boucle Python
    progress: float | None = None  # avancement annoncé par la dernière Pause
    response: Any = None   # réponse finale, fournie par finisher
    notes: Counter[str] = field(default_factory=Counter)  # note() du générateur
    started: float = field(default_factory=time.monotonic)
    finished: float | None = None
    wait_for_stop: bool = False
    cancellation_reason: str | None = None

@dataclass(frozen=True)
class DetachedJobOutcome:
    """Diagnostic d'un job dont le dispatcher a été détaché.

    Ce résultat est interne : ce n'est pas une réponse du protocole MCP.
    Il ne conserve ni l'objet exception, ni sa cause, ni leur traceback :
    seulement des chaînes. Les répertoires viennent uniquement de
    ToolError.details (erreur ou cause directe) ou du résultat, jamais
    du texte d'un message.
    """

    error_type: str | None
    error_code: str | None
    error_message: str | None
    cause_type: str | None
    retained_output_directory: str | None
    residual_directory: str | None


def _detail_text(details: dict[str, Any], key: str) -> str | None:
    value = details.get(key)
    return value if isinstance(value, str) else None

def _finish_detached_job(
        result: Any,
        error: BaseException | None,
) -> DetachedJobOutcome:
    """Conserve un diagnostic sans audit ni accès au dispatcher."""
    cause = error.__cause__ if error is not None else None
    details: dict[str, Any] = {}
    # La cause d'abord : les détails de l'erreur elle-même priment.
    for candidate in (cause, error):
        if isinstance(candidate, ToolError) and isinstance(candidate.details, dict):
            details.update(candidate.details)

    retained = _detail_text(details, "retained_output_directory")
    if retained is None and isinstance(result, dict):
        retained = _detail_text(result, "output_directory")

    return DetachedJobOutcome(
        error_type=type(error).__name__ if error is not None else None,
        error_code=error.code.value if isinstance(error, ToolError) else None,
        error_message=str(error) if error is not None else None,
        cause_type=type(cause).__name__ if cause is not None else None,
        retained_output_directory=retained,
        residual_directory=_detail_text(details, "residual_directory"),
    )


class JobManager:
    def __init__(self, executor: Executor) -> None:
        self.executor = executor
        self._jobs: dict[str, Job] = {}
        self._finishers_detached = False

    @property
    def running(self) -> Job | None:
        return next((j for j in self._jobs.values() if j.status == RUNNING), None)

    def start(self, tool: str, generator: Generator[Step, Any, Any], first: Step,
              finisher: Finisher, notes: Counter[str] | None = None) -> Job:
        """Démarre un job dont le générateur vient de céder sa première étape ; notes
        reçoit les note() de la suite du générateur."""
        if self._finishers_detached:
            raise ToolError(
                ErrorCode.BUSY,
                "Ce gestionnaire de traitements est détaché "
                "à la suite du déchargement du plugin"
            )
        job = Job(uuid.uuid4().hex[:12], tool, generator, finisher,
                  notes=Counter() if notes is None else notes)
        self._jobs[job.id] = job
        self._prune()
        self._launch(job, first)
        return job

    def get(self, job_id: str) -> Job:
        job = self._jobs.get(job_id)
        if job is None:
            raise ToolError(ErrorCode.JOB_NOT_FOUND,
                            f"Traitement {job_id} inconnu (QGIS redémarré ?).")
        return job

    def status(self, job: Job) -> dict[str, Any]:
        if job.status != RUNNING:
            progress = 100.0
        elif job.handle is not None:
            progress = self.executor.progress(job.handle)
        else:
            progress = job.progress or 0.0
        return {
            "job_id": job.id,
            "tool": job.tool,
            "status": job.status,
            "step": job.step,
            "algorithm": job.algorithm,
            "progress": round(progress, 1),
            "elapsed_s": round((job.finished or time.monotonic()) - job.started, 1),
            "cancellation_requested": job.cancellation_reason is not None,
        }

    def cancel(self, job: Job, reason: str = "Traitement annulé.") -> None:
        if job.status != RUNNING:
            return

        if job.wait_for_stop:
            if job.cancellation_reason is not None:
                return

            job.cancellation_reason = reason
            try:
                self.executor.cancel(job.handle)
            except Exception:
                job.cancellation_reason = None
                raise

            return

        job.status = CANCELLED
        self.executor.cancel(job.handle)
        job.generator.close()
        self._finish(job, None, ToolError(ErrorCode.CANCELLED, reason), CANCELLED)


    def cancel_all(self, reason: str) -> None:
        """Tente l'annulation de chaque job sans abandonner au premier échec."""
        run_cleanup_steps(
            (
                f"annulation du job {job.id}",
                lambda job=job: self.cancel(job, reason),
            )
            for job in list(self._jobs.values())
        )

    # --- Déroulement ---------------------------------------------------------------------
    def _launch(self, job: Job, step: Any) -> None:
        job.wait_for_stop = isinstance(step, LANDCOVER_STEPS)

        if isinstance(step, Pause):
            job.algorithm, job.progress, job.handle = step.label, step.progress, None
            self.executor.pause(lambda: self._advance(job, None, None))
            return

        if not isinstance(step, (AlgCall, Fetch, *LANDCOVER_STEPS)):
            self._advance(job, None, TypeError(f"Étape inattendue : {step!r}"))
            return

        job.step += 1
        job.algorithm = step.algorithm_id if isinstance(step, AlgCall) else step.label
        job.progress = None

        try:
            job.handle = self.executor.start(
                step,
                lambda value, error: self._advance(job, value, error),
            )
        except Exception as exc:
            self._advance(job, None, exc)

    def _advance(self, job: Job, value: Any, error: BaseException | None) -> None:
        if job.status != RUNNING:
            return

        if self._finishers_detached:
            self._finish_detached_step(job, value, error)
            return

        if job.wait_for_stop:
            cancellation = isinstance(
                error, LANDCOVER_CANCELLED
            )
            requested = job.cancellation_reason is not None

            if cancellation or (requested and error is None):
                reason = (
                    job.cancellation_reason
                    if requested
                    else str(error)
                )
                details = None

                if isinstance(value, dict) and value.get("output_directory"):
                    details = {
                        "retained_output_directory": value["output_directory"],
                        "outputs_loaded": False,
                    }
                    reason = (
                        f"{reason} Des fichiers complets ont été conservés ; "
                        "ils n'ont pas été chargés dans le projet."
                    )

                self._stop_landcover(
                    job,
                    ToolError(ErrorCode.CANCELLED, reason, details),
                    CANCELLED,
                )
                return

            if requested and error is not None:
                self._stop_landcover(job, error, FAILED)
                return

        try:
            with collecting(job.notes):
                step = job.generator.throw(error) if error else job.generator.send(value)
        except StopIteration as stop:
            self._finish(job, stop.value, None, DONE)
        except Exception as exc:
            self._finish(job, None, exc, FAILED)
        else:
            self._launch(job, step)

    def _finish(self, job: Job, result: Any, error: BaseException | None, status: str) -> None:
        job.status, job.finished, job.handle = status, time.monotonic(), None
        job.response = job.finisher(result, error)

    def _prune(self) -> None:
        finished = sorted((j for j in self._jobs.values() if j.finished is not None),
                          key=lambda j: j.finished or 0.0)
        for job in finished[:-KEEP_FINISHED]:
            del self._jobs[job.id]

    def _stop_landcover(
            self,
            job: Job,
            error: BaseException,
            status: str,
    ) -> None:
        """Termine sans reprendre le code de publication du générateur."""
        try:
            with collecting(job.notes):
                job.generator.close()
        except Exception as close_error:
            combined = RuntimeError(
                f"{error} ; fermeture du générateur impossible : {close_error}"
            )
            combined.__cause__ = error
            self._finish(job, None, combined, FAILED)
        else:
            self._finish(job, None, error, status)

    def detach_finishers(self) -> None:
        """Détache définitivement les finisseurs du dispatcher.

        N'annule pas les tâches et ne confirme pas leur arrêt.
        Les callbacks de l'exécuteur restent raccordés au JobManager.
        """
        if self._finishers_detached:
            return

        self._finishers_detached = True

        for job in self._jobs.values():
            job.finisher = _finish_detached_job

    def _finish_detached_step(
            self,
            job: Job,
            value: Any,
            error: BaseException | None,
    ) -> None:
        """Termine un job détaché sans reprendre normalement son générateur.

        Appelée au retour de l'exécuteur, pas lors de la seule demande
        d'annulation. Les fichiers déjà produits ne sont pas supprimés.
        """
        # Une erreur technique reste prioritaire sur l'abandon du job.
        if error is not None and not isinstance(
            error, LANDCOVER_CANCELLED
        ):
            self._stop_landcover(job, error, FAILED)
            return

        details: dict[str, Any] = {}
        if isinstance(value, dict):
            directory = value.get("output_directory")
            if isinstance(directory, str):
                details["retained_output_directory"] = directory

        reason = (
            "Job abandonné après le détachement du gestionnaire ; "
            "le générateur ne sera pas repris."
        )
        if details:
            reason += " Les fichiers de sortie déjà produits sont conservés."

        self._stop_landcover(
            job,
            ToolError(
                ErrorCode.CANCELLED,
                reason,
                details or None,
            ),
            CANCELLED,
        )
