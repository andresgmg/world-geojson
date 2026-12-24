"""The words of the generated pages, in English and Spanish.

wgj.catalog and wgj.readme build their Markdown from the manifests and take
every sentence from here, so the two languages cannot drift apart in
structure. The local names of the levels ("Region", "Comuna") come from
tables/countries.json; their plurals from tables/term_plurals.json; the
Spanish text of the manifests' notes from tables/notes_es.json.

Standard library only: the docs build imports this without installing wgj.
"""

from __future__ import annotations

from functools import cache
from typing import Any

from wgj import registry
from wgj.levels import LABELS
from wgj.text import human_bytes

LANGS = ("en", "es")

BODIES = {
    "en": {"earth": "Earth", "moon": "Moon", "mars": "Mars"},
    "es": {"earth": "Tierra", "moon": "Luna", "mars": "Marte"},
}

CONTINENTS = {
    "en": {
        "americas": "Americas",
        "europe": "Europe",
        "africa": "Africa",
        "asia": "Asia",
        "oceania": "Oceania",
    },
    "es": {
        "americas": "América",
        "europe": "Europa",
        "africa": "África",
        "asia": "Asia",
        "oceania": "Oceanía",
    },
}

# UN M49 sub-regions, as the UN names them in Spanish.
REGIONS_ES = {
    "Northern America": "América del Norte",
    "Central America": "América Central",
    "Caribbean": "Caribe",
    "South America": "América del Sur",
    "Northern Europe": "Europa Septentrional",
    "Western Europe": "Europa Occidental",
    "Eastern Europe": "Europa Oriental",
    "Southern Europe": "Europa Meridional",
    "Northern Africa": "África Septentrional",
    "Eastern Africa": "África Oriental",
    "Middle Africa": "África Central",
    "Southern Africa": "África Meridional",
    "Western Africa": "África Occidental",
    "Central Asia": "Asia Central",
    "Eastern Asia": "Asia Oriental",
    "South-eastern Asia": "Asia Sudoriental",
    "Southern Asia": "Asia Meridional",
    "Western Asia": "Asia Occidental",
    "Australia and New Zealand": "Australia y Nueva Zelanda",
    "Melanesia": "Melanesia",
    "Micronesia": "Micronesia",
    "Polynesia": "Polinesia",
}

LEVELS = {
    "en": LABELS,
    "es": {
        "ADM0": "Contorno del país o cuerpo",
        "ADM1": "Divisiones de primer nivel",
        "ADM2": "Divisiones de segundo nivel",
        "ADM3": "Divisiones de tercer nivel",
        "ADM4": "Divisiones de cuarto nivel",
        "ADM5": "Divisiones de quinto nivel",
        "QUAD": "Cuadrángulos",
    },
}

