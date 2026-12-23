"""Draw the README's header image from the data: world, country, municipalities.

Three panels, each zooming into the shape highlighted in the one before. The
output is plain SVG — one file per language and per GitHub theme, under
docs/assets/images/ — so it needs no browser, font or image library, and
running it again on the same data gives the same bytes.

Coordinates are snapped to a half-pixel grid and repeats dropped. Snapping
depends only on the point, so a border shared by two features stays shared.
"""

from __future__ import annotations

import argparse
import json
import math
from collections.abc import Callable, Iterable
from itertools import pairwise
from pathlib import Path
from typing import Any

from wgj import l10n
from wgj.index import index_path
from wgj.paths import REPO, earth

Point = tuple[float, float]
Project = Callable[[float, float], Point]

OUT = REPO / "docs" / "assets" / "images"
COUNTRY, STATE = "BRA", "BR-BA"

WIDTH, HEIGHT = 1280, 400
# x, y, width, height of each map; the captions sit below.
PANELS = ((0, 14, 660, 322), (700, 14, 270, 322), (1010, 14, 270, 322))

# One hue, light to dark, on GitHub's own page background and text inks.
THEMES = {
    "light": {"land": "#b2dfdb", "line": "#ffffff", "focus": "#00796b", "edge": "#00695c"}
    | {"ink": "#1f2328", "muted": "#59636e", "guide": "#afb8c1"},
    "dark": {"land": "#1d4a46", "line": "#0d1117", "focus": "#4db6ac", "edge": "#80cbc4"}
    | {"ink": "#f0f6fc", "muted": "#9198a1", "guide": "#3d444d"},
}

CAPTIONS = {
    "en": (
        ("{countries} countries and territories", "Outlines (ADM0) and first level (ADM1)"),
        ("{country}", "{states} federal units (ADM1)"),
        ("{state}", "{towns} municipalities (ADM2)"),
    ),
    "es": (
        ("{countries} países y territorios", "Contornos (ADM0) y primer nivel (ADM1)"),
        ("{country}", "{states} unidades federativas (ADM1)"),
        ("{state}", "{towns} municipios (ADM2)"),
    ),
}
ALT = {
    "en": "Three maps: the world, the states of Brazil, the municipalities of Bahia",
    "es": "Tres mapas: el mundo, los estados de Brasil y los municipios de Bahía",
}


def equal_earth(lon: float, lat: float) -> Point:
    """Equal Earth (Šavrič, Patterson and Jenny, 2018)."""
    a1, a2, a3, a4 = 1.340264, -0.081106, 0.000893, 0.003796
    t = math.asin(math.sqrt(3) / 2 * math.sin(math.radians(lat)))
    t2 = t * t
    t6 = t2**3
    x = (
        2 * math.sqrt(3) * math.radians(lon) * math.cos(t)
        / (3 * (9 * a4 * t6 * t2 + 7 * a3 * t6 + 3 * a2 * t2 + a1))
    )  # fmt: skip
    return x, -t * (a4 * t6 * t2 + a3 * t6 + a2 * t2 + a1)


def mercator(lon: float, lat: float) -> Point:
    return math.radians(lon), -math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def load(path: Path) -> list[dict[str, Any]]:
    features: list[dict[str, Any]] = json.loads(path.read_text("utf-8"))["features"]
    return features


def rings(features: Iterable[dict[str, Any]]) -> Iterable[list[list[float]]]:
    for f in features:
        geometry = f["geometry"]
        polygons = geometry["coordinates"]
        for polygon in [polygons] if geometry["type"] == "Polygon" else polygons:
            yield from polygon


def fit(features: list[dict[str, Any]], project: Project, panel: tuple[int, ...]) -> Project:
    """`project`, scaled and centred so `features` fill the panel."""
    points = [project(p[0], p[1]) for ring in rings(features) for p in ring]
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    x, y, w, h = panel
    k = min(w / (max(xs) - min(xs)), h / (max(ys) - min(ys)))
    dx = x + (w - k * (max(xs) + min(xs))) / 2
    dy = y + (h - k * (max(ys) + min(ys))) / 2

    def fitted(lon: float, lat: float) -> Point:
        px, py = project(lon, lat)
        return px * k + dx, py * k + dy

    return fitted


def path(features: Iterable[dict[str, Any]], project: Project, smallest: int = 0) -> str:
    """One SVG path, in half pixels, for every ring that is still a shape.

    `smallest` skips rings under that many half pixels in both directions: on
    the world map a border drawn around a tiny island would cover the island.
    """
    out = []
    for ring in rings(features):
        pts: list[tuple[int, int]] = []
        for p in ring:
            x, y = project(p[0], p[1])
            q = (round(x * 2), round(y * 2))
            if not pts or q != pts[-1]:
                pts.append(q)
        if len(set(pts)) < 3:
            continue
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        if max(max(xs) - min(xs), max(ys) - min(ys)) < smallest:
            continue
        steps = [f"{b[0] - a[0]}{b[1] - a[1]:+d}" for a, b in pairwise(pts)]
        d = " ".join(steps)
        out.append(f"M{pts[0][0]} {pts[0][1]}l{d}z")
    return "".join(out)


