import hashlib

import pytest

from cynogis import __version__
from cynogis.core import landcover_trace as trace


def test_fingerprint_sha256_then_size_mtime_above_limit(tmp_path):
    path = tmp_path / "ortho.tif"
    path.write_bytes(b"abc" * 1000)
    full = trace.ortho_fingerprint(path)
    assert full["method"] == "sha256" and full["size_bytes"] == 3000
    assert full["sha256"] == hashlib.sha256(b"abc" * 1000).hexdigest()
    light = trace.ortho_fingerprint(path, max_bytes=100)
    assert light["method"] == "size_mtime" and "sha256" not in light
    assert light["mtime_utc"] == full["mtime_utc"]


@pytest.mark.parametrize("value, expected", [(None, None), ("  ", None), ("2022", "2022"),
                                             ("2022-06-30", "2022-06-30")])
def test_acquisition_date_accepted(value, expected):
    assert trace.parse_acquisition_date(value) == expected


@pytest.mark.parametrize("value", ["22", "2022-6-30", "30/06/2022", "2022-02-30",
                                   "2999", "2999-01-01", "abcd"])
def test_acquisition_date_refused(value):
    with pytest.raises(ValueError, match="acquisition_date"):
        trace.parse_acquisition_date(value)


def test_traceability_and_provenance():
    block = trace.traceability({"method": "sha256"}, "BD ORTHO", "2022-06-30")
    assert block["plugin_version"] == __version__
    assert trace.unit_provenance("OBIA règles x v3", "2022-06-30").endswith("millésime 2022")
    assert trace.unit_provenance("OBIA règles x v3", None).endswith("millésime inconnu")
    assert set(trace.library_versions()) == {"numpy", "scipy"}
