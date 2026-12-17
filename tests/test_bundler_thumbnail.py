"""Bundler loading splash must not ship on deployed HTML pages."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

HTML_PATHS = [
    ROOT / page if lang == "fr" else ROOT / lang / page
    for page in bs.PAGES
    for lang in ("fr", "en", "no")
]


def test_bundler_thumbnail_removed_from_all_bundles():
    assert len(HTML_PATHS) == 18
    for path in HTML_PATHS:
        assert path.is_file(), f"missing bundle {path}"
        text = path.read_text(encoding="utf-8")
        assert "__bundler_thumbnail" not in text, path.name
        loader = text.split("<noscript>", 1)[0]
        assert "background: #faf9f5" not in loader, path.name


def test_shell_loader_keeps_dark_background():
    for path in HTML_PATHS:
        text = path.read_text(encoding="utf-8")
        loader = text.split("<noscript>", 1)[0]
        if "cherche-en-corps" in path.name:
            assert "background: #000" in loader, path
        else:
            assert "background: #08090c" in loader, path