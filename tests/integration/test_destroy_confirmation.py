"""Non-régression de la confirmation humaine des outils DESTROY (ui/confirm.py).

    .venv/Scripts/python scripts/run_qgis_integration.py -- -q TEST
    (TEST = tests/integration/test_destroy_confirmation.py)

Vrai registre (TOOL_MODULES), vrai Dispatcher, vrai make_confirmer et vrais detail
providers ; seule la QMessageBox est remplacée par une boîte qui enregistre son contenu et
répond Non. On vérifie le chemin AVANT le handler : on ne fait que refuser, aucune donnée
n'est modifiée (contrôlé).

- provider sain : la fenêtre s'ouvre, avec les lignes du provider ; refus -> PERMISSION_DENIED ;
- provider qui lève une exception quelconque : la fenêtre s'ouvre quand même ;
- provider qui lève une ToolError : refus avant la fenêtre, avec le code de la ToolError.
"""
from __future__ import annotations

import json
import os
from typing import ClassVar

import pytest
from _pyqgis_abi import skip_if_foreign_pyqgis

skip_if_foreign_pyqgis(pytest)
pytest.importorskip("qgis.core", exc_type=ImportError)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from qgis.core import (  # noqa: E402
    QgsApplication,
    QgsFeature,
    QgsGeometry,
    QgsProject,
    QgsVectorLayer,
)

_QGS = QgsApplication.instance()
if _QGS is None:
    _QGS = QgsApplication([], True)
    _QGS.initQgis()

import cynogis.plugin as plugin_mod  # noqa: E402
from cynogis.bridge.protocol import PROTOCOL_VERSION, decode_request  # noqa: E402
from cynogis.core.audit import AuditLog  # noqa: E402
from cynogis.core.dispatcher import Dispatcher  # noqa: E402
from cynogis.core.errors import ErrorCode, ToolError  # noqa: E402
from cynogis.core.policy import PermissionPolicy  # noqa: E402
from cynogis.core.registry import ToolRegistry  # noqa: E402
from cynogis.ui import confirm as confirm_mod  # noqa: E402

TOOLS = ["request_commit", "delete_features", "delete_field", "merge_features",
         "save_project", "execute_pyqgis"]


class FakeBox:
    """QMessageBox minimale : enregistre ce qui serait affiché, répond toujours Non."""

    class Icon:
        Warning = "warning"

    class StandardButton:
        Yes = 0x4000
        No = 0x10000

    opened: ClassVar[list[dict]] = []

    def __init__(self, parent=None):
        self.content: dict = {}

    def __getattr__(self, name):          # setText, setDetailedText, setIcon…
        if name.startswith("set"):
            return lambda *args: self.content.__setitem__(name, args)
        raise AttributeError(name)

    def exec(self):
        FakeBox.opened.append(self.content)

    def clickedButton(self):
        return FakeBox.StandardButton.No

    def button(self, which):
        return which

    def reject(self):
        pass


class FakeTimer:
    def __init__(self, parent=None):
        self.timeout = self

    def connect(self, slot):
        pass

    def setSingleShot(self, flag):
        pass

    def start(self, msec):
        pass


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(confirm_mod, "QMessageBox", FakeBox)
    monkeypatch.setattr(confirm_mod, "QTimer", FakeTimer)
    FakeBox.opened = []

    layer = QgsVectorLayer("Polygon?crs=EPSG:2975&field=nom:string", "parcelles", "memory")
    features = []
    for i in range(3):
        feature = QgsFeature(layer.fields())
        x = 341000 + 10 * i
        feature.setGeometry(QgsGeometry.fromWkt(
            f"POLYGON(({x} 7642000,{x + 10} 7642000,{x + 10} 7642010,{x} 7642010,"
            f"{x} 7642000))"))
        feature.setAttribute("nom", f"p{i}")
        features.append(feature)
    assert layer.dataProvider().addFeatures(features)
    QgsProject.instance().addMapLayer(layer)
    layer.startEditing()                    # request_commit : une couche en édition

    registry = ToolRegistry()
    for module in plugin_mod.TOOL_MODULES:
        registry.register_module(module)
    policy = PermissionPolicy(confirm=confirm_mod.make_confirmer(None))
    dispatcher = Dispatcher(registry, policy=policy, audit=AuditLog(tmp_path / "audit"))

    def call(method, **params):
        raw = {"v": PROTOCOL_VERSION, "id": "1", "token": "t", "method": method,
               "params": params}
        return dispatcher.dispatch(decode_request(json.dumps(raw).encode()))

    params = {
        "request_commit": {"layer_id": layer.id(), "keep_editing": False},
        "delete_features": {"layer_id": layer.id(), "feature_ids": [1]},
        "delete_field": {"layer_id": layer.id(), "name": "nom"},
        "merge_features": {"layer_id": layer.id(), "feature_ids": [1, 2]},
        "save_project": {"path": str(tmp_path / "projet.qgz")},
        "execute_pyqgis": {"code": "pass", "steps": ["ne fait rien"],
                           "justification": "test de confirmation"},
    }
    try:
        yield call, params, layer, tmp_path
    finally:
        layer.rollBack()
        QgsProject.instance().removeMapLayer(layer.id())


