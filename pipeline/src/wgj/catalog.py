"""Generate the documentation catalog from data/**/manifest.json.

Wired in as a MkDocs *hook* (see `hooks:` in mkdocs.yml), not as a
mkdocs-gen-files script. That choice is forced, not stylistic:

    mkdocs-static-i18n only processes files whose abs_src_path lies inside
    docs_dir (reconfigure.py, `is_relative_to(file.abs_src_path,
    mkdocs_config.docs_dir)`). mkdocs-gen-files writes its virtual pages into
    a temp directory, so generated Markdown falls through i18n's classifier
    to `log.warning("Unhandled file case")` and is DROPPED from the build —
    taking the whole Catalog tree and every link to it with it.

    Writing real files into docs_dir before the file collection is built
    sidesteps this entirely: i18n, literate-nav and the theme all see
    ordinary pages.

The generated tree is git-ignored; it is a build artifact.

HARD RULE
---------
This must stay O(number of datasets), never O(bytes of data). It reads
manifest.json sidecars only and must NEVER open a .geojson file. If you find
yourself reaching for `json.load(open(dataset["path"]))` here, stop: that work
belongs in `wgj manifest`, which runs when the data changes rather
than on every documentation build.

Breaking that rule would make `mkdocs serve` unusable, slow CI down, and
invalidate the sparse-checkout in .github/workflows/docs.yml, which does not
check the .geojson files out at all.
"""

from __future__ import annotations

import filecmp
import json
import logging
import shutil
from pathlib import Path

from wgj import l10n, licensing
from wgj.paths import SCHEMAS, data_base, data_dir
from wgj.paths import rel as rel_path
from wgj.text import group_slug as slug

log = logging.getLogger("mkdocs.hooks.gen_catalog")

# Maps a generated page path -> the manifest it came from, so on_page_markdown
# can repoint the "edit this page" button at something that actually exists.
_EDIT_TARGETS: dict[str, str] = {}


def write_if_changed(path: Path, content: str) -> bool:
    """Write only when content differs.

    `mkdocs serve` watches docs_dir, and this hook writes into docs_dir.
    Unconditional writes would retrigger the watcher on every build and spin
    forever. Comparing first means the build settles after one extra pass.
    """
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


# ---------------------------------------------------------------------------
# rendering
# ---------------------------------------------------------------------------


def front_matter(title: str, description: str) -> str:
    """Page title and meta description. JSON strings are valid YAML scalars."""
    return (
        "---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"description: {json.dumps(description, ensure_ascii=False)}\n"
        "---\n"
    )


