"""Dossier temporaire d'un fichier d'intégration : effacé après succès, gardé après échec.

Même règle que scripts/run_qgis_integration.py, mais aussi pour un fichier lancé seul
(python-qgis.bat fichier.py) ou par pytest hors du lanceur : tous les dossiers d'essai
vont sous une seule racine, effacée à la fin du fichier.
"""

from __future__ import annotations

import gc
import shutil
import sys
import tempfile
import time
from pathlib import Path


class TempRoot:
    def __init__(self, prefix: str) -> None:
        self.path = Path(tempfile.mkdtemp(prefix=prefix)).resolve()

    def __truediv__(self, name: str) -> Path:
        return self.path / name

    def new(self, prefix: str) -> Path:
        """Sous-dossier neuf, propre à un essai."""
        return Path(tempfile.mkdtemp(prefix=prefix, dir=self.path))

    def close(self, failed: bool, timeout: float = 5.0) -> None:
        if failed:
            print(f"dossier temporaire conservé : {self.path}", file=sys.stderr, flush=True)
            return
        from qgis.PyQt.QtCore import QCoreApplication, QEvent

        deadline = time.monotonic() + timeout
        while True:
            QCoreApplication.processEvents()
            # deleteLater des couches : processEvents() ne les traite pas hors boucle
            # d'événements, et leur fichier resterait ouvert.
            QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
            gc.collect()
            try:
                shutil.rmtree(self.path)
                return
            except PermissionError as exc:
                if time.monotonic() > deadline:
                    print(f"dossier temporaire non effacé (fichier encore ouvert) : "
                          f"{exc.filename}", file=sys.stderr, flush=True)
                    return
                time.sleep(0.1)


def module_fixture(pytest, root: TempRoot):
    """Fixture autouse de module : efface la racine si aucun essai du module n'a échoué."""

    @pytest.fixture(scope="module", autouse=True)
    def _clean_temp_root(request):
        before = request.session.testsfailed
        yield
        root.close(failed=request.session.testsfailed > before)

    return _clean_temp_root
