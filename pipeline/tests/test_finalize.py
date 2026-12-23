from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

import pytest

from wgj import finalize as fz
from wgj.geojson_io import bbox_of, serialise
from wgj.registry import parent_fixes

ID_RE = re.compile(r"^[A-Z]{3}:(ADM[0-5]|QUAD):\S+$")


def test_apply_fixes() -> None:
    p = {"shapeISO": "52423323B51867153498623", "src_shape_id": "52423323B51867153498623"}
    fz.apply_fixes(p, {})
    assert p["shapeISO"] == "", "an opaque upstream id is not a code"
    p = {"shapeISO": "SU-SD", "src_shape_id": "X1"}
    fz.apply_fixes(p, {"X1": "US-SD"})
    assert p["shapeISO"] == "US-SD"
    p = {"shapeISO": "BZ-BZ", "src_shape_id": "X2"}
    fz.apply_fixes(p, {"*": ""})
    assert p["shapeISO"] == ""


def _feat(name: str, iso: str = "", src: str | None = None) -> dict:
    props = {"shapeName": name, "shapeISO": iso, "shapeGroup": "XXX", "shapeType": "ADM2"}
    if src:
        props["src_shape_id"] = src
    return {"properties": props, "geometry": {"type": "Polygon", "coordinates": []}}


def test_assign_keys_prefers_real_unique_codes_then_names() -> None:
    feats = [
        _feat("Alpha", "XX-A", "1"),
        _feat("Beta", "XX-B", "2"),
        _feat("Gamma", "", "3"),
        _feat("Delta", "XX-D", "4"),
        _feat("Delta Two", "XX-D", "5"),  # duplicated code -> name key
    ]
    adm1_of = {"1": "XX-1", "2": "XX-1", "3": "XX-2", "4": "XX-2", "5": "XX-2"}
    keys, warnings = fz.assign_keys("XXX", "ADM2", feats, adm1_of, {})
    assert keys == {
        "1": "XX-A",
        "2": "XX-B",
        "3": "XX-2.gamma",
        "4": "XX-2.delta",
        "5": "XX-2.delta-two",
    }
    assert any("not unique" in w for w in warnings)


def test_assign_keys_disambiguates_name_collisions_deterministically() -> None:
    feats = [_feat("Toledo", "", "b"), _feat("Toledo", "", "a"), _feat("Toledo", "", "c")]
    keys, warnings = fz.assign_keys("COL", "ADM2", feats, None, {})
    assert keys == {"a": "toledo", "b": "toledo-2", "c": "toledo-3"}
    assert any("share the key" in w for w in warnings)


def test_assign_keys_honours_overrides_and_rejects_collisions() -> None:
    feats = [_feat("One", "", "1"), _feat("Two", "", "2")]
    keys, _ = fz.assign_keys("XXX", "ADM1", feats, None, {"2": "custom"})
    assert keys["2"] == "custom"
    with pytest.raises(SystemExit, match="collide"):
        fz.assign_keys("XXX", "ADM1", feats, None, {"2": "one"})


def _ids_and_parents(d: Path) -> tuple[dict[str, set[str]], list[tuple[str, str]]]:
    ids: dict[str, set[str]] = {}
    parents: list[tuple[str, str]] = []
    for p in d.rglob("*.geojson"):
        if "preview" in p.parts:
            continue
        for f in json.loads(p.read_text("utf-8"))["features"]:
            ids.setdefault(f["id"].split(":")[1], set()).add(f["id"])
            if "parentID" in f["properties"]:
                parents.append((f["id"], f["properties"]["parentID"]))
    return ids, parents


@pytest.mark.parametrize("code", ["ABW", "BRB", "DOM"])
def test_finalize_is_idempotent_and_consistent(code: str, data_copy: Path) -> None:
    d = data_copy / "earth" / code
    c = fz.Country(d)
    c.finalize()
    assert c.stale() == [], "committed fixtures must already be finalized"

    ids, parents = _ids_and_parents(d)
    for level, level_ids in ids.items():
        assert all(ID_RE.match(i) for i in level_ids), level
    for child, parent in parents:
        assert parent in ids[parent.split(":")[1]], (child, parent)
    for p in d.rglob("*.geojson"):
        if "preview" in p.parts:
            continue
        data = json.loads(p.read_text("utf-8"))
        assert data["bbox"] == bbox_of(data["features"]), p.name
        assert p.read_bytes() == serialise(data["features"]), "not canonical"


def test_split_level_hierarchy(dom: Path) -> None:
    adm1 = {f["id"] for f in json.loads((dom / "DOM_ADM1.geojson").read_text("utf-8"))["features"]}
    for part in (dom / "ADM2").glob("*.geojson"):
        for f in json.loads(part.read_text("utf-8"))["features"]:
            p = f["properties"]
            assert p["adm1ISO"] == part.stem
            assert p["parentISO"] == part.stem
            assert p["parentID"] == f"DOM:ADM1:{part.stem}" and p["parentID"] in adm1
            assert p["shapeISO"] == "", "geoBoundaries municipal codes are opaque -> cleared"
            assert list(p)[:7] == [
                "shapeName",
                "shapeISO",
                "shapeGroup",
                "shapeType",
                "adm1ISO",
                "parentISO",
                "parentID",
            ]
    for f in json.loads((dom / "DOM_ADM1.geojson").read_text("utf-8"))["features"]:
        assert "adm1ISO" not in f["properties"]
        assert f["properties"]["parentID"] == "DOM:ADM0:DOM"


