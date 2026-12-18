"""Layout guardrails: gutters, overflow, header, Fleur (18 routes × viewports)."""
from __future__ import annotations

import pytest

from guardrails.paths import ALL_EIGHTEEN_PATHS, GUTTER_PX, VIEWPORT_LAYOUT
from guardrails.server import LOCAL, wait_for_page_ready
from guardrails.text_gutter import text_gutter_audit_js

pytest.importorskip("playwright.sync_api")
from playwright.sync_api import sync_playwright  # noqa: E402


def _open(browser, width: int, height: int):
    return browser.new_page(viewport={"width": width, "height": height})


@pytest.mark.parametrize("width,height", [(390, 844), (1024, 768)])
def test_text_gutters_all_routes(width: int, height: int):
    failures: list[str] = []
    js = text_gutter_audit_js(GUTTER_PX)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, width, height)
        need_menu = width <= 1099
        for path in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, path, need_menu=need_menu)
            page.wait_for_timeout(400)
            result = page.evaluate(js)
            for row in result.get("violations", []):
                sides = []
                if row["badLeft"]:
                    sides.append(f"left={row['left']}")
                if row["badRight"]:
                    sides.append(f"right={row['right']}")
                failures.append(
                    f"{path}@{width}: [{', '.join(sides)}] \"{row['snippet']}\""
                )
        browser.close()
    assert not failures, "Text gutter violations:\n" + "\n".join(failures[:40])


@pytest.mark.parametrize("vp_name,width,height", VIEWPORT_LAYOUT)
def test_no_horizontal_overflow(vp_name: str, width: int, height: int):
    overflows: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, width, height)
        for path in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, path, need_menu=width <= 1099)
            sw, iw = page.evaluate(
                "() => [document.documentElement.scrollWidth, window.innerWidth]"
            )
            if sw > iw:
                overflows.append(f"{path} ({vp_name}): scrollWidth={sw} > innerWidth={iw}")
        browser.close()
    assert not overflows, "\n".join(overflows)


def test_desktop_container_cap_1920():
    paths = ["/", "/cherche-en-corps", "/windows", "/fleur", "/ateliers", "/contact"]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, 1920, 1080)
        for path in paths:
            wait_for_page_ready(page, path, need_menu=False)
            m = page.evaluate(
                """() => {
                  const el = document.querySelector('[data-screen-label]');
                  const r = el.getBoundingClientRect();
                  const cs = getComputedStyle(el);
                  return { width: r.width, left: r.left, maxWidth: cs.maxWidth };
                }"""
            )
            assert m["maxWidth"] == "1400px", f"{path}: maxWidth={m['maxWidth']}"
            assert m["width"] <= 1440, f"{path}: width={m['width']}"
            assert 200 <= m["left"] <= 400, f"{path}: left={m['left']}"
        browser.close()


@pytest.mark.parametrize("width", [390, 1024])
def test_compact_header_and_hidden_desktop_nav(width: int):
    failures: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, width, 844 if width < 500 else 768)
        for path in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, path, need_menu=True)
            state = page.evaluate(
                """() => {
                  const header = document.querySelector(
                    'div[style*="position:sticky"], div[style*="position: sticky"]'
                  );
                  if (!header) return { err: 'no header' };
                  const nav = header.querySelector(':scope > div');
                  const booking = [...header.querySelectorAll('a, span')]
                    .find(e => /booking/i.test(e.textContent || ''));
                  const btn = header.querySelector('.tht-menu-btn');
                  const btnBox = btn ? btn.getBoundingClientRect() : null;
                  const headerBox = header.getBoundingClientRect();
                  return {
                    navShown: nav && getComputedStyle(nav).display !== 'none',
                    bookingShown: booking && booking.offsetParent !== null,
                    headerH: headerBox.height,
                    btnVisible: !!(btn && btn.offsetParent),
                    btnTop: btnBox ? btnBox.top : null,
                    btnRight: btnBox ? btnBox.right : null,
                    vw: window.innerWidth,
                  };
                }"""
            )
            if state.get("err"):
                failures.append(f"{path}: {state['err']}")
                continue
            if state.get("navShown"):
                failures.append(f"{path}: desktop nav visible")
            if state.get("bookingShown"):
                failures.append(f"{path}: booking visible in header")
            if state.get("headerH", 99) > 72:
                failures.append(f"{path}: header {state['headerH']}px")
            if not state.get("btnVisible"):
                failures.append(f"{path}: menu button missing")
            if state.get("btnTop") is not None and state["btnTop"] < 0:
                failures.append(f"{path}: menu clipped top")
            if state.get("btnRight") is not None and state["btnRight"] > state["vw"]:
                failures.append(f"{path}: menu clipped right")
        browser.close()
    assert not failures, "\n".join(failures[:30])


def test_mobile_drawer_opens_with_links():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, 390, 844)
        for path in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, path, need_menu=True)
            page.click(".tht-menu-btn")
            opened = page.evaluate(
                """() => {
                  const d = document.querySelector('.tht-nav-drawer');
                  const links = d ? d.querySelectorAll('a[href]').length : 0;
                  return {
                    hidden: d ? d.hasAttribute('hidden') : true,
                    links,
                  };
                }"""
            )
            assert not opened["hidden"], f"{path}: drawer still hidden"
            assert opened["links"] >= 3, f"{path}: drawer links={opened['links']}"
            page.keyboard.press("Escape")
        browser.close()


def test_desktop_nav_visible_1920():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, 1920, 1080)
        for path in ("/", "/fleur", "/cherche-en-corps"):
            wait_for_page_ready(page, path, need_menu=False)
            state = page.evaluate(
                """() => {
                  const header = document.querySelector(
                    'div[style*="position:sticky"], div[style*="position: sticky"]'
                  );
                  const btn = document.querySelector('.tht-menu-btn');
                  const nav = header && header.querySelector(':scope > div');
                  const navLinks = nav ? nav.querySelectorAll('a[href]').length : 0;
                  return {
                    btnGone: !btn || getComputedStyle(btn).display === 'none' || !btn.offsetParent,
                    navShown: nav && getComputedStyle(nav).display !== 'none',
                    navLinks,
                  };
                }"""
            )
            assert state["navShown"], f"{path}: desktop nav hidden"
            assert state["navLinks"] >= 4, f"{path}: nav link count"
        browser.close()


@pytest.mark.parametrize("path", ["/fleur", "/en/fleur", "/no/fleur"])
def test_fleur_mobile_layout(path: str):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = _open(browser, 390, 844)
        wait_for_page_ready(page, path, need_menu=True)
        layout = page.evaluate(
            """() => {
              const root = document.querySelector('[data-screen-label]');
              const hero = root.querySelector('div[style*="aspect-ratio"]');
              const h1 = hero && hero.querySelector('h1');
              const partners = hero && hero.querySelector('div:has(img[src*="logo-le-sax"])');
              let overlap = false;
              if (h1 && partners) {
                const a = h1.getBoundingClientRect();
                const b = partners.getBoundingClientRect();
                overlap = !(a.bottom <= b.top + 1 || b.bottom <= a.top + 1);
              }
              const car = document.querySelector('.fleur-car');
              const carCs = car ? getComputedStyle(car) : null;
              return {
                overlap,
                flexDirection: carCs ? carCs.flexDirection : null,
                carH: car ? car.getBoundingClientRect().height : 9999,
              };
            }"""
        )
        assert not layout["overlap"], f"{path}: partners overlap FLEUR title"
        assert layout["flexDirection"] == "row"
        assert layout["carH"] < 500
        browser.close()