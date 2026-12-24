"""Licence policy: which upstream terms may be redistributed here.

Data that cannot be redistributed must never reach the working tree, let
alone git history, so this is applied at fetch time (fetch.plan) and again at
validation (the schema's `license` enum, which ALLOWED mirrors).
"""

from __future__ import annotations

import re

# Matched case-insensitively against geoBoundaries' free-text `boundaryLicense`.
# Anything not matching here is refused — including every ODbL and CC-BY-SA
# variant. Kept deliberately conservative: an unrecognised licence is a reason
# to stop and read it, not to guess.
PERMISSIVE: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"public domain", re.I), "public-domain"),
    (re.compile(r"\bCC0\b", re.I), "CC0-1.0"),
    (re.compile(r"creative commons attribution 4\.0|CC[ -]BY[ -]4\.0", re.I), "CC-BY-4.0"),
    (re.compile(r"attribution 3\.0 intergovernmental|CC[ -]BY[ -]3\.0 IGO", re.I), "CC-BY-3.0-IGO"),
    (re.compile(r"creative commons attribution 3\.0|CC[ -]BY[ -]3\.0", re.I), "CC-BY-3.0"),
    (re.compile(r"creative commons attribution 2\.5|CC[ -]BY[ -]2\.5", re.I), "CC-BY-2.5"),
    (re.compile(r"etalab", re.I), "Etalab-2.0"),
    # geoBoundaries writes this as "Open Government Canada 2.0" — no "licence".
    (re.compile(r"open government.*canada", re.I), "OGL-Canada-2.0"),
    # The UK's: "Open Government Licence v3.0". Canada's pattern comes first.
    (re.compile(r"open government licen[cs]e v?3\b|OGL[ -]UK[ -]3", re.I), "OGL-UK-3.0"),
    # Germany's: "Data license Germany - Attribution - Version 2.0" (dl-de/by-2-0).
    (
        re.compile(r"data licen[cs]e germany.*attribution.*2\.0|dl-de[/-]by[/-]2", re.I),
        "DL-DE-BY-2.0",
    ),
    # Attribution only. Its ODbL sibling is caught by COPYLEFT before this.
    (re.compile(r"open data commons attribution|\bODC[ -]By\b", re.I), "ODC-By-1.0"),
    # Singapore's: "Singapore Open Data License Version 1.0" (data.gov.sg).
    # Attribution only; not an SPDX licence, so the id is this project's own.
    (re.compile(r"singapore open data licen[cs]e.*1\.0", re.I), "SG-ODL-1.0"),
]
# ODbL and its "Open Data Commons Open Database License" spelling, and every
# share-alike licence. Deliberately not "open data commons" alone: ODC-By, the
# attribution-only Open Data Commons licence, is permissive.
COPYLEFT = re.compile(r"ODbL|open database licen[cs]e|share.?alike|CC[ -]BY[ -]SA", re.I)

# SPDX identifiers that permit redistribution and commercial use without a
# share-alike obligation. schemas/manifest.schema.json carries the same list
# as the `license` enum; wgj.schema checks the two agree.
ALLOWED: frozenset[str] = frozenset(ident for _, ident in PERMISSIVE)

# Where each licence's text lives, for the catalog's schema.org markup.
URLS: dict[str, str] = {
    "public-domain": "https://creativecommons.org/publicdomain/mark/1.0/",
    "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC-BY-3.0-IGO": "https://creativecommons.org/licenses/by/3.0/igo/",
    "CC-BY-3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC-BY-2.5": "https://creativecommons.org/licenses/by/2.5/",
    "Etalab-2.0": "https://spdx.org/licenses/etalab-2.0.html",
    "OGL-Canada-2.0": "https://open.canada.ca/en/open-government-licence-canada",
    "OGL-UK-3.0": "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
    "DL-DE-BY-2.0": "https://www.govdata.de/dl-de/by-2-0",
    "ODC-By-1.0": "https://opendatacommons.org/licenses/by/1.0/",
    "SG-ODL-1.0": "https://data.gov.sg/open-data-licence",
}


def spdx(license_text: str) -> str | None:
    """Map geoBoundaries' free-text licence onto an SPDX id, or None."""
    if not license_text or COPYLEFT.search(license_text):
        return None
    for pattern, ident in PERMISSIVE:
        if pattern.search(license_text):
            return ident
    return None


def rollup(licenses: list[str]) -> tuple[str, list[str] | None]:
    """The country-level licence derived from its datasets.

    A single licence is stated as such; several become ("mixed", [sorted]).
    A territory whose only dataset is a public-domain outline must not read
    as CC BY, and several countries mix licences across levels — Cameroon's
    ADM1 is CC BY 3.0 and its ADM2 CC BY 4.0.
    """
    distinct = sorted(set(licenses))
    if len(distinct) == 1:
        return distinct[0], None
    return "mixed", distinct


def summarise_licences(manifest: dict) -> None:
    """Restate the manifest's country-level licence from its datasets' ones."""
    licenses = [d["license"] for d in manifest["datasets"] if d.get("license")]
    if not licenses:
        return
    source = manifest["source"]
    source["license"], mixed = rollup(licenses)
    source.pop("licenses", None)
    if mixed:
        source["licenses"] = mixed