def test_check_mode_reports_stale_files(data_copy: Path) -> None:
    d = data_copy / "earth" / "ABW"
    path = d / "ABW_ADM0.geojson"
    path.write_text(json.dumps(json.loads(path.read_text("utf-8")), indent=2), "utf-8")
    assert fz.main(["--check", str(d)]) == 1
    assert fz.main([str(d)]) == 0
    assert fz.main(["--check", str(d)]) == 0


def test_shapeiso_correction_flows_into_ids_and_parts(data_copy: Path) -> None:
    """A corrected ADM1 code becomes the key, and the id of the unit."""
    d = data_copy / "earth" / "BRB"
    fixes = {"BRB": {"ADM1": {"*": ""}}}  # pretend Barbados' codes were opaque
    c = fz.Country(d)
    c.fixes = fixes["BRB"]
    c.finalize()
    c.write()
    ids = [f["id"] for f in json.loads((d / "BRB_ADM1.geojson").read_text("utf-8"))["features"]]
    assert all(":" in i and i.split(":")[2] == i.split(":")[2].lower() for i in ids), ids
    shutil.rmtree(d)


def test_cleared_adm1_code_falls_back_to_the_name_for_the_join(tmp_path: Path) -> None:
    """Gambia: two local government areas share each ISO region code, so the
    fixes clear them; the municipal join must still find a key for them."""
    from wgj.sources.geoboundaries import apply_shapeiso_fixes

    def feat(name: str, code: str, src: str) -> dict:
        props = {"shapeName": name, "shapeISO": code, "src_shape_id": src}
        return {"type": "Feature", "properties": props, "geometry": None}

    path = tmp_path / "GMB_ADM1.geojson"
    data = {
        "type": "FeatureCollection",
        "features": [
            feat("Brikama", "GM-W", "31243875B88426941804625"),
            feat("Banjul", "GM-B", "31243875B86288540800273"),
        ],
    }
    path.write_text(json.dumps(data), "utf-8")
    assert apply_shapeiso_fixes(path, "GMB", "ADM1") == 1
    codes = [f["properties"]["shapeISO"] for f in json.loads(path.read_text("utf-8"))["features"]]
    assert codes == ["brikama", "GM-B"]


def test_name_fixes_fill_a_missing_name(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    d = tmp_path / "XXX"
    d.mkdir()
    feats = [
        {
            "properties": {
                "shapeName": None,
                "shapeISO": "",
                "shapeGroup": "XXX",
                "shapeType": "ADM1",
                "src_shape_id": "S1",
            },
            "geometry": {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 0]]]},
        }
    ]
    feats[0]["id"] = "XXX:ADM1:x"
    (d / "XXX_ADM1.geojson").write_bytes(serialise(feats))
    monkeypatch.setattr(fz, "name_fixes", lambda: {"XXX": {"ADM1": {"S1": "Somewhere"}}})
    monkeypatch.setattr(fz, "countries", lambda: {"XXX": {}})
    c = fz.Country(d)
    c.finalize()
    out = json.loads(next(iter(c.outputs.values())))
    assert out["features"][0]["properties"]["shapeName"] == "Somewhere"
    assert out["features"][0]["id"] == "XXX:ADM1:somewhere"


def test_parent_fix_moves_a_feature_to_its_real_parent(data_copy: Path) -> None:
    """The spatial join can file a border unit under a neighbour; the table wins."""
    dom = data_copy / "earth" / "DOM"
    dest, src = sorted((dom / "ADM2").glob("*.geojson"))  # one unit; many
    feature = json.loads(src.read_text("utf-8"))["features"][0]
    uid = feature["properties"]["src_shape_id"]
    total = sum(len(json.loads(p.read_text("utf-8"))["features"]) for p in (src, dest))

    def fixed() -> fz.Country:
        c = fz.Country(dom)
        c.parents = {"ADM2": {uid: dest.stem}}
        c.finalize()
        return c

    c = fixed()
    assert {src, dest} <= set(c.stale())
    c.write()
    assert fixed().stale() == [], "applying the table twice changes nothing"

    after = {p: json.loads(p.read_text("utf-8"))["features"] for p in (src, dest)}
    assert sum(map(len, after.values())) == total
    assert all(f["properties"]["src_shape_id"] != uid for f in after[src])
    moved = next(f for f in after[dest] if f["properties"]["src_shape_id"] == uid)
    assert moved["id"].startswith(f"DOM:ADM2:{dest.stem}.")
    assert moved["properties"]["adm1ISO"] == moved["properties"]["parentISO"] == dest.stem
    assert moved["properties"]["parentID"] == f"DOM:ADM1:{dest.stem}"
    assert moved["geometry"] == feature["geometry"]


