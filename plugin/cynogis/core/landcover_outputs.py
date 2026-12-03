"""Inventaire et sélection des dossiers de sortie OBIA à purger.

Aucune dépendance QGIS. Les dossiers sont lus sur disque (pathlib), les sources des
couches du projet sont fournies par l'appelant. Un dossier n'est jamais proposé à la
suppression s'il est hors de la racine OBIA (chemin résolu : liens et jonctions
neutralisés), sans manifeste OBIA, s'il contient un lien ou une jonction, s'il
contient la source d'une couche du projet, ou s'il est référencé par un run conservé.

Références entre runs : segmentation.json cite sa préparation (preparation.directory),
features.json et delineation.json leurs dossiers d'entrée (input_directories). Les
manifestes antérieurs à input_directories n'ont que des empreintes (inputs_sha256) :
pour eux, aucun parent connu, comme avant.
"""
from __future__ import annotations

import json
import os
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

# Manifeste publié en dernier par chaque étape : sa présence signe un dossier OBIA complet.
MANIFESTS = {
    "preparation.json": "préparation",
    "segmentation.json": "segmentation",
    "features.json": "caractéristiques",
    "delineation.json": "délimitation",
}
# Préfixes de tempfile.mkdtemp dans landcover_processing : dossier OBIA, même incomplet.
RUN_PREFIXES = ("obia_", "segmentation_", "features_", "delineation_")
DAY_SECONDS = 86_400


@dataclass(frozen=True)
class OutputRun:
    path: Path
    root: Path
    kind: str | None          # None : pas de manifeste OBIA
    modified: float           # horodatage du manifeste (sinon du dossier)
    size_bytes: int
    has_link: bool            # lien symbolique ou jonction à l'intérieur
    parents: tuple[Path, ...] = ()   # dossiers de runs cités par le manifeste

    @property
    def run_id(self) -> str:
        return self.path.name

    @property
    def manifest(self) -> str | None:
        return next((name for name, kind in MANIFESTS.items() if kind == self.kind), None)


def _is_link(entry: os.DirEntry) -> bool:
    return entry.is_symlink() or os.path.isjunction(entry.path)


def _tree_size(directory: Path) -> tuple[int, bool]:
    """Taille des fichiers et présence d'un lien, sans jamais suivre un lien."""
    size, has_link = 0, False
    with os.scandir(directory) as entries:
        for entry in entries:
            if _is_link(entry):
                has_link = True
            elif entry.is_dir(follow_symlinks=False):
                sub_size, sub_link = _tree_size(Path(entry.path))
                size, has_link = size + sub_size, has_link or sub_link
            else:
                size += entry.stat(follow_symlinks=False).st_size
    return size, has_link


def _parents(manifest: Path) -> tuple[Path, ...]:
    """Dossiers parents cités par le manifeste (aucun si illisible ou ancien format)."""
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ()
    if not isinstance(data, dict):
        return ()
    cited = []
    preparation = data.get("preparation")
    if isinstance(preparation, dict):
        cited.append(preparation.get("directory"))
    inputs = data.get("input_directories")
    if isinstance(inputs, dict):
        cited.extend(inputs.values())
    return tuple(Path(p) for p in cited if isinstance(p, str) and p)


def _run(path: Path, root: Path) -> OutputRun:
    manifest = next((path / name for name in MANIFESTS if (path / name).is_file()), None)
    size, has_link = _tree_size(path)
    return OutputRun(
        path=path, root=root,
        kind=MANIFESTS[manifest.name] if manifest else None,
        modified=(manifest or path).stat().st_mtime,
        size_bytes=size, has_link=has_link,
        parents=_parents(manifest) if manifest else ())


def usable_root(candidate: Path) -> Path | None:
    """Racine candidate résolue, None si absente ou si elle est un lien ou une jonction.

    Contrôle fait AVANT resolve() : une racine-jonction ferait parcourir sa cible.
    """
    if candidate.is_symlink() or os.path.isjunction(candidate) or not candidate.is_dir():
        return None
    return candidate.resolve()


def scan_runs(root: Path) -> list[OutputRun]:
    """Dossiers OBIA sous la racine (y compris dans ses sous-dossiers), triés par date.

    Un dossier est un run s'il contient un manifeste OBIA ou porte un préfixe de run ;
    les autres dossiers sont parcourus. Les liens et jonctions ne sont jamais suivis.
    """
    root = root.resolve()
    runs: list[OutputRun] = []
    pending = [root]
    while pending:
        with os.scandir(pending.pop()) as entries:
            for entry in entries:
                if _is_link(entry) or not entry.is_dir(follow_symlinks=False):
                    continue
                path = Path(entry.path)
                if entry.name.startswith(RUN_PREFIXES) or any(
                        (path / name).is_file() for name in MANIFESTS):
                    runs.append(_run(path, root))
                else:
                    pending.append(path)
    return sorted(runs, key=lambda run: run.modified)


