"""Static SEO, sitemap, deploy paths, and asset cache-bust consistency."""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

from guardrails.paths import ALL_EIGHTEEN_PATHS  # noqa: E402

MAIN_HTML = [
    "index.html",
    "cherche-en-corps.html",
    "fleur.html",
    "windows.html",
    "ateliers.html",
    "contact.html",
]

LOCALES = [("", ROOT), ("en", ROOT / "en"), ("no", ROOT / "no")]

EXPECTED_SITEMAP_PATHS = {
    "https://trois-heures-trente.com/",
    "https://trois-heures-trente.com/en/",
    "https://trois-heures-trente.com/no/",
    "https://trois-heures-trente.com/cherche-en-corps",
    "https://trois-heures-trente.com/en/cherche-en-corps",
    "https://trois-heures-trente.com/no/cherche-en-corps",
    "https://trois-heures-trente.com/fleur",
    "https://trois-heures-trente.com/en/fleur",
    "https://trois-heures-trente.com/no/fleur",
    "https://trois-heures-trente.com/windows",
    "https://trois-heures-trente.com/en/windows",
    "https://trois-heures-trente.com/no/windows",
    "https://trois-heures-trente.com/ateliers",
    "https://trois-heures-trente.com/en/ateliers",
    "https://trois-heures-trente.com/no/ateliers",
    "https://trois-heures-trente.com/contact",
    "https://trois-heures-trente.com/en/contact",
    "https://trois-heures-trente.com/no/contact",
}


def _bundle_template(html_path: Path) -> str:
    _, template = bs.parse_bundle(html_path.read_text(encoding="utf-8"))
    return template


def test_all_bundles_have_seo_shell_meta():
    for page in MAIN_HTML:
        for _lang, base in LOCALES:
            html_path = (base / page) if base.name else (ROOT / page)
            shell = html_path.read_text(encoding="utf-8")
            assert re.search(r"<title>[^<]{8,}</title>", shell), f"{html_path}: missing title"
            assert 'name="description"' in shell, page
            assert 'rel="canonical"' in shell, page
            assert 'hreflang="fr"' in shell, page
            assert 'hreflang="en"' in shell, page
            assert 'hreflang="nb"' in shell, page
            assert 'hreflang="x-default"' in shell, page


def test_sitemap_lists_all_eighteen_routes():
    tree = ET.parse(ROOT / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = {el.text for el in tree.findall(".//sm:loc", ns) if el.text}
    assert EXPECTED_SITEMAP_PATHS.issubset(locs)


def test_robots_references_sitemap():
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    assert "Sitemap:" in robots
    assert "sitemap.xml" in robots


def test_site_ux_cache_bust_consistent():
    css = bs.SITE_UX_CSS_HREF
    js = bs.SITE_UX_JS_SRC
    for page in MAIN_HTML:
        for _lang, base in LOCALES:
            html_path = (base / page) if base.name else (ROOT / page)
            template = _bundle_template(html_path)
            assert template.count(css) == 1, f"{html_path}: css refs {template.count(css)}"
            assert template.count(js) == 1, f"{html_path}: js refs {template.count(js)}"
            assert css in template and js in template


def test_route_paths_match_sitemap_set():
    assert len(ALL_EIGHTEEN_PATHS) == 18
    assert len(EXPECTED_SITEMAP_PATHS) == 18