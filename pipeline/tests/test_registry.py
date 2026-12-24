from __future__ import annotations

import pytest

from wgj import registry, schema
from wgj.sources import SOURCE_INFO


def test_registry_validates_against_its_schema() -> None:
    errors = list(schema.validator("countries.schema.json").iter_errors(registry.raw_registry()))
    assert errors == [], [schema.describe_error(e) for e in errors[:5]]


def test_registry_entries_are_usable() -> None:
    reg = registry.countries()
    assert "CHL" in reg and "$comment" not in reg
    for iso3, entry in reg.items():
        assert entry["source"] in SOURCE_INFO, iso3
        assert any(entry["m49_region"] in regions for regions in registry.CONTINENTS.values()), iso3


def test_continents_partition_the_registry() -> None:
    """Every entry belongs to exactly one continent, so --continent covers them all."""
    per_continent = [set(registry.resolve_targets(None, c)) for c in registry.CONTINENTS]
    assert sum(len(s) for s in per_continent) == len(registry.countries())
    assert set().union(*per_continent) == set(registry.countries())


def test_resolve_targets() -> None:
    assert "CHL" in registry.resolve_targets(None, "americas")
    assert registry.resolve_targets(["chl", "USA"], None) == ["CHL", "USA"]
    with pytest.raises(SystemExit, match="not both"):
        registry.resolve_targets(["CHL"], "americas")
    with pytest.raises(SystemExit, match="not both"):
        registry.resolve_targets([], None)
    with pytest.raises(SystemExit, match=r"not in countries\.json"):
        registry.resolve_targets(["XXX"], None)


def test_corrections_are_keyed_by_upstream_id() -> None:
    fixes = registry.shapeiso_fixes()
    assert fixes["USA"]["ADM1"]["66186276B38006515706420"] == "US-SD"
    assert fixes["BLZ"]["ADM2"] == {"*": ""}
    overrides = registry.id_overrides()
    assert set(overrides) == {"BRA", "CHN", "CMR", "EGY", "NPL"}
    assert overrides["EGY"] == {"ADM2": {"37247803B47370411243252": "suhag-3"}}
    assert overrides["BRA"]["ADM2"]["56859067B6462044474109"] == "BR-PB.quixaba-2"
    parents = registry.parent_fixes()
    count = {(c, level): len(units) for c, ls in parents.items() for level, units in ls.items()}
    assert count == {
        ("AFG", "ADM2"): 6,
        ("ARG", "ADM2"): 39,
        ("BEL", "ADM4"): 3,
        ("BGD", "ADM3"): 1,
        ("BRA", "ADM2"): 61,
        ("BTN", "ADM2"): 16,
        ("CHN", "ADM2"): 49,
        ("CMR", "ADM2"): 1,
        ("DOM", "ADM2"): 1,
        ("FJI", "ADM2"): 1,
        ("FSM", "ADM2"): 1,
        ("IRQ", "ADM2"): 4,
        ("KOR", "ADM2"): 14,
        ("SLB", "ADM2"): 4,
        ("VNM", "ADM2"): 23,
    }
    assert parents["BRA"]["ADM2"]["56859067B80116249125616"] == "BR-SP"
    names = registry.name_fixes()
    assert names["CHN"]["ADM2"]["17275852B34966799109471"] == "Macao"
    assert names["NPL"]["ADM2"]["79688334B4946100078623"] == "Siraha"
    assert set(registry.split_units()["BOL"]["ADM2"]["80513517B48061932483413"]) == {
        "BO-B",
        "BO-C",
        "BO-O",
        "BO-T",
    }
    assert set(registry.merge_units()) == {"BOL"}
    drawn = registry.adm1_from_units()
    assert {c: len(names) for c, names in drawn.items()} == {
        "AFG": 34,
        "ARG": 24,
        "BEL": 3,
        "BEN": 12,
        "BGD": 8,
        "BRA": 27,
        "BTN": 20,
        "CHN": 34,
        "DNK": 5,
        "DOM": 32,
        "ECU": 24,
        "IRQ": 18,
        "KOR": 17,
        "PER": 26,
        "SLB": 10,
        "VNM": 64,
    }
    assert all(name == name.strip() for units in drawn.values() for name in units.values())
    assert drawn["BRA"]["BR-RJ"] == "Rio de Janeiro" and drawn["VNM"]["con-ao"] == "Côn Đảo"
    assert drawn["KOR"]["KR-29"] == "Gwangju" and drawn["IRQ"]["IQ-BG"] == "Baghdad"
    provinces = drawn["ARG"]
    assert provinces["AR-E"] == "Entre Ríos" and provinces["AR-F"] == "La Rioja"
