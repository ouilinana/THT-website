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
_MOBILE = (390, 844)
_HOME_HERO_TAGLINES = {
    "/": ("Faire bouger le regard.", "Questionner nos certitudes."),
    "/en/": ("Move the gaze.", "Question our certainties."),
    "/no/": ("Bevege blikket.", "Utfordre det vi tar for gitt."),
}


def _assert_visible_nonzero(locator, label: str) -> None:
    assert locator.is_visible(), f"{label} not visible"
    box = locator.bounding_box()
    assert box and box["width"] > 0 and box["height"] > 0, f"{label} zero box: {box}"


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
def test_mobile_drawer_nav_links_visible(path: str):
    width, height = _MOBILE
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
        page.wait_for_function(
            "() => { const d = document.querySelector('.tht-nav-drawer');"
            " return d && d.classList.contains('tht-nav-drawer-is-open')"
            " && d.getBoundingClientRect().height > 120; }",
            timeout=30_000,
        )
        drawer = page.locator(".tht-nav-drawer.tht-nav-drawer-is-open")
        box = drawer.bounding_box()
        assert box and box["height"] > 120, f"{path}: drawer height {box}"

        link_audit = drawer.evaluate(
            """(d) => {
              const links = Array.from(d.querySelectorAll('a[href]'))
                .filter((a) => {
                  const h = a.getAttribute('href') || '';
                  return h && !h.startsWith('#') && !/^javascript:/i.test(h);
                });
              return links.map((a) => {
                const r = a.getBoundingClientRect();
                const visible = !!(r.width && r.height) && getComputedStyle(a).display !== 'none';
                return { href: a.getAttribute('href'), w: r.width, h: r.height, visible };
              });
            }"""
        )
        assert len(link_audit) >= 6, f"{path}: expected ≥6 nav links, got {len(link_audit)}"
        for i, item in enumerate(link_audit):
            assert item["visible"], f"{path}: link {item['href']} not visible"
            assert item["w"] > 0 and item["h"] > 0, f"{path}: link {item['href']} zero box"

        drawer_text = drawer.inner_text().lower()
        for code in expected_langs:
            assert code in drawer_text, f"{path}: missing lang {code} in drawer"

        langs = page.evaluate(
            """() => {
              const d = document.querySelector('.tht-nav-drawer:not([hidden])');
              if (!d) return { langs: [] };
              const body = (d.textContent || '').toLowerCase();
              const codes = ['fr', 'en', 'no'].filter((code) => body.includes(code));
              return { langs: codes };
            }"""
        )
        browser.close()

    assert set(langs["langs"]) >= expected_langs, f"{path}: langs {langs['langs']}"


@pytest.mark.parametrize("path", _HOME_PATHS)
def test_home_hero_tagline_visible(path: str):
    line1, line2 = _HOME_HERO_TAGLINES[path]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": _MOBILE[0], "height": _MOBILE[1]})
        wait_for_page_ready(page, path, need_menu=True)
        hero = page.locator('[data-screen-label] h1').first
        _assert_visible_nonzero(hero, f"{path} hero h1")
        text = hero.inner_text()
        assert line1.rstrip(".") in text.replace("\n", " ")
        assert line2.rstrip(".") in text.replace("\n", " ")
        browser.close()


@pytest.mark.parametrize("path", _HOME_PATHS)
def test_home_desktop_no_mobile_chrome(path: str):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        wait_for_page_ready(page, path, need_menu=False)
        assert page.locator(".tht-menu-btn").count() == 0, f"{path}: hamburger on desktop"
        assert page.locator(".tht-nav-drawer").count() == 0, f"{path}: drawer on desktop"
        browser.close()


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
def test_home_screenshots_for_review(path: str):
    """Capture verification shots (artifact folder)."""
    out = Path("/opt/cursor/artifacts")
    out.mkdir(parents=True, exist_ok=True)
    slug = {"/": "fr", "/en/": "en", "/no/": "no"}[path]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        wait_for_page_ready(page, path, need_menu=False)
        page.screenshot(path=str(out / f"home-{slug}-desktop.png"))
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(LOCAL + path, wait_until="load")
        wait_for_page_ready(page, path, need_menu=True)
        if path == "/":
            page.screenshot(path=str(out / "home-fr-mobile-hero.png"), full_page=False)
        page.click(".tht-menu-btn")
        page.wait_for_function(
            "() => document.querySelector('.tht-nav-drawer.tht-nav-drawer-is-open')",
            timeout=30_000,
        )
        page.wait_for_timeout(300)
        fname = {
            "/": "home-fr-mobile-drawer-open.png",
            "/en/": "home-en-mobile-drawer-open.png",
            "/no/": "home-no-mobile-drawer-open.png",
        }[path]
        page.screenshot(path=str(out / fname), full_page=False)
        browser.close()