def render_dataset(
    out: list[str], manifest: dict, ds: dict, up: str, cdn: str, raw: str, lang: str = "en"
) -> None:
    t = l10n.TEXT[lang]
    level = ds["level"]
    out.append(f"## {l10n.level_heading(manifest.get('iso_a3'), level, lang)}\n")

    if ds.get("_preview_asset"):
        # Served from the site itself, not the CDN. Pointing at jsDelivr would
        # mean the maps 404 during `mkdocs serve` and throughout PR review —
        # the data is not on the default branch until after the merge. Previews
        # are small (a few hundred KB), so hosting them alongside the docs is
        # cheap and makes the site self-contained and offline-capable.
        out.append(
            f'<div class="geojson-map"\n'
            f'     data-src="{ds["_preview_asset"][lang]}"\n'
            f'     data-body="{manifest["body"]}"\n'
            f'     data-label="{l10n.name(manifest, lang)} {level}"></div>\n'
        )
        size = l10n.size(ds.get("preview_bytes"), lang)
        out.append(f"<small>{t['preview'].format(size=size)}</small>\n")
    else:
        out.append(f'!!! warning "{t["no_preview"]}"\n\n' + t["no_preview_how"].format(up=up))

    parts = ds.get("parts") or []
    split_by = ds.get("split_by", "ADM1")

    out.append("| | |")
    out.append("|---|---|")
    out.append(f"| {t['features']} | {l10n.number(ds.get('features', 0), lang)} |")
    if parts:
        out.append(f"| {t['files']} | {t['split_by'].format(n=len(parts), by=split_by)} |")
    out.append(f"| {t['total_size']} | {l10n.size(ds.get('bytes'), lang)} |")
    types = ", ".join(ds.get("geometry_types", {})) or "—"
    out.append(f"| {t['geometry']} | {types} |")
    bbox = ds.get("bbox") or []
    if len(bbox) == 4:
        out.append(f"| {t['bbox']} | `{bbox[0]}, {bbox[1]}, {bbox[2]}, {bbox[3]}` |")
    if ds.get("license"):
        out.append(f"| {t['licence_row']} | `{ds['license']}` |")
    if ds.get("src_provider"):
        out.append(f"| {t['upstream']} | {ds['src_provider']} |")
    if ds.get("src_year"):
        out.append(f"| {t['vintage']} | {ds['src_year']} |")
    simp = ds.get("simplification") or {}
    if simp.get("tolerance_m"):
        out.append(f"| {t['simplification']} | {t['tolerance'].format(m=simp['tolerance_m'])} |")
    if ds.get("unassigned"):
        out.append(f"| {t['unassigned']} | {t['unassigned_n'].format(n=ds['unassigned'])} |")
    if ds.get("sha256"):
        out.append(f"| SHA-256 | `{ds['sha256'][:16]}…` |")
    out.append("")

    props = ds.get("properties") or []
    if props:
        out.append(f"**{t['properties']}:** " + ", ".join(f"`{p}`" for p in props) + "\n")

    if parts:
        out.append(t["split_note"].format(by=split_by) + "\n")
        out.append(f"| {t['area']} | {t['features']} | {t['size']} | {t['download']} |")
        out.append("|---|---|---|---|")
        for p in sorted(parts, key=lambda x: x.get("code", "")):
            code = p.get("code", "—")
            path = p.get("path")
            link = f"[`{code}.geojson`]({cdn}/{path})" if path else "—"
            out.append(
                f"| `{code}` | {l10n.number(p.get('features', 0), lang)} "
                f"| {l10n.size(p.get('bytes'), lang)} | {link} |"
            )
        out.append("")

    path = ds.get("path")
    if path:
        out.append(f"**{t['whole'] if parts else t['download']}**\n")
        out.append('=== "CDN"\n')
        out.append(f"    ```\n    {cdn}/{path}\n    ```\n")
        out.append('=== "Raw"\n')
        out.append(f"    ```\n    {raw}/{path}\n    ```\n")
        out.append('=== "curl"\n')
        out.append(f"    ```bash\n    curl -LO {raw}/{path}\n    ```\n")
    elif parts:
        out.append(f'!!! note "{t["no_whole"]}"\n\n' + t["no_whole_why"])
    else:
        out.append(f'!!! failure "{t["incomplete"]}"\n\n' + t["incomplete_how"])


def structured_data(manifest: dict, page: str, site: str, raw: str, lang: str = "en") -> str:
    """schema.org `Dataset` markup, which Google Dataset Search indexes.

    `page` is the page's path under catalog/, without its suffix. The files are
    linked by their raw URL, which serves every one of them; jsDelivr may
    refuse the repository for its size.
    """
    t = l10n.TEXT[lang]
    name = l10n.name(manifest, lang)
    datasets = manifest.get("datasets", [])
    src = manifest.get("source") or {}
    codes = [manifest.get("iso_a2"), manifest.get("iso_a3") or manifest.get("code")]
    place: dict = {"@type": "Place", "name": name}
    bbox = (datasets[0].get("bbox") if datasets else None) or []
    # A box that spans the globe is a country cut by the antimeridian (Fiji),
    # not its extent.
    if len(bbox) == 4 and bbox[2] - bbox[0] < 180:
        west, south, east, north = bbox
        place["geo"] = {"@type": "GeoShape", "box": f"{south} {west} {north} {east}"}
    files = [
        (ds, f)
        for ds in datasets
        for f in ([ds] if ds.get("path") else ds.get("parts") or [])
        if f.get("path")
    ]
    data = {
        "@context": "https://schema.org/",
        "@type": "Dataset",
        "name": l10n.title(manifest, lang),
        "description": t["description"].format(
            name=name, levels=l10n.levels_summary(manifest, lang)
        ),
        "url": f"{site}{'' if lang == 'en' else lang + '/'}catalog/{page}/",
        **({} if lang == "en" else {"sameAs": f"{site}catalog/{page}/"}),
        "keywords": [name, *(c for c in codes if c), "GeoJSON", t["keyword"]],
        "isAccessibleForFree": True,
        "license": [
            licensing.URLS[v]
            for v in sorted({ds["license"] for ds in datasets if ds.get("license")})
        ],
        "creator": {"@type": "Organization", "name": src.get("name"), "url": src.get("url")},
        "publisher": {"@type": "Organization", "name": "World GeoJSON", "url": site},
        "includedInDataCatalog": {
            "@type": "DataCatalog",
            "name": "World GeoJSON",
            "url": f"{site}catalog/",
        },
        "spatialCoverage": place,
        "distribution": [
            {
                "@type": "DataDownload",
                "name": f["path"].rsplit("/", 1)[-1],
                "encodingFormat": "application/geo+json",
                "contentUrl": f"{raw}/{f['path']}",
                **({"license": licensing.URLS[ds["license"]]} if ds.get("license") else {}),
            }
            for ds, f in files
        ],
    }
    # One line, so Markdown takes it as one raw block; `</` would end the tag.
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>\n'


