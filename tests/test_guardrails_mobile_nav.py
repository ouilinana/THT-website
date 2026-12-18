"""Strict mobile nav: script must load without test-side injection."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from guardrails.paths import ALL_EIGHTEEN_PATHS  # noqa: E402
from guardrails.server import LOCAL, wait_for_page_ready  # noqa: E402
import build_site as bs  # noqa: E402

pytest.importorskip("playwright.sync_api")
from playwright.sync_api import sync_playwright  # noqa: E402

_HOME_PATHS = ("/", "/en/", "/no/")
_VIEWPORTS = ((390, 844), (1024, 768))


@pytest.mark.parametrize("path", ALL_EIGHTEEN_PATHS)
@pytest.mark.parametrize("width,height", _VIEWPORTS)
def test_mobile_nav_script_request_succeeds(path: str, width: int, height: int):
    need_menu = width <= 1099
    nav_hits: list[int] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height})

        def on_response(resp):
            if "tht-mobile-nav.js" in resp.url and resp.request.resource_type == "script":
                nav_hits.append(resp.status)

        page.on("response", on_response)
        wait_for_page_ready(page, path, need_menu=need_menu)
        browser.close()

    if not need_menu:
        return
    assert nav_hits, f"{path}@{width}: tht-mobile-nav.js was never requested"
    assert all(s == 200 for s in nav_hits), f"{path}@{width}: script status {nav_hits}"


@pytest.mark.parametrize("path", ALL_EIGHTEEN_PATHS)
@pytest.mark.parametrize("width,height", _VIEWPORTS)
def test_mobile_drawer_shows_lang_links(path: str, width: int, height: int):
    if width > 1099:
        pytest.skip("desktop uses inline nav")
    expected_langs = (
        {"fr", "en"}
        if "cherche-en-corps" in path
        else {"fr", "en", "no"}
    )
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height})
        wait_for_page_ready(page, path, need_menu=True)
        page.click(".tht-menu-btn")
        langs = page.evaluate(
            """() => {
              const d = document.querySelector('.tht-nav-drawer');
              if (!d || d.hasAttribute('hidden')) return { open: false, langs: [] };
              const body = (d.textContent || '').toLowerCase();
              const bracket = (body.match(/\\[([^\\]]+)\\]/) || [])[1] || body;
              const codes = ['fr', 'en', 'no'].filter((code) => bracket.includes(code));
              return { open: true, langs: codes };
            }"""
        )
        browser.close()
    assert langs["open"], f"{path}: drawer did not open"
    assert set(langs["langs"]) >= expected_langs, f"{path}: langs {langs['langs']}"


def test_ci_caddyfile_static_headers_match_prod_policy():
    ci = (ROOT / "Caddyfile.ci").read_text(encoding="utf-8")
    prod = (ROOT / "Caddyfile").read_text(encoding="utf-8")
    from security_policy import CONTENT_SECURITY_POLICY, PERMISSIONS_POLICY  # noqa: E402

    def _norm(s: str) -> str:
        return s.replace('\\"', '"')

    assert CONTENT_SECURITY_POLICY in ci, "Caddyfile.ci missing shared CSP"
    assert PERMISSIONS_POLICY in _norm(ci), "Caddyfile.ci missing shared Permissions-Policy"
    assert CONTENT_SECURITY_POLICY in prod
    assert PERMISSIONS_POLICY in _norm(prod)
    for redir in ("/index /", "/en /en/", "/no /no/"):
        assert redir in ci and redir in prod


@pytest.mark.parametrize("path", _HOME_PATHS)
def test_home_mobile_screenshots(path: str):
    """Capture 390px home verification shots after nav works (artifact folder)."""
    out = Path("/opt/cursor/artifacts")
    out.mkdir(parents=True, exist_ok=True)
    slug = path.strip("/").replace("/", "-") or "fr-home"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844})
        wait_for_page_ready(page, path, need_menu=True)
        page.screenshot(path=str(out / f"home-{slug}-390-closed.png"), full_page=True)
        page.click(".tht-menu-btn")
        page.wait_for_timeout(300)
        page.screenshot(path=str(out / f"home-{slug}-390-drawer.png"), full_page=True)
        browser.close()