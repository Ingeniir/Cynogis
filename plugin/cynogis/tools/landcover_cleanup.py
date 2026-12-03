"""Inventaire et purge des dossiers de sortie OBIA (mcp_outputs/obia)."""
from __future__ import annotations

import gc
import logging
import shutil
import time
from collections.abc import Callable
from pathlib import Path
from uuid import uuid4

from qgis.core import QgsProject, QgsProviderRegistry
from qgis.PyQt.QtCore import QCoreApplication

from ..core.cleanup import run_cleanup_steps
from ..core.dispatcher import ToolResult
from ..core.errors import ErrorCode, ToolError
from ..core.landcover_outputs import (
    OutputRun,
    children_first,
    describe,
    scan_runs,
    select_runs,
    usable_root,
)
from ..core.registry import Level, tool
from ..core.schema import Param
from ..ui.confirm import register_detail_provider
from .common import source_path
from .landcover_guard import acquire_landcover_guard
from .outputs import FALLBACK_DIR, OBIA_DIRNAME, OUTPUT_DIRNAME

logger = logging.getLogger("cynogis.landcover_cleanup")
_ATTEMPTS, _PAUSE_S = 5, 0.2


def _roots() -> list[Path]:
    """Racines OBIA existantes : celle du projet, puis le repli ~/.cynogis. Rien n'est créé."""
    home = QgsProject.instance().homePath()
    candidates = [Path(home) / OUTPUT_DIRNAME / OBIA_DIRNAME] if home else []
    candidates.append(FALLBACK_DIR / OBIA_DIRNAME)
    roots: list[Path] = []
    for candidate in candidates:
        root = usable_root(candidate)        # lien ou jonction : ignorée
        if root is not None and root not in roots:
            roots.append(root)
    return roots


def _layer_sources() -> list[tuple[str, Path]]:
    return [(layer.name(), Path(path))
            for layer in QgsProject.instance().mapLayers().values()
            if (path := source_path(layer))]


def _runs() -> list[OutputRun]:
    return [run for root in _roots() for run in scan_runs(root)]


def _selection(params: dict) -> tuple[list[OutputRun], list[tuple[str, str]]]:
    try:
        return select_runs(_runs(), _layer_sources(), run_ids=params.get("run_ids"),
                           older_than_days=params.get("older_than_days"), now=time.time())
    except ValueError as exc:
        raise ToolError(ErrorCode.INVALID_PARAMS, str(exc)) from exc


def _mb(size: int) -> str:
    return f"{size / 1_048_576:.1f} Mo"


def _release_ogr(directory: Path) -> None:
    """Ferme les connexions OGR partagées que QGIS garde sur les GeoPackage du dossier.

    Une couche retirée du projet peut laisser son GeoPackage ouvert dans le pool de
    connexions OGR : on invalide ce pool pour chaque fichier. Au mieux : un échec est
    journalisé, le renommage qui suit dira si un fichier reste verrouillé.
    """
    registry = QgsProviderRegistry.instance()
    for gpkg in directory.rglob("*.gpkg"):
        try:
            provider = registry.createProvider("ogr", str(gpkg))
            if provider is not None:
                provider.invalidateConnections(str(gpkg))
                del provider
        except Exception:
            logger.exception("Connexions OGR non libérées : %s", gpkg)
    gc.collect()
    QCoreApplication.processEvents()


def _retry(operation: Callable[[], object]) -> None:
    """Quelques tentatives espacées : QGIS peut fermer un fichier avec retard."""
    for attempt in range(_ATTEMPTS):
        try:
            operation()
            return
        except PermissionError:
            if attempt == _ATTEMPTS - 1:
                raise
            QCoreApplication.processEvents()
            gc.collect()
            time.sleep(_PAUSE_S)


def _delete_run(run: OutputRun, children: list[OutputRun], deleted: list[str],
                partial: list[str]) -> None:
    """Supprime un run, atomique au mieux.

    0. Un enfant sélectionné mais non supprimé (verrouillé…) garde son parent.
    1. Renommage du dossier (échoue sous Windows si un fichier est ouvert) : en cas
       d'échec, rien n'est supprimé.
    2. Suppression du contenu, manifeste en dernier : un état partiel garde son
       manifeste et peut être purgé à nouveau (run_id = nom renommé).
    """
    manifest = run.manifest
    if not manifest:                         # refusé par select_runs : ne doit pas arriver
        raise OSError("run sans manifeste OBIA, rien supprimé")
    if kept := [child.run_id for child in children if str(child.path) not in deleted]:
        raise OSError(f"référencé par {', '.join(kept)} (non supprimé), rien supprimé")
    _release_ogr(run.path)
    tomb = run.path.with_name(f"{run.path.name}.purge-{uuid4().hex[:8]}")
    try:
        _retry(lambda: run.path.rename(tomb))
    except OSError as exc:
        raise OSError(f"fichier verrouillé, rien supprimé ({exc})") from exc
    try:
        for child in tomb.iterdir():
            if child.name != manifest:
                shutil.rmtree(child) if child.is_dir() else child.unlink()
        (tomb / manifest).unlink()
        tomb.rmdir()
    except OSError as exc:
        partial.append(str(tomb))
        raise OSError(f"suppression partielle, reste {tomb} ({exc})") from exc
    deleted.append(str(run.path))


@tool(level=Level.READ)
def list_landcover_outputs() -> dict:
    """Liste les dossiers de sortie OBIA (préparation, segmentation, caractéristiques,
    délimitation) de <projet>/mcp_outputs/obia et du repli ~/.cynogis/mcp_outputs/obia :
    run_id, type, date, taille, manifeste présent, couches du projet qui les utilisent et
    motif qui interdirait leur purge (purge_refusal, null si purgeable). À utiliser avant
    purge_landcover_outputs. Ne modifie rien."""
    sources = _layer_sources()
    runs = _runs()
    return {
        "roots": [str(root) for root in _roots()],
        "runs": [describe(run, sources) for run in runs],
        "total_mb": round(sum(run.size_bytes for run in runs) / 1_048_576, 2),
    }


@tool(level=Level.DESTROY, params={
    "run_ids": Param("array", "run_id des dossiers à supprimer (voir "
                     "list_landcover_outputs).", required=False, default=None,
                     items="string"),
    "older_than_days": Param("integer", "Supprime les dossiers dont le manifeste date "
                             "d'au moins ce nombre de jours (entier >= 1).", required=False,
                             default=None),
})
def purge_landcover_outputs(run_ids: list[str] | None = None,
                            older_than_days: int | None = None) -> ToolResult:
    """Supprime des dossiers de sortie OBIA, après confirmation humaine. Au moins un
    critère (run_ids, older_than_days ; cumulés s'ils sont donnés tous les deux), jamais
    de purge totale implicite. Refuse tout dossier hors de mcp_outputs/obia, sans
    manifeste OBIA, contenant un lien, ou contenant la source d'une couche du projet ;
    refuse tout si un traitement OBIA est en cours (BUSY). Un dossier verrouillé par
    QGIS n'est pas supprimé et est signalé en avertissement."""
    release = acquire_landcover_guard()      # BUSY si un traitement OBIA tourne
    try:
        selected, refused = _selection({"run_ids": run_ids,
                                        "older_than_days": older_than_days})
        deleted: list[str] = []
        partial: list[str] = []
        failures = run_cleanup_steps(
            (str(run.path), lambda run=run, kids=kids: _delete_run(run, kids, deleted, partial))
            for run, kids in children_first(selected))
    finally:
        release()
    freed = sum(run.size_bytes for run in selected if str(run.path) in deleted)
    warnings = [f"Non supprimé : {label} : {exc}" for label, exc in failures]
    if not selected:
        warnings.append("Aucun dossier supprimé.")
    return ToolResult(
        data={
            "deleted": deleted,
            "freed_mb": round(freed / 1_048_576, 2),
            "refused": [{"target": target, "reason": reason} for target, reason in refused],
            "failed": [{"path": label, "reason": str(exc)} for label, exc in failures],
            "partial": partial,
        },
        warnings=warnings,
        outputs=[*deleted, *partial],         # chemins supprimés, même partiellement : audit
    )


def _purge_details(params: dict) -> list[str]:
    selected, refused = _selection(params)   # ToolError : appel refusé avant confirmation
    lines = [f"Dossiers supprimés : {len(selected)} "
             f"({_mb(sum(run.size_bytes for run in selected))})"]
    lines += [f"  {run.kind} : {run.path}" for run in selected[:20]]
    if len(selected) > 20:
        lines.append(f"  … et {len(selected) - 20} autres")
    if refused:
        lines.append(f"Refusés : {len(refused)}")
        lines += [f"  {target} : {reason}" for target, reason in refused[:20]]
    return lines


register_detail_provider("purge_landcover_outputs", _purge_details)