def render_country(manifest: dict, up: str, cdn: str, raw: str, lang: str = "en") -> str:
    t = l10n.TEXT[lang]
    body = manifest["body"]
    name = l10n.name(manifest, lang)
    levels = l10n.levels_summary(manifest, lang)
    out: list[str] = [
        front_matter(l10n.title(manifest, lang), t["description"].format(name=name, levels=levels)),
        f"# {t['h1'].format(name=name)}\n",
        t["intro"].format(name=name, levels=levels) + "\n",
    ]

    if body == "earth":
        region = l10n.region(manifest.get("m49_region", "—"), lang)
        out.append(
            t["identity"].format(
                a2=manifest.get("iso_a2", "—"), a3=manifest.get("iso_a3", "—"), region=region
            )
            + "\n"
        )
    else:
        out.append(
            t["identity_body"].format(
                body=l10n.BODIES[lang].get(body, body), code=manifest.get("code", "—"), up=up
            )
            + "\n"
        )

    crs = manifest.get("crs", {})
    src = manifest.get("source") or {}
    licenses = src.get("licenses") or ([src["license"]] if src.get("license") else [t["unknown"]])
    out.append(
        t["licence"]
        + ", ".join(f"`{v}`" for v in licenses)
        + (t["varies"] if len(licenses) > 1 else "")
        + t["crs"].format(crs=f"{crs.get('authority', '?')}:{crs.get('code', '?')}", up=up)
        + "\n"
    )

    note = l10n.note(manifest, lang)
    if note:
        out.append(f'!!! note "{t["gaps"]}"\n\n    {note}\n')

    for ds in manifest.get("datasets", []):
        render_dataset(out, manifest, ds, up, cdn, raw, lang)

    out.append(f"## {t['source_h2']}\n")
    if src:
        line = (
            f"[{src.get('name', t['unknown'])}]({src.get('url', '#')}) — "
            f"`{src.get('license', t['unknown'])}`"
        )
        if src.get("retrieved"):
            line += t["retrieved"].format(date=src["retrieved"])
        out.append(line + ".\n")
        out.append(t["licensing"].format(up=up) + "\n")
    else:
        out.append(t["no_source"] + "\n")

    return "\n".join(out)


def render_index(coverage: list[dict], lang: str = "en") -> str:
    t = l10n.TEXT[lang]
    description = t["catalog_description"].format(n=len(coverage))
    out = [front_matter(t["catalog_title"], description), f"# {t['catalog']}\n"]
    if not coverage:
        out.append(t["catalog_empty"])
        return "\n".join(out)

    datasets = sum(len(c["levels"]) for c in coverage)
    bodies = len({c["body"] for c in coverage})
    out.append(
        t["catalog_counts"].format(entries=len(coverage), datasets=datasets, bodies=bodies) + "\n"
    )
    out.append(t["catalog_how"] + "\n")
    out.append(t["catalog_header"])
    out.append("|---|---|---|---|---|---|")
    for c in sorted(coverage, key=lambda x: (x["body"], x["group"][lang], x["name"][lang])):
        levels = ", ".join(c["levels"]) or "—"
        out.append(
            f"| [{c['name'][lang]}]({c['url']}) | `{c['code']}` | {c['group'][lang]} "
            f"| {levels} | {l10n.number(c['features'], lang)} | `{c['license']}` |"
        )
    out.append("")
    return "\n".join(out)