def test_parent_fixes_empty_the_unassigned_part(data_copy: Path) -> None:
    dom = data_copy / "earth" / "DOM"
    part, *_ = sorted((dom / "ADM2").glob("*.geojson"))
    key, loose = part.stem, part.with_name("unassigned.geojson")
    part.rename(loose)
    uids = [
        f["properties"]["src_shape_id"] for f in json.loads(loose.read_text("utf-8"))["features"]
    ]
    c = fz.Country(dom)
    c.parents = {"ADM2": dict.fromkeys(uids, key)}
    c.finalize()
    assert loose in c.stale() and part in c.stale()
    c.write()
    assert part.exists() and not loose.exists()
    assert c.stale() == []


def test_parent_fixes_name_real_features_and_parents(real_data: Path) -> None:
    """Every entry of the committed table matches the committed data."""
    for iso3, levels in parent_fixes().items():
        country = real_data / "earth" / iso3
        if not (country / f"{iso3}_ADM1.geojson").exists():
            pytest.skip(f"{iso3} is not in this checkout")
        adm1 = json.loads((country / f"{iso3}_ADM1.geojson").read_text("utf-8"))["features"]
        keys = {f["id"].split(":", 2)[2] for f in adm1}
        for level, parents in levels.items():
            assert set(parents.values()) <= keys
            if not (country / level).is_dir():  # an intermediate level: one file, no parts
                feats = json.loads((country / f"{iso3}_{level}.geojson").read_text("utf-8"))
                of = {
                    f["properties"]["src_shape_id"]: f["properties"]["adm1ISO"]
                    for f in feats["features"]
                }
                assert {uid: of[uid] for uid in parents} == parents, iso3
                continue
            for key in set(parents.values()):
                part = json.loads((country / level / f"{key}.geojson").read_text("utf-8"))
                here = {f["properties"]["src_shape_id"] for f in part["features"]}
                assert {uid for uid, k in parents.items() if k == key} <= here, (iso3, key)


def _square(x: float, y: float) -> list:
    return [[[x, y], [x + 1, y], [x + 1, y + 1], [x, y + 1], [x, y]]]


def _merged() -> dict:
    f = _feat("Cercado", "", "S1")
    f["geometry"] = {"type": "MultiPolygon", "coordinates": [_square(0, 0), _square(5, 5)]}
    return f


def test_split_merged_cuts_a_feature_into_one_per_parent() -> None:
    units = {"S1": {"XX-A": [5.5, 5.5], "XX-B": [0.5, 0.5]}}
    other = _feat("Other", "", "S2")
    out = fz.split_merged([_merged(), other], units)
    assert [f["properties"]["src_shape_id"] for f in out] == ["S1.XX-A", "S1.XX-B", "S2"]
    assert [f["geometry"]["coordinates"] for f in out[:2]] == [_square(5, 5), _square(0, 0)]
    assert all(f["properties"]["shapeName"] == "Cercado" for f in out[:2])
    assert out[2] is other
    assert fz.split_merged(out, units) == out, "a second run finds nothing to cut"


@pytest.mark.parametrize(
    ("points", "message"),
    [
        ({"XX-A": [5.5, 5.5]}, "holds 0 of"),
        ({"XX-A": [5.2, 5.2], "XX-B": [5.5, 5.5], "XX-C": [0.5, 0.5]}, "holds 2 of"),
        ({"XX-A": [5.5, 5.5], "XX-B": [0.5, 0.5], "XX-C": [9, 9]}, "no polygon for XX-C"),
    ],
)
def test_split_merged_refuses_to_guess(points: dict, message: str) -> None:
    with pytest.raises(SystemExit, match=message):
        fz.split_merged([_merged()], {"S1": points})


def test_split_units_get_their_parent_and_id(data_copy: Path) -> None:
    """The pieces carry the parent the table names, in an unsplit level too."""
    dom = data_copy / "earth" / "DOM"
    parts = sorted((dom / "ADM2").glob("*.geojson"))
    keys = [p.stem for p in parts]
    feature = json.loads(parts[0].read_text("utf-8"))["features"][0]
    feature["geometry"] = _merged()["geometry"]
    feature["properties"]["shapeName"] = "Cercado"
    uid = feature["properties"]["src_shape_id"]
    shutil.rmtree(dom / "ADM2")
    (dom / "DOM_ADM2.geojson").write_bytes(serialise([feature]))

    def country() -> fz.Country:
        c = fz.Country(dom)
        c.parents = {}
        c.merged = {"ADM2": {uid: {keys[0]: [0.5, 0.5], keys[1]: [5.5, 5.5]}}}
        c.finalize()
        return c

    country().write()
    out = json.loads((dom / "DOM_ADM2.geojson").read_text("utf-8"))["features"]
    assert {f["id"]: f["properties"]["parentID"] for f in out} == {
        f"DOM:ADM2:{k}.cercado": f"DOM:ADM1:{k}" for k in keys
    }
    assert country().stale() == []
