from __future__ import annotations

from pathlib import Path

import pytest

from wgj import hero, readme


def write(root: Path, body: str) -> None:
    for name in readme.FILES.values():
        (root / name).write_text(f"before\n{body}\nafter\n", "utf-8")


def test_fills_the_block_and_nothing_else(data_copy: Path, capsys) -> None:  # type: ignore[no-untyped-def]
    root = data_copy.parent
    write(root, f"{readme.START}\nold\n{readme.END}")
    assert readme.main(["--check"]) == 1
    assert "stale" in capsys.readouterr().out
    assert readme.main([]) == 0
    assert readme.main(["--check"]) == 0

    en, es = ((root / n).read_text("utf-8") for n in readme.FILES.values())
    assert en.startswith("before\n") and en.endswith("\nafter\n") and "old" not in en
    assert "<b>Americas</b> (3)" in en and "<b>América</b> (3)" in es
    assert f"[ADM0]({readme.RAW}/data/earth/ABW/ABW_ADM0.geojson)" in en
    assert f"[Aruba]({readme.DOCS}/es/catalog/earth/caribbean/abw/)" in es
    # A level published only in parts links to its folder.
    assert f"[ADM2 municipios (por área)]({readme.TREE}/data/earth/DOM/ADM2)" in es


def test_missing_markers_are_an_error(data_copy: Path) -> None:
    write(data_copy.parent, "no block here")
    with pytest.raises(SystemExit):
        readme.main([])


def test_hero_paths_keep_shared_borders_shared() -> None:
    def square(x: float) -> dict:
        ring = [[x, 0], [x + 10, 0], [x + 10, 10.1], [x + 10, 10.2], [x, 10], [x, 0]]
        return {"geometry": {"type": "Polygon", "coordinates": [ring]}}

    def plain(lon: float, lat: float) -> tuple[float, float]:
        return lon, lat

    # Half-pixel units, with the point that lands on its neighbour dropped.
    assert hero.path([square(0)], plain) == "M0 0l20+0 0+20 -20+0 0-20z"
    assert hero.path([square(0)], plain, smallest=21) == ""
    fitted = hero.fit([square(0)], plain, (0, 0, 102, 102))
    assert fitted(0, 0) == pytest.approx((1, 0))