def render_nav(coverage: list[dict]) -> str:
    """The literate-nav SUMMARY: body, then M49 region, then country.

    English only: literate-nav resolves the nav once, for the default
    language, and nav_translations() supplies the Spanish labels.
    """
    lines = ["- [Catalog](index.md)"]
    last_body = last_group = None

    # The key ends in the page path, never in the entry itself: comparing two
    # dicts when name and path tie would raise TypeError.
    def key(c: dict) -> tuple[str, str, str, str]:
        return (c["body"], c["group"]["en"], c["name"]["en"], c["url"])

    for c in sorted(coverage, key=key):
        body, group = l10n.BODIES["en"].get(c["body"], c["body"]), c["group"]["en"]
        if body != last_body:
            lines.append(f"- {body}")
            last_group = None
        if group != last_group:
            lines.append(f"    - {group}")
        lines.append(f"        - [{c['name']['en']}]({c['url']})")
        last_body, last_group = body, group
    return "\n".join(lines) + "\n"


def nav_translations() -> dict[str, str]:
    """English nav label -> Spanish one, for bodies, regions and countries."""
    out = {en: l10n.BODIES["es"][body] for body, en in l10n.BODIES["en"].items()}
    out.update(l10n.REGIONS_ES)
    for path in data_dir().glob("*/*/manifest.json"):
        manifest = json.loads(path.read_text("utf-8"))
        out[manifest["name"]["en"]] = l10n.name(manifest, "es")
    return out


# ---------------------------------------------------------------------------
# generation
# ---------------------------------------------------------------------------


def suffix(lang: str) -> str:
    """mkdocs-static-i18n's file suffix: `chl.md` and `chl.es.md`."""
    return ".md" if lang == "en" else f".{lang}.md"


def generate(docs_dir: Path, cdn: str, raw: str, site: str = "") -> int:
    catalog = docs_dir / "catalog"
    wanted: dict[Path, str] = {}
    assets: dict[Path, Path] = {}
    coverage: list[dict] = []
    _EDIT_TARGETS.clear()

    # Sort on the string, not the Path: WindowsPath compares case-insensitively
    # while PosixPath does not, and the generated pages must not depend on
    # which machine ran the build.
    for manifest_path in sorted(data_dir().glob("*/*/manifest.json"), key=lambda p: p.as_posix()):
        manifest = json.loads(manifest_path.read_text("utf-8"))
        body = manifest["body"]
        code = (manifest.get("iso_a3") or manifest.get("code", "")).lower()
        group = manifest.get("m49_region") or l10n.BODIES["en"].get(body, body)

        folder = Path(body, slug(group))

        # Copy each preview next to the page that shows it. With MkDocs'
        # default directory URLs, catalog/<body>/<group>/<code>.md is served
        # at .../<code>/, so an asset written to catalog/<body>/<group>/
        # <code>/<LEVEL>.preview.geojson resolves from a bare relative link —
        # no base-URL juggling, and it works identically under `mkdocs serve`,
        # in CI and on the published site. The Spanish page lives at
        # es/catalog/<body>/<group>/<code>/ and i18n publishes the file once,
        # so it climbs those five levels to reach the same copy.
        for ds in manifest.get("datasets", []):
            preview = ds.get("preview")
            if not preview:
                continue
            src = data_base() / preview
            if not src.exists():
                continue
            name = f"{ds.get('level', 'ADM')}.preview.geojson"
            asset = Path("catalog") / folder / code / name
            assets[docs_dir / asset] = src
            ds["_preview_asset"] = {"en": name, "es": "../" * 5 + asset.as_posix()}

        # catalog/<body>/<group>/<code>.md sits three directories below the
        # docs root, so links back out need three levels of `../`.
        for lang in l10n.LANGS:
            page = folder / f"{code}{suffix(lang)}"
            url = (folder / code).as_posix()
            wanted[catalog / page] = (
                render_country(manifest, "../../../", cdn, raw, lang)
                + "\n"
                + structured_data(manifest, url, site, raw, lang)
            )
            _EDIT_TARGETS[(Path("catalog") / page).as_posix()] = rel_path(manifest_path)

        coverage.append(
            {
                "body": body,
                "code": code.upper(),
                "name": {lang: l10n.name(manifest, lang) for lang in l10n.LANGS},
                "group": {lang: l10n.region(group, lang) for lang in l10n.LANGS},
                "url": (folder / f"{code}.md").as_posix(),
                # Report the licences that actually govern the files, not a
                # single country-level claim: a territory whose only dataset is
                # a public-domain outline must not read as CC BY.
                "license": ", ".join(
                    sorted({d["license"] for d in manifest.get("datasets", []) if d.get("license")})
                )
                or (manifest.get("source") or {}).get("license", "unknown"),
                "levels": [d.get("level", "?") for d in manifest.get("datasets", [])],
                "features": sum(d.get("features", 0) for d in manifest.get("datasets", [])),
            }
        )

    for lang in l10n.LANGS:
        wanted[catalog / f"index{suffix(lang)}"] = render_index(coverage, lang)
    wanted[catalog / "SUMMARY.md"] = render_nav(coverage)

    # Drop stale files from a previous run (a country removed or renamed).
    if catalog.exists():
        for pattern in ("*.md", "*.json", "*.geojson"):
            for existing in catalog.rglob(pattern):
                if existing not in wanted and existing not in assets:
                    existing.unlink()
        for d in sorted(catalog.rglob("*"), reverse=True):
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
    else:
        catalog.mkdir(parents=True, exist_ok=True)

    changed = sum(write_if_changed(p, c) for p, c in wanted.items())

    # Copy previews only when they differ, for the same reason as
    # write_if_changed: `mkdocs serve` watches docs_dir and unconditional
    # writes would retrigger the build forever. Compare contents, not sizes:
    # a regenerated preview can change every coordinate and keep its length.
    for dest, src in assets.items():
        if dest.exists() and filecmp.cmp(src, dest, shallow=False):
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        changed += 1

    return changed


