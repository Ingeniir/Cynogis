"""Traçabilité des sorties OBIA : empreinte de l'ortho source, millésime, versions.

Aucun import qgis (testé sans QGIS). plugin_version = cynogis.__version__, que
tests/unit/test_version.py garde identique à metadata.txt.
"""
from __future__ import annotations

import hashlib
import importlib
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

from .. import __version__

# Au-delà, taille + date de modification seulement : hacher plusieurs Go d'ortho
# bloquerait l'étape sans annulation possible.
FULL_HASH_MAX_BYTES = 256 * 1024 * 1024
_CHUNK = 1024 * 1024


def ortho_fingerprint(path: Path, max_bytes: int = FULL_HASH_MAX_BYTES) -> dict[str, Any]:
    """sha256 du fichier source, ou taille + mtime s'il dépasse max_bytes."""
    stat = Path(path).stat()
    base = {"size_bytes": stat.st_size,
            "mtime_utc": datetime.fromtimestamp(stat.st_mtime, UTC).isoformat()}
    if stat.st_size > max_bytes:
        return {"method": "size_mtime", **base}
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while chunk := handle.read(_CHUNK):
            digest.update(chunk)
    return {"method": "sha256", "sha256": digest.hexdigest(), **base}


def parse_acquisition_date(value: str | None) -> str | None:
    """« AAAA » ou « AAAA-MM-JJ » (date de prise de vue) ; None si absent."""
    if value is None or not str(value).strip():
        return None
    text = str(value).strip()
    try:
        parsed = date(int(text), 1, 1) if len(text) == 4 else date.fromisoformat(text)
    except ValueError:
        parsed = None
    if parsed is None or len(text) not in (4, 10) or parsed > date.today():
        raise ValueError(
            "acquisition_date : année « AAAA » ou date « AAAA-MM-JJ » passée attendue.")
    return text


def library_versions() -> dict[str, str | None]:
    """Versions de numpy et scipy (None si absent)."""
    versions: dict[str, str | None] = {}
    for name in ("numpy", "scipy"):
        try:
            versions[name] = importlib.import_module(name).__version__
        except ImportError:
            versions[name] = None
    return versions


def traceability(ortho: dict[str, Any] | None, source_label: str | None,
                 acquisition_date: str | None) -> dict[str, Any]:
    return {"ortho": ortho, "source_label": source_label,
            "acquisition_date": acquisition_date, "plugin_version": __version__}


def unit_provenance(rules_provenance: str, acquisition_date: str | None) -> str:
    """Attribut provenance d'une unité : règles et millésime de l'ortho."""
    vintage = acquisition_date[:4] if acquisition_date else "inconnu"
    return f"{rules_provenance} ; ortho millésime {vintage}"