def bounds(features: list[dict[str, Any]], project: Project) -> tuple[float, float, float, float]:
    points = [project(p[0], p[1]) for ring in rings(features) for p in ring]
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def shapes() -> tuple[dict[str, str], str, dict[str, Any]]:
    """The paths of every layer, the guide lines, and the numbers in the captions."""
    index = json.loads(index_path().read_text("utf-8"))
    outlines: list[dict[str, Any]] = []
    first: list[dict[str, Any]] = []
    for c in index["countries"]:
        for ds in c["datasets"]:
            if ds["level"] in ("ADM0", "ADM1") and ds.get("preview"):
                target = outlines if ds["level"] == "ADM0" else first
                target += load(earth().parent.parent / ds["preview"])

    home = earth() / COUNTRY
    country = load(home / "preview" / f"{COUNTRY}_ADM0.preview.geojson")
    states = load(home / "preview" / f"{COUNTRY}_ADM1.preview.geojson")
    state = [f for f in states if f["properties"]["shapeISO"] == STATE]
    towns = load(home / "ADM2" / f"{STATE}.geojson")

    world_p = fit(outlines, equal_earth, PANELS[0])
    country_p = fit(states, mercator, PANELS[1])
    state_p = fit(towns, mercator, PANELS[2])
    layers = {
        "world": path(outlines, world_p),
        "borders": path(outlines, world_p, 14),
        "first": path(first, world_p, 14),
        "world_focus": path(country, world_p),
        "states": path(states, country_p),
        "state_focus": path(state, country_p),
        "towns": path(towns, state_p),
    }

    guides = ""
    for focus, project, panel in ((country, world_p, PANELS[1]), (state, country_p, PANELS[2])):
        _, top, right, bottom = bounds(focus, project)
        x, y, _, h = panel
        guides += f"M{right:.0f} {top:.0f}L{x - 8} {y}M{right:.0f} {bottom:.0f}L{x - 8} {y + h}"

    entry = next(c for c in index["countries"] if c["iso_a3"] == COUNTRY)
    numbers = {
        "countries": index["totals"]["countries"],
        "states": len(states),
        "towns": len(towns),
        "state": state[0]["properties"]["shapeName"],
        "name": entry["name"],
    }
    return layers, guides, numbers


def svg(layers: dict[str, str], guides: str, n: dict[str, Any], lang: str, theme: str) -> str:
    c = THEMES[theme]
    values = {
        "countries": l10n.number(n["countries"], lang),
        "states": l10n.number(n["states"], lang),
        "towns": l10n.number(n["towns"], lang),
        "country": n["name"][lang],
        "state": {"es": "Bahía"}.get(lang, n["state"]),
    }
    captions = ""
    for (x, y, w, h), (big, small) in zip(PANELS, CAPTIONS[lang], strict=True):
        mid = x + w / 2
        captions += (
            f'<text x="{mid:g}" y="{y + h + 30}" fill="{c["ink"]}" font-size="20" '
            f'font-weight="600">{big.format(**values)}</text>\n'
            f'<text x="{mid:g}" y="{y + h + 52}" fill="{c["muted"]}" font-size="15">'
            f"{small.format(**values)}</text>\n"
        )
    fonts = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        f'width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="{ALT[lang]}">\n'
        f'<path d="{guides}" fill="none" stroke="{c["guide"]}" stroke-dasharray="3 4"/>\n'
        f'<g transform="scale(.5)" stroke="{c["line"]}" stroke-linejoin="round">\n'
        f'<path d="{layers["world"]}" fill="{c["land"]}" stroke="{c["land"]}"/>\n'
        f'<path d="{layers["first"]}" fill="none" stroke-width=".6"/>\n'
        f'<path d="{layers["borders"]}" fill="none" stroke-width="1.2"/>\n'
        f'<path d="{layers["world_focus"]}" fill="{c["focus"]}"/>\n'
        f'<path d="{layers["states"]}" fill="{c["land"]}" stroke="{c["edge"]}" '
        'stroke-width="1.2"/>\n'
        f'<path d="{layers["state_focus"]}" fill="{c["focus"]}" stroke="{c["edge"]}" '
        'stroke-width="1.2"/>\n'
        f'<path d="{layers["towns"]}" fill="{c["land"]}" stroke="{c["edge"]}" '
        'stroke-width=".9"/>\n'
        "</g>\n"
        f'<g font-family="{fonts}" text-anchor="middle">\n{captions}</g>\n</svg>\n'
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.parse_args(argv)
    layers, guides, numbers = shapes()
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in l10n.LANGS:
        for theme in THEMES:
            dest = OUT / f"hero-{lang}-{theme}.svg"
            dest.write_text(svg(layers, guides, numbers, lang, theme), "utf-8", newline="\n")
            print(f"wrote {dest.relative_to(REPO).as_posix()} ({dest.stat().st_size // 1024} KB)")
    return 0