TEXT = {
    "en": {
        "h1": "{name} GeoJSON",
        "title": "{name} GeoJSON: {levels}",
        "title_outline": "{name} GeoJSON: boundary outline",
        "description": (
            "Download {name} as GeoJSON: {levels}. Interactive map, direct "
            "download, source and licence for every level."
        ),
        "intro": "{name} as open GeoJSON: {levels}.",
        "outline": "outline",
        "identity": "**ISO 3166-1:** `{a2}` / `{a3}` · **Region:** {region}",
        "identity_body": (
            "**Body:** {body} · **Code:** `{code}` · **No ISO 3166 equivalent** — "
            "see [Planetary bodies]({up}reference/planetary.md)"
        ),
        "licence": "**Licence:** ",
        "varies": " (varies by level)",
        "crs": " · **CRS:** `{crs}` ([policy]({up}reference/crs.md))",
        "gaps": "Known gaps",
        "preview": (
            "The map above is a simplified preview ({size}). Download the "
            "full-resolution data below."
        ),
        "no_preview": "No preview available",
        "no_preview_how": (
            "    Generate one with `wgj previews` — see\n"
            "    [Simplification and previews]({up}contributing/previews.md).\n"
        ),
        "features": "Features",
        "files": "Files",
        "split_by": "{n}, split by {by}",
        "total_size": "Total size",
        "geometry": "Geometry",
        "bbox": "Bounding box",
        "licence_row": "Licence",
        "upstream": "Upstream",
        "vintage": "Vintage",
        "simplification": "Simplification",
        "tolerance": "{m} m tolerance",
        "unassigned": "Unassigned",
        "unassigned_n": "{n} feature(s) have no parent upstream",
        "properties": "Properties",
        "split_note": (
            "This level is split by {by} so no single file is unwieldy. "
            "Download only the areas you need."
        ),
        "area": "Area",
        "size": "Size",
        "download": "Download",
        "whole": "Whole-country file",
        "no_whole": "No whole-country file",
        "no_whole_why": (
            "    The combined file for this level exceeds the 20 MB ceiling the\n"
            "    CDN will serve, so only the split files above are published.\n"
        ),
        "incomplete": "Dataset incomplete",
        "incomplete_how": (
            "    This entry has no file path recorded. Regenerate the manifest\n"
            "    with `wgj manifest`.\n"
        ),
        "source_h2": "Source and licence",
        "retrieved": ", retrieved {date}",
        "licensing": (
            "See [Licensing and attribution]({up}about/license.md) for how "
            "dataset licences relate to this project's own licence."
        ),
        "no_source": "Not recorded. This dataset is incomplete.",
        "keyword": "administrative boundaries",
        "unknown": "unknown",
        "catalog": "Catalog",
        "catalog_title": "GeoJSON catalog: every country and territory",
        "catalog_description": (
            "GeoJSON boundaries of {n} countries and territories, listed by "
            "region with levels, feature counts, licences and downloads."
        ),
        "catalog_empty": (
            '!!! info "The catalog is not populated yet"\n\n'
            "    No `data/**/manifest.json` files exist in the repository yet,\n"
            "    so there is nothing to list. See\n"
            "    [Add a country](../contributing/add-a-country.md) to contribute\n"
            "    one, or [Roadmap](../about/roadmap.md) for the planned sequence.\n"
        ),
        "catalog_counts": "{entries} entries · {datasets} datasets · {bodies} bodies.",
        "catalog_how": (
            "Every page below is generated from that dataset's `manifest.json`. "
            "To correct a fact, edit the manifest — not the page."
        ),
        "catalog_header": "| Entry | Code | Group | Levels | Features | Licence |",
        "readme_counts": (
            "**{countries} countries and territories · {datasets} datasets · "
            "{features} features.** Pick a continent; a country's name opens its "
            "map, each level links to the file."
        ),
        "readme_header": "| Country | ISO3 | GeoJSON files |",
        "by_area": "by area",
    },
    "es": {
        "h1": "GeoJSON de {name}",
        "title": "GeoJSON de {name}: {levels}",
        "title_outline": "GeoJSON de {name}: contorno",
        "description": (
            "Descarga el GeoJSON de {name}: {levels}. Mapa interactivo, descarga "
            "directa, fuente y licencia de cada nivel."
        ),
        "intro": "{name} en GeoJSON abierto: {levels}.",
        "outline": "contorno",
        "identity": "**ISO 3166-1:** `{a2}` / `{a3}` · **Región:** {region}",
        "identity_body": (
            "**Cuerpo:** {body} · **Código:** `{code}` · **Sin equivalente ISO 3166** — "
            "ver [Cuerpos planetarios]({up}reference/planetary.md)"
        ),
        "licence": "**Licencia:** ",
        "varies": " (varía según el nivel)",
        "crs": " · **CRS:** `{crs}` ([política]({up}reference/crs.md))",
        "gaps": "Limitaciones conocidas",
        "preview": (
            "El mapa de arriba es una versión simplificada ({size}). Descarga más "
            "abajo los datos a resolución completa."
        ),
        "no_preview": "Sin vista previa",
        "no_preview_how": (
            "    Genérala con `wgj previews` — ver\n"
            "    [Simplificación y previews]({up}contributing/previews.md).\n"
        ),
        "features": "Features",
        "files": "Archivos",
        "split_by": "{n}, divididos por {by}",
        "total_size": "Tamaño total",
        "geometry": "Geometría",
        "bbox": "Bounding box",
        "licence_row": "Licencia",
        "upstream": "Fuente original",
        "vintage": "Año de los datos",
        "simplification": "Simplificación",
        "tolerance": "tolerancia de {m} m",
        "unassigned": "Sin asignar",
        "unassigned_n": "{n} feature(s) sin padre en la fuente original",
        "properties": "Propiedades",
        "split_note": (
            "Este nivel está dividido por {by} para que ningún archivo sea "
            "inmanejable. Descarga solo las áreas que necesites."
        ),
        "area": "Área",
        "size": "Tamaño",
        "download": "Descarga",
        "whole": "Archivo del país completo",
        "no_whole": "Sin archivo del país completo",
        "no_whole_why": (
            "    El archivo combinado de este nivel supera el límite de 20 MB que\n"
            "    sirve el CDN, así que solo se publican los archivos divididos de\n"
            "    arriba.\n"
        ),
        "incomplete": "Dataset incompleto",
        "incomplete_how": (
            "    Esta entrada no tiene una ruta de archivo registrada. Regenera el\n"
            "    manifiesto con `wgj manifest`.\n"
        ),
        "source_h2": "Fuente y licencia",
        "retrieved": ", obtenido el {date}",
        "licensing": (
            "Ver [Licencias y atribución]({up}about/license.md) para saber cómo se "
            "relacionan las licencias de los datos con la de este proyecto."
        ),
        "no_source": "Sin registrar. Este dataset está incompleto.",
        "keyword": "límites administrativos",
        "unknown": "desconocida",
        "catalog": "Catálogo",
        "catalog_title": "Catálogo GeoJSON: todos los países y territorios",
        "catalog_description": (
            "Límites en GeoJSON de {n} países y territorios, por región, con "
            "niveles, número de features, licencias y descargas."
        ),
        "catalog_empty": (
            '!!! info "El catálogo aún está vacío"\n\n'
            "    Todavía no hay archivos `data/**/manifest.json` en el\n"
            "    repositorio, así que no hay nada que listar. Ver\n"
            "    [Añadir un país](../contributing/add-a-country.md) para aportar\n"
            "    uno, u [Hoja de ruta](../about/roadmap.md) para la secuencia\n"
            "    prevista.\n"
        ),
        "catalog_counts": "{entries} entradas · {datasets} datasets · {bodies} cuerpos.",
        "catalog_how": (
            "Cada página de abajo se genera a partir del `manifest.json` de su "
            "dataset. Para corregir un dato, edita el manifiesto, no la página."
        ),
        "catalog_header": "| Entrada | Código | Grupo | Niveles | Features | Licencia |",
        "readme_counts": (
            "**{countries} países y territorios · {datasets} datasets · "
            "{features} features.** Elige un continente; el nombre del país abre su "
            "mapa y cada nivel enlaza al archivo."
        ),
        "readme_header": "| País | ISO3 | Archivos GeoJSON |",
        "by_area": "por área",
    },
}


