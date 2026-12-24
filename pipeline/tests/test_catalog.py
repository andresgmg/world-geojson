from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from wgj import catalog
from wgj.levels import LABELS
from wgj.text import group_slug, human_bytes


@pytest.mark.parametrize(
    ("n", "expected"),
    [(None, "—"), (0, "0 B"), (846, "846 B"), (4_814_221, "4.6 MB"), (14_854_660, "14.2 MB")],
)
def test_human_bytes(n: int | None, expected: str) -> None:
    assert human_bytes(n) == expected


def test_group_slug() -> None:
    assert group_slug("South America") == "south-america"
    assert group_slug("Latin America / Caribbean") == "latin-america---caribbean"


def test_every_level_in_the_data_has_a_label(real_data: Path) -> None:
    levels: set[str] = set()
    for mpath in real_data.glob("*/*/manifest.json"):
        for ds in json.loads(mpath.read_text("utf-8")).get("datasets", []):
            levels.add(ds["level"])
    assert levels <= set(LABELS), levels - set(LABELS)


def test_generate_copies_previews_and_refreshes_changed_ones(abw: Path, tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    catalog.generate(docs, "https://cdn.example", "https://raw.example")

    pages = sorted(p.relative_to(docs).as_posix() for p in docs.rglob("*.md"))
    assert pages == [
        "catalog/SUMMARY.md",
        "catalog/earth/caribbean/abw.es.md",
        "catalog/earth/caribbean/abw.md",
        "catalog/earth/caribbean/brb.es.md",
        "catalog/earth/caribbean/brb.md",
        "catalog/earth/caribbean/dom.es.md",
        "catalog/earth/caribbean/dom.md",
        "catalog/index.es.md",
        "catalog/index.md",
    ]
    asset = docs / "catalog" / "earth" / "caribbean" / "abw" / "ADM0.preview.geojson"
    src = abw / "preview" / "ABW_ADM0.preview.geojson"
    assert asset.read_bytes() == src.read_bytes()

    # Same length, different bytes: must be re-copied (it used to compare sizes).
    stale = bytearray(src.read_bytes())
    stale[0:1] = b"X" if stale[:1] != b"X" else b"Y"
    asset.write_bytes(bytes(stale))
    catalog.generate(docs, "https://cdn.example", "https://raw.example")
    assert asset.read_bytes() == src.read_bytes()
    assert catalog.generate(docs, "https://cdn.example", "https://raw.example") == 0

    dom_page = (docs / "catalog" / "earth" / "caribbean" / "dom.md").read_text("utf-8")
    assert "No preview available" in dom_page  # the reduced fixture has no ADM2 preview
    assert "wgj previews" in dom_page


def test_country_pages_have_their_own_title_and_working_maps(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    catalog.generate(docs, "https://cdn.example", "https://raw.example")
    folder = docs / "catalog" / "earth" / "caribbean"

    en = (folder / "dom.md").read_text("utf-8")
    es = (folder / "dom.es.md").read_text("utf-8")
    assert 'title: "Dominican Republic GeoJSON: provinces and municipalities"' in en
    assert 'title: "GeoJSON de República Dominicana: provincias y municipios"' in es
    assert "\n# GeoJSON de República Dominicana\n" in es
    assert "Fuente y licencia" in es and "Source and licence" not in es

    # The preview is published once, next to the English page. MkDocs serves
    # the Spanish one from es/catalog/earth/caribbean/dom/.
    assert 'data-src="ADM0.preview.geojson"' in en
    src = es.split('data-src="', 1)[1].split('"', 1)[0]
    page = docs / "es" / "catalog" / "earth" / "caribbean" / "dom"
    assert Path(os.path.normpath(page / src)).is_file()


def _ld(page: Path) -> dict:
    text = page.read_text("utf-8").split('<script type="application/ld+json">')[1]
    return json.loads(text.split("</script>")[0])


def test_country_pages_carry_dataset_markup(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    catalog.generate(docs, "", "https://raw.example", "https://site.example/")
    folder = docs / "catalog" / "earth" / "caribbean"
    en, es = _ld(folder / "dom.md"), _ld(folder / "dom.es.md")
    assert en["@type"] == "Dataset"
    assert en["name"] == "Dominican Republic GeoJSON: provinces and municipalities"
    assert en["url"] == es["sameAs"] == "https://site.example/catalog/earth/caribbean/dom/"
    assert es["url"] == "https://site.example/es/catalog/earth/caribbean/dom/"
    assert es["name"] == "GeoJSON de República Dominicana: provincias y municipios"
    # Google asks for 50 to 5,000 characters, even for a territory with one level.
    for page in folder.glob("*.md"):
        assert 50 <= len(_ld(page)["description"]) <= 5000
    south, west, north, east = map(float, en["spatialCoverage"]["geo"]["box"].split())
    assert 17 < south < north < 20 and -73 < west < east < -68
    files = [d["contentUrl"].rsplit("/", 1)[1] for d in en["distribution"]]
    assert files == ["DOM_ADM0.geojson", "DOM_ADM1.geojson", "DO-01.geojson", "DO-02.geojson"]
    assert all(d["license"] in en["license"] for d in en["distribution"])


def test_dataset_markup_leaves_out_a_box_across_the_antimeridian() -> None:
    manifest = {
        "body": "earth",
        "iso_a3": "FJI",
        "name": {"en": "Fiji", "es": "Fiyi"},
        "datasets": [
            {"level": "ADM0", "path": "x</y.geojson", "bbox": [-180.0, -21.7, 180.0, -12]}
        ],
    }
    text = catalog.structured_data(manifest, "earth/melanesia/fji", "https://site.example/", "r")
    assert text.count("</") == 1 and text.count("\n") == 1
    data = json.loads(text.split(">", 1)[1].rsplit("</", 1)[0])
    assert data["spatialCoverage"] == {"@type": "Place", "name": "Fiji"}
    assert data["distribution"][0]["contentUrl"] == "r/x</y.geojson"


def test_nav_lists_countries_under_their_region(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    catalog.generate(docs, "", "")
    assert (docs / "catalog" / "SUMMARY.md").read_text("utf-8").splitlines() == [
        "- [Catalog](index.md)",
        "- Earth",
        "    - Caribbean",
        "        - [Aruba](earth/caribbean/abw.md)",
        "        - [Barbados](earth/caribbean/brb.md)",
        "        - [Dominican Republic](earth/caribbean/dom.md)",
    ]
    labels = catalog.nav_translations()
    assert labels["Dominican Republic"] == "República Dominicana"
    assert labels["Caribbean"] == "Caribe" and labels["Earth"] == "Tierra"


def test_publish_schemas_copies_and_prunes(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    n = catalog.publish_schemas(docs)
    names = sorted(p.name for p in (docs / "schemas").glob("*.json"))
    assert n == len(names) >= 5 and "manifest.schema.json" in names
    (docs / "schemas" / "old.json").write_text("{}", "utf-8")
    assert catalog.publish_schemas(docs) == 1
    assert catalog.publish_schemas(docs) == 0
