"""Sélection des dossiers OBIA à purger (core/landcover_outputs.py), sans QGIS."""
import json
import os
import time
from pathlib import Path

import pytest

from cynogis.core.landcover_outputs import (
    DAY_SECONDS,
    OutputRun,
    children_first,
    describe,
    scan_runs,
    select_runs,
    usable_root,
)

NOW = time.time()


def _make(root: Path, name: str, manifest: str | None, *, age_days: float = 0,
          content: dict | None = None) -> Path:
    run = root / name
    run.mkdir(parents=True)
    (run / "data.tif").write_bytes(b"x" * 10)
    if manifest:
        (run / manifest).write_text(json.dumps(content or {"run_id": name}),
                                    encoding="utf-8")
        stamp = NOW - age_days * DAY_SECONDS
        os.utime(run / manifest, (stamp, stamp))
    return run


def _junction(link: Path, target: Path) -> None:
    try:
        import _winapi
        _winapi.CreateJunction(str(target), str(link))
    except (ImportError, OSError):
        try:
            link.symlink_to(target, target_is_directory=True)
        except OSError:
            pytest.skip("ni jonction ni lien symbolique possible ici")


@pytest.fixture
def root(tmp_path):
    obia = tmp_path / "mcp_outputs" / "obia"
    obia.mkdir(parents=True)
    return obia


def _select(root, sources=(), **criteria):
    criteria.setdefault("run_ids", None)
    criteria.setdefault("older_than_days", None)
    selected, refused = select_runs(scan_runs(root), list(sources), now=NOW, **criteria)
    return {run.run_id for run in selected}, dict(refused)


def test_scan_recognizes_four_kinds_and_incomplete(root):
    _make(root, "obia_a", "preparation.json")
    _make(root, "segmentation_b", "segmentation.json")
    _make(root, "features_c", "features.json")
    _make(root, "delineation_d", "delineation.json")
    _make(root, "obia_crash", None)                    # préfixe sans manifeste
    _make(root / "sous_dossier", "delineation_e", "delineation.json")
    (root / "notes").mkdir()                           # dossier étranger : pas un run
    kinds = {run.run_id: run.kind for run in scan_runs(root)}
    assert kinds == {"obia_a": "préparation", "segmentation_b": "segmentation",
                     "features_c": "caractéristiques", "delineation_d": "délimitation",
                     "obia_crash": None, "delineation_e": "délimitation"}


def test_no_criterion_is_refused(root):
    with pytest.raises(ValueError, match="aucune purge totale"):
        _select(root)


@pytest.mark.parametrize("run_id", ["../obia_a", "a/b", "a\\b", "C:\\x", "..", ""])
def test_bad_run_id_is_refused(root, run_id):
    with pytest.raises(ValueError):
        _select(root, run_ids=[run_id])


@pytest.mark.parametrize("days", [0, -1, True, 1.5])  # 0 : tout serait sélectionné
def test_bad_older_than_days_is_refused(root, days):
    with pytest.raises(ValueError):
        _select(root, older_than_days=days)


def test_unknown_run_id_is_reported(root):
    _make(root, "obia_a", "preparation.json")
    selected, refused = _select(root, run_ids=["obia_a", "obia_zz"])
    assert selected == {"obia_a"} and refused == {"obia_zz": "introuvable"}


def test_age_and_ids_combine_with_and(root):
    _make(root, "obia_old", "preparation.json", age_days=10)
    _make(root, "obia_new", "preparation.json", age_days=1)
    assert _select(root, older_than_days=5)[0] == {"obia_old"}
    assert _select(root, run_ids=["obia_new"], older_than_days=5)[0] == set()


def test_missing_manifest_is_refused(root):
    run = _make(root, "obia_crash", None)
    selected, refused = _select(root, run_ids=["obia_crash"])
    assert selected == set() and "manifeste OBIA absent" in refused[str(run)]


def test_layer_source_inside_is_refused(root):
    run = _make(root, "delineation_d", "delineation.json")
    sources = [("Unités OBIA", run / "delineation.gpkg")]
    selected, refused = _select(root, sources, run_ids=["delineation_d"])
    assert selected == set() and "Unités OBIA" in refused[str(run)]
    assert describe(scan_runs(root)[0], sources)["used_by_layers"] == ["Unités OBIA"]


def test_run_outside_root_is_refused(root, tmp_path):
    outside = _make(tmp_path / "ailleurs", "obia_x", "preparation.json")
    run = OutputRun(path=outside, root=root, kind="préparation", modified=0,
                    size_bytes=1, has_link=False)
    selected, refused = select_runs([run], [], run_ids=["obia_x"], older_than_days=None,
                                    now=NOW)
    assert selected == [] and "hors de la racine" in dict(refused)[str(outside)]