def publish_schemas(docs_dir: Path) -> int:
    """Copy schemas/*.schema.json into docs/schemas/.

    Each schema's `$id` is its URL on the published site; serving the files
    from there makes the ids resolvable, so validators and editors can fetch
    them. docs/schemas/ is git-ignored like the catalog.
    """
    dest_dir = docs_dir / "schemas"
    wanted: set[Path] = set()
    changed = 0
    for src in sorted(SCHEMAS.glob("*.schema.json")):
        dest = dest_dir / src.name
        wanted.add(dest)
        if dest.exists() and filecmp.cmp(src, dest, shallow=False):
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        changed += 1
    if dest_dir.exists():
        for stale in dest_dir.glob("*.json"):
            if stale not in wanted:
                stale.unlink()
                changed += 1
    return changed


def purge(docs_dir: Path) -> None:
    shutil.rmtree(docs_dir / "catalog", ignore_errors=True)


# ---------------------------------------------------------------------------
# MkDocs hooks
# ---------------------------------------------------------------------------


def on_config(config):
    """Materialise docs/catalog/ before MkDocs collects the file tree."""
    extra = config.get("extra", {})
    changed = generate(
        Path(config["docs_dir"]),
        extra.get("data_cdn", ""),
        extra.get("data_raw", ""),
        config.get("site_url") or "",
    )
    changed += publish_schemas(Path(config["docs_dir"]))
    log.info("gen_catalog: %d catalog file(s) written", changed)

    i18n = config.get("plugins", {}).get("i18n")
    for language in i18n.config.languages if i18n else []:
        if language.locale == "es":
            language.nav_translations = {**nav_translations(), **(language.nav_translations or {})}
    return config


def on_files(files, config):
    """Drop catalog/SUMMARY.md from the build output.

    literate-nav reads it to build the Catalog subtree and normally removes it
    itself, but i18n has already wrapped it in an I18nFile so that removal
    misses. Left alone it gets published as a stray page containing the raw
    nav list.

    literate-nav reads it at priority -100, so this must run later still (see
    pipeline/mkdocs_hook.py): dropping it first makes literate-nav fall back
    to a nav inferred from the folder names. And it must edit `files` in
    place, because literate-nav warns when it is handed a different object.
    """
    for f in list(files):
        if f.src_uri.replace("\\", "/").endswith("catalog/SUMMARY.md"):
            files.remove(f)
    return files


def on_page_markdown(markdown, page, config, files):
    """Point the edit button at the manifest, not the generated page."""
    target = _EDIT_TARGETS.get(page.file.src_uri)
    if target and config.get("repo_url"):
        page.edit_url = f"{config['repo_url'].rstrip('/')}/edit/main/{target}"
    return markdown
