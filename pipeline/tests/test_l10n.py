from __future__ import annotations

import json
from pathlib import Path

from wgj import l10n, registry

REPO = Path(__file__).resolve().parents[2]


def manifests() -> list[dict]:
    # CI's sparse checkout keeps every manifest, so this never skips.
    return [json.loads(p.read_text("utf-8")) for p in REPO.glob("data/*/*/manifest.json")]


def test_both_languages_have_the_same_strings() -> None:
    for table in (l10n.TEXT, l10n.LEVELS, l10n.BODIES, l10n.CONTINENTS):
        assert set(table["en"]) == set(table["es"])
    regions = set().union(*registry.CONTINENTS.values())
    assert set(l10n.REGIONS_ES) == regions


def test_every_level_term_has_a_plural() -> None:
    plurals = registry.term_plurals()
    for iso3, entry in registry.countries().items():
        terms = [v for k, v in entry.items() if k.endswith("_term")]
        terms += (entry.get("intermediate_levels") or {}).values()
        for term in terms:
            for lang in l10n.LANGS:
                assert term[lang] in plurals[lang], (iso3, term[lang])


def test_every_note_has_an_up_to_date_translation() -> None:
    translated = registry.notes_es()
    noted = {m["iso_a3"]: m["notes"] for m in manifests() if m.get("notes")}
    assert noted
    stale = [k for k, text in noted.items() if translated.get(k, {}).get("en") != text]
    assert not stale, f"update pipeline/src/wgj/tables/notes_es.json for {stale}"
    assert set(translated) == set(noted)


def test_a_stale_translation_falls_back_to_english() -> None:
    manifest = {"iso_a3": "ALA", "notes": "Something new."}
    assert l10n.note(manifest, "es") == "Something new."
    manifest["notes"] = registry.notes_es()["ALA"]["en"]
    assert l10n.note(manifest, "es") == registry.notes_es()["ALA"]["es"]
    assert l10n.note(manifest, "en") == manifest["notes"]


def test_titles_are_unique() -> None:
    for lang in l10n.LANGS:
        titles = [l10n.title(m, lang) for m in manifests()]
        assert len(titles) == len(set(titles))


def test_chile() -> None:
    chile = next(m for m in manifests() if m["iso_a3"] == "CHL")
    assert l10n.title(chile, "en") == "Chile GeoJSON: regions, provinces and communes"
    assert l10n.title(chile, "es") == "GeoJSON de Chile: regiones, provincias y comunas"
    assert l10n.levels_summary(chile, "es") == (
        "contorno (ADM0), 16 regiones (ADM1), 56 provincias (ADM2) y 345 comunas (ADM3)"
    )
    assert l10n.level_heading("CHL", "ADM3", "es") == "ADM3 — Comunas (divisiones de tercer nivel)"


def test_numbers() -> None:
    assert (l10n.number(5570, "en"), l10n.number(5570, "es")) == ("5,570", "5.570")
    assert (l10n.size(4_814_221, "en"), l10n.size(4_814_221, "es")) == ("4.6 MB", "4,6 MB")