def state(layer, tmp_path):
    return (layer.featureCount(), [f.name() for f in layer.fields()],
            sorted(f["nom"] for f in layer.getFeatures()),
            (tmp_path / "projet.qgz").exists())


def test_les_six_outils_destroy_ont_un_detail_provider():
    for name in TOOLS:
        assert name in confirm_mod.DETAIL_PROVIDERS, name


@pytest.mark.parametrize("tool", TOOLS)
def test_provider_sain_ouvre_la_confirmation_et_refus_donne_permission_denied(env, tool):
    call, params, layer, tmp_path = env
    before = state(layer, tmp_path)
    lines = confirm_mod.build_details(tool, params[tool])   # provider sain : pas d'erreur

    response = call(tool, **params[tool])

    assert not response.ok
    assert response.error["code"] == "PERMISSION_DENIED", response.error
    assert len(FakeBox.opened) == 1
    shown = FakeBox.opened[0]
    assert tool in shown["setText"][0]
    for line in lines[:confirm_mod.VISIBLE_DETAIL_LINES]:
        assert line in shown["setInformativeText"][0]
    assert state(layer, tmp_path) == before
    assert response.audit_id                                  # refus journalisé


@pytest.mark.parametrize("tool", TOOLS)
def test_provider_en_erreur_quelconque_n_empeche_pas_la_confirmation(env, tool, monkeypatch):
    call, params, layer, tmp_path = env
    before = state(layer, tmp_path)

    def broken(_params):
        raise RuntimeError("bug du détail")

    monkeypatch.setitem(confirm_mod.DETAIL_PROVIDERS, tool, broken)
    response = call(tool, **params[tool])

    assert len(FakeBox.opened) == 1                           # fenêtre ouverte quand même
    assert response.error["code"] == "PERMISSION_DENIED", response.error
    assert state(layer, tmp_path) == before


@pytest.mark.parametrize("tool", TOOLS)
def test_tool_error_du_provider_refuse_avant_la_fenetre(env, tool, monkeypatch):
    call, params, layer, tmp_path = env
    before = state(layer, tmp_path)

    def refuse(_params):
        raise ToolError(ErrorCode.INVALID_PARAMS, "appel invalide (test)")

    monkeypatch.setitem(confirm_mod.DETAIL_PROVIDERS, tool, refuse)
    response = call(tool, **params[tool])

    assert FakeBox.opened == []
    assert response.error["code"] == "INVALID_PARAMS", response.error
    assert state(layer, tmp_path) == before


@pytest.mark.parametrize("tool", ["delete_features", "delete_field", "merge_features"])
def test_couche_inconnue_refusee_avant_la_fenetre(env, tool):
    """Conséquence du correctif : le provider réel lève la ToolError de get_vector_layer."""
    call, params, _, _ = env
    response = call(tool, **{**params[tool], "layer_id": "inconnue_123"})
    assert FakeBox.opened == []
    assert not response.ok and response.error["code"] != "PERMISSION_DENIED", response.error
