"""MkDocs hook shim: `hooks: [pipeline/mkdocs_hook.py]` in mkdocs.yml.

MkDocs loads hooks by file path, so this file puts the package on sys.path
and re-exports wgj.catalog's hooks. No install step is needed to build the
docs; the catalog code has no dependencies beyond the standard library.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from mkdocs.plugins import event_priority

from wgj.catalog import on_config, on_page_markdown
from wgj.catalog import on_files as _on_files

# After literate-nav, which reads catalog/SUMMARY.md at priority -100.
on_files = event_priority(-200)(_on_files)

__all__ = ["on_config", "on_files", "on_page_markdown"]
