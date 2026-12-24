"""merge_units.json and adm1_from_units.json, applied by `wgj build` and `--repair`."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from wgj import paths
from wgj.sources import geoboundaries as gb

pytestmark = pytest.mark.mapshaper


@pytest.fixture(autouse=True)
def _needs_mapshaper() -> None:
    if shutil.which("node") is None or not (paths.REPO / "node_modules" / "mapshaper").exists():
        pytest.skip("node + mapshaper not installed (npm ci)")


def _unit(name: str, src: str, x: float) -> dict:
    ring = [[x, 0], [x, 1], [x + 1, 1], [x + 1, 0], [x, 0]]
    return {
        "type": "Feature",
        "properties": {"shapeName": name, "shapeISO": "", "src_shape_id": src},
        "geometry": {"type": "Polygon", "coordinates": [ring]},
    }


def _write(path: Path, features: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"type": "FeatureCollection", "features": features}), "utf-8")


def _read(path: Path) -> list[dict]:
    return json.loads(path.read_text("utf-8"))["features"]


def _span(f: dict) -> tuple[float, float]:
    assert f["geometry"]["type"] == "Polygon", "the shared border must be gone"
    xs = [x for x, _ in f["geometry"]["coordinates"][0]]
    return min(xs), max(xs)


def test_merge_pieces(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(gb, "merge_units", lambda: {"XXX": {"ADM2": {"S2": ["S1"]}}})
    path = tmp_path / "XXX_ADM2.geojson"
    other = _unit("Other", "S3", 2)
    _write(path, [_unit("Villarroe", "S1", 0), _unit("Villarroel", "S2", 1), other])
    assert gb.merge_pieces(path, "XXX", "ADM2") == 1
    kept, untouched = _read(path)
    assert kept["properties"]["shapeName"] == "Villarroel"
    assert _span(kept) == (0, 2)
    assert untouched == other
    before = path.read_bytes()
    assert gb.merge_pieces(path, "XXX", "ADM2") == 0
    assert path.read_bytes() == before


def test_repair_draws_adm1_from_the_municipal_tier(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("WGJ_DATA", str(tmp_path))
    entry = {"municipal_level": "ADM2"}
    names = {"XX-A": "Alpha", "XX-B": "Beta"}
    monkeypatch.setattr(gb, "adm1_from_units", lambda: {"XXX": names})
    # S2 is still in Alpha's part; the table already says it is Beta's.
    monkeypatch.setattr(gb, "parent_fixes", lambda: {"XXX": {"ADM2": {"S2": "XX-B"}}})
    d = tmp_path / "earth" / "XXX"
    _write(d / "ADM2" / "XX-A.geojson", [_unit("One", "S1", 0), _unit("Two", "S2", 1)])
    _write(d / "ADM2" / "XX-B.geojson", [_unit("Three", "S3", 2)])
    _write(d / "XXX_ADM1.geojson", [_unit("Wrong", "S9", 7)])
    manifest = {
        "source": {"license": "mixed", "licenses": ["CC-BY-2.5", "CC-BY-4.0"]},
        "datasets": [
            {"level": "ADM1", "license": "CC-BY-2.5", "src_provider": "Old"},
            {"level": "ADM2", "license": "CC-BY-4.0", "src_provider": "New", "src_year": "2020"},
        ],
    }
    (d / "manifest.json").write_text(json.dumps(manifest), "utf-8")

    gb.repair("XXX", entry)
    alpha, beta = _read(d / "XXX_ADM1.geojson")
    assert alpha["properties"] == {
        "shapeName": "Alpha",
        "shapeISO": "XX-A",
        "shapeGroup": "XXX",
        "shapeType": "ADM1",
    }
    assert (_span(alpha), _span(beta)) == ((0, 1), (1, 3))
    out = json.loads((d / "manifest.json").read_text("utf-8"))
    assert out["source"] == {"license": "CC-BY-4.0"}
    assert out["datasets"][0] == {
        "level": "ADM1",
        "license": "CC-BY-4.0",
        "src_provider": "New",
        "src_year": "2020",
    }

    names["XX-C"] = "Gamma"
    with pytest.raises(SystemExit, match="disagree about XX-C"):
        gb.redraw_adm1("XXX", entry)


def test_adm1_from_an_intermediate_level(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Peru has no municipal tier; a unit without a parent is in no ADM1."""
    monkeypatch.setenv("WGJ_DATA", str(tmp_path))
    names = {"XX-A": "Alpha", "isla": "Isla"}
    monkeypatch.setattr(gb, "adm1_from_units", lambda: {"XXX": names})
    monkeypatch.setattr(gb, "parent_fixes", lambda: {"XXX": {"ADM2": {"S2": "XX-A"}}})
    d = tmp_path / "earth" / "XXX"
    units = [_unit("One", "S1", 0), _unit("Two", "S2", 1), _unit("Three", "S3", 5)]
    units.append(_unit("Disputed", "S4", 9))
    for f, adm1 in zip(units, ("XX-A", "XX-B", "isla", "unassigned"), strict=True):
        f["properties"]["adm1ISO"] = adm1
    _write(d / "XXX_ADM2.geojson", units)
    entry = {"municipal_level": "ADM3", "intermediate_levels": {"ADM2": {"en": "Province"}}}
    assert gb.redraw_adm1("XXX", entry) == 2
    alpha, isla = _read(d / "XXX_ADM1.geojson")
    assert (_span(alpha), _span(isla)) == ((0, 2), (5, 6))
    assert (alpha["properties"]["shapeISO"], isla["properties"]["shapeISO"]) == ("XX-A", "")