def number(n: int, lang: str) -> str:
    """`5,570` in English, `5.570` in Spanish."""
    text = f"{n:,}"
    return text.replace(",", ".") if lang == "es" else text


def size(n: int | None, lang: str) -> str:
    """`4.6 MB` in English, `4,6 MB` in Spanish."""
    text = human_bytes(n)
    return text.replace(".", ",") if lang == "es" else text


def lower_first(text: str) -> str:
    return text[:1].lower() + text[1:]


def join(items: list[str], lang: str) -> str:
    """`a, b and c` / `a, b y c`."""
    if len(items) < 2:
        return "".join(items)
    return ", ".join(items[:-1]) + (" y " if lang == "es" else " and ") + items[-1]


@cache
def _plurals() -> dict[str, dict[str, str]]:
    return registry.term_plurals()


def term(iso3: str | None, level: str, lang: str, plural: bool = True) -> str | None:
    """The local name of a country's level: `Comunas` for CHL ADM3.

    None when the registry has no name for it, and for planetary bodies.
    """
    entry: dict[str, Any] = registry.countries().get(iso3 or "") or {}
    names = None
    if level == entry.get("municipal_level"):
        names = entry.get("municipal_term")
    if names is None:
        names = (entry.get("intermediate_levels") or {}).get(level)
    if names is None:
        names = entry.get(f"{level.lower()}_term")
    if not names:
        return None
    name: str = names[lang]
    return _plurals()[lang][name] if plural else name


def region(name: str, lang: str) -> str:
    return REGIONS_ES.get(name, name) if lang == "es" else name


def name(manifest: dict[str, Any], lang: str) -> str:
    names = manifest["name"]
    text: str = names.get(lang) or names["en"]
    return text


def note(manifest: dict[str, Any], lang: str) -> str | None:
    """The manifest's note, translated when the translation is of this very text."""
    text: str | None = manifest.get("notes")
    if text and lang == "es":
        entry = registry.notes_es().get(manifest.get("iso_a3") or "")
        if entry and entry["en"] == text:
            return entry["es"]
    return text


def level_heading(iso3: str | None, level: str, lang: str) -> str:
    """`ADM3 — Comunas (divisiones de tercer nivel)`."""
    generic = LEVELS[lang].get(level, level)
    local = term(iso3, level, lang)
    return f"{level} — {local} ({lower_first(generic)})" if local else f"{level} — {generic}"


def title(manifest: dict[str, Any], lang: str) -> str:
    """The page title: `GeoJSON de Chile: regiones, provincias y comunas`."""
    levels: list[str] = []
    for ds in manifest.get("datasets", []):
        if ds["level"] == "ADM0":
            continue
        local = term(manifest.get("iso_a3"), ds["level"], lang) or LEVELS[lang][ds["level"]]
        if lower_first(local) not in levels:
            levels.append(lower_first(local))
    key = "title" if levels else "title_outline"
    return TEXT[lang][key].format(name=name(manifest, lang), levels=join(levels, lang))


def levels_summary(manifest: dict[str, Any], lang: str) -> str:
    """`outline (ADM0), 16 regions (ADM1), 56 provinces (ADM2) and …`."""
    parts = []
    for ds in manifest.get("datasets", []):
        level, n = ds["level"], ds.get("features", 0)
        if level == "ADM0":
            parts.append(f"{TEXT[lang]['outline']} (ADM0)")
            continue
        local = term(manifest.get("iso_a3"), level, lang, plural=n != 1) or LEVELS[lang][level]
        parts.append(f"{number(n, lang)} {lower_first(local)} ({level})")
    return join(parts, lang)