def _resolved(path: Path) -> Path | None:
    try:
        return Path(path).resolve()
    except (OSError, RuntimeError):
        return None


def layers_inside(run: OutputRun, sources: Iterable[tuple[str, Path]]) -> list[str]:
    """Noms des couches dont la source est dans le dossier du run."""
    directory = _resolved(run.path)
    found = []
    for name, source in sources:
        resolved = _resolved(source)
        if directory and resolved and (resolved == directory or directory in resolved.parents):
            found.append(name)
    return found


def refusal(run: OutputRun, sources: Iterable[tuple[str, Path]]) -> str | None:
    """Motif de refus de suppression, None si le dossier peut être supprimé."""
    resolved, root = _resolved(run.path), _resolved(run.root)
    if resolved is None or root is None or root not in resolved.parents:
        return "hors de la racine des sorties OBIA"
    if run.kind is None:
        return "manifeste OBIA absent (dossier incomplet ou étranger)"
    if run.has_link:
        return "contient un lien symbolique ou une jonction"
    used = layers_inside(run, sources)
    if used:
        return "utilisé par une couche du projet : " + ", ".join(used)
    return None


def select_runs(
        runs: Sequence[OutputRun],
        sources: Iterable[tuple[str, Path]],
        *,
        run_ids: Sequence[str] | None,
        older_than_days: int | None,
        now: float,
) -> tuple[list[OutputRun], list[tuple[str, str]]]:
    """Runs à supprimer et refus (dossier ou run_id, motif).

    Les critères se cumulent (ET). Aucun critère : ValueError, jamais de purge totale
    implicite. Un run_id inconnu est refusé, pas ignoré.
    """
    if run_ids is None and older_than_days is None:
        raise ValueError("Préciser run_ids ou older_than_days : aucune purge totale "
                         "implicite.")
    if run_ids is not None and (not run_ids or not all(
            isinstance(r, str) and r.strip() for r in run_ids)):
        raise ValueError("run_ids doit être une liste non vide d'identifiants.")
    for run_id in run_ids or ():
        if any(c in run_id for c in ("/", "\\", ":")) or ".." in run_id:
            raise ValueError(f"run_id invalide (nom de dossier simple attendu) : {run_id!r}")
    if older_than_days is not None and (
            isinstance(older_than_days, bool) or not isinstance(older_than_days, int)
            or older_than_days < 1):
        # 0 sélectionnerait tous les runs : purge totale implicite.
        raise ValueError("older_than_days doit être un entier supérieur ou égal à 1.")

    sources = list(sources)
    wanted = None if run_ids is None else {r.strip() for r in run_ids}
    matched = [
        run for run in runs
        if (wanted is None or run.run_id in wanted)
        and (older_than_days is None or now - run.modified >= older_than_days * DAY_SECONDS)
    ]
    refused = [(run_id, "introuvable") for run_id in sorted(
        (wanted or set()) - {run.run_id for run in runs})]
    selected = []
    for run in matched:
        reason = refusal(run, sources)
        if reason:
            refused.append((str(run.path), reason))
        else:
            selected.append(run)
    # Un parent cité par un run conservé reste ; refuser un parent peut en libérer
    # d'autres, d'où la boucle jusqu'à stabilité.
    while True:
        kept = [run for run in runs if run not in selected]
        blocked = [(run, child) for run in selected for child in kept
                   if _resolved(run.path) in {_resolved(p) for p in child.parents}]
        if not blocked:
            return selected, refused
        for run, child in blocked:
            if run in selected:
                selected.remove(run)
                refused.append((str(run.path), f"référencé par {child.run_id}"))


def children_first(runs: Sequence[OutputRun]) -> list[tuple[OutputRun, list[OutputRun]]]:
    """Ordre de suppression : (run, runs de la liste qui le citent), enfants d'abord.

    Le pipeline est fixe (préparation -> ... -> délimitation) : un enfant est toujours
    d'un type plus tardif. Si un enfant n'a pas pu être supprimé, l'appelant garde le
    parent : jamais de manifeste pointant vers un dossier supprimé.
    """
    rank = {kind: i for i, kind in enumerate(MANIFESTS.values())}
    ordered = sorted(runs, key=lambda run: -rank.get(run.kind, -1))
    return [(run, [child for child in runs
                   if _resolved(run.path) in {_resolved(p) for p in child.parents}])
            for run in ordered]


def describe(run: OutputRun, sources: Iterable[tuple[str, Path]]) -> dict:
    """Description d'un run pour l'IA (inventaire)."""
    sources = list(sources)
    return {
        "run_id": run.run_id,
        "type": run.kind,
        "date": datetime.fromtimestamp(run.modified).isoformat(timespec="seconds"),
        "size_mb": round(run.size_bytes / 1_048_576, 2),
        "manifest": run.kind is not None,
        "used_by_layers": layers_inside(run, sources),
        "purge_refusal": refusal(run, sources),
        "path": str(run.path),
    }