def test_junction_to_outside_run_is_never_listed(root, tmp_path):
    outside = _make(tmp_path / "ailleurs", "obia_x", "preparation.json")
    _junction(root / "obia_lien", outside)
    assert scan_runs(root) == []


def test_link_inside_run_is_refused(root, tmp_path):
    run = _make(root, "obia_a", "preparation.json")
    (tmp_path / "precieux").mkdir()
    _junction(run / "lien", tmp_path / "precieux")
    selected, refused = _select(root, run_ids=["obia_a"])
    assert selected == set() and "lien" in refused[str(run)]


def test_parent_referenced_by_kept_child_is_refused(root):
    prep = _make(root, "obia_a", "preparation.json")
    _make(root, "segmentation_b", "segmentation.json",
          content={"preparation": {"directory": str(prep)}})
    selected, refused = _select(root, run_ids=["obia_a"])
    assert selected == set() and refused[str(prep)] == "référencé par segmentation_b"
    assert _select(root, run_ids=["obia_a", "segmentation_b"])[0] == {
        "obia_a", "segmentation_b"}


def test_refused_child_keeps_its_parent(root):
    prep = _make(root, "obia_a", "preparation.json")
    seg = _make(root, "segmentation_b", "segmentation.json",
                content={"preparation": {"directory": str(prep)}})
    sources = [("Segments", seg / "segments.tif")]
    selected, refused = _select(root, sources, run_ids=["obia_a", "segmentation_b"])
    assert selected == set()
    assert refused[str(prep)] == "référencé par segmentation_b"


def test_describe_lists_what_the_ai_needs(root):
    _make(root, "obia_a", "preparation.json")
    info = describe(scan_runs(root)[0], [])
    assert set(info) == {"run_id", "type", "date", "size_mb", "manifest",
                         "used_by_layers", "purge_refusal", "path"}
    assert info["manifest"] is True and info["purge_refusal"] is None


def test_root_that_is_a_junction_is_ignored(tmp_path):
    target = tmp_path / "ailleurs"
    _make(target, "obia_x", "preparation.json")
    link = tmp_path / "obia"
    _junction(link, target)
    assert usable_root(link) is None
    assert usable_root(target) == target.resolve()
    assert usable_root(tmp_path / "absent") is None


def _chain(root):
    prep = _make(root, "obia_a", "preparation.json")
    seg = _make(root, "segmentation_b", "segmentation.json",
                content={"preparation": {"directory": str(prep)}})
    feat = _make(root, "features_c", "features.json", content={
        "input_directories": {"preparation": str(prep), "segmentation": str(seg)}})
    _make(root, "delineation_d", "delineation.json", content={
        "input_directories": {"preparation": str(prep), "segmentation": str(seg),
                              "features": str(feat)}})
    return prep, seg, feat


def test_full_chain_protects_every_parent(root):
    _, seg, feat = _chain(root)
    selected, refused = _select(root, run_ids=["features_c"])
    assert selected == set() and refused[str(feat)] == "référencé par delineation_d"
    selected, refused = _select(root, run_ids=["segmentation_b"])
    assert selected == set() and refused[str(seg)].startswith("référencé par ")
    everything = ["obia_a", "segmentation_b", "features_c", "delineation_d"]
    assert _select(root, run_ids=everything)[0] == set(everything)


def test_old_manifests_without_input_directories_have_no_parent(root):
    _make(root, "segmentation_b", "segmentation.json")            # ancien : pas de chemin
    _make(root, "features_c", "features.json", content={"inputs_sha256": {"x": "y"}})
    _make(root, "delineation_d", "delineation.json",
          content={"input_directories": ["pas", "un", "dict"]})   # malformé : ignoré
    assert all(run.parents == () for run in scan_runs(root))
    assert _select(root, run_ids=["segmentation_b", "features_c"])[0] == {
        "segmentation_b", "features_c"}


def test_children_first_deletes_children_before_parents(root):
    _chain(root)
    order = children_first(list(reversed(scan_runs(root))))
    assert [run.run_id for run, _ in order] == [
        "delineation_d", "features_c", "segmentation_b", "obia_a"]
    kids = {run.run_id: sorted(c.run_id for c in children) for run, children in order}
    assert kids == {"delineation_d": [], "features_c": ["delineation_d"],
                    "segmentation_b": ["delineation_d", "features_c"],
                    "obia_a": ["delineation_d", "features_c", "segmentation_b"]}
