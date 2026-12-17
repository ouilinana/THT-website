"""At 390px viewport, bundled pages must not overflow horizontally."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MOBILE_W = 390

PAGES = [
    "/",
    "/en/",
    "/no/",
    "/cherche-en-corps",
    "/en/cherche-en-corps",
    "/no/cherche-en-corps",
    "/fleur",
    "/en/fleur",
    "/no/fleur",
    "/windows",
    "/en/windows",
    "/no/windows",
    "/ateliers",
    "/en/ateliers",
    "/no/ateliers",
    "/contact",
    "/en/contact",
    "/no/contact",
]

LOCAL = os.environ.get("THT_TEST_BASE_URL", "http://127.0.0.1:8080")


def _server_reachable() -> bool:
    try:
        subprocess.run(
            ["curl", "-sf", "-o", "/dev/null", f"{LOCAL}/"],
            timeout=5,
            check=True,
        )
        return True
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, FileNotFoundError):
        return False


@pytest.mark.skipif(not _server_reachable(), reason="local Caddy on :8080 required")
def test_mobile_scroll_width_within_viewport():
    pytest.importorskip("playwright.sync_api")
    from playwright.sync_api import sync_playwright

    overflows: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": MOBILE_W, "height": 844})
        for path in PAGES:
            page.goto(LOCAL + path, wait_until="load", timeout=120_000)
            page.wait_for_selector("[data-screen-label]", timeout=120_000)
            sw = page.evaluate("() => document.documentElement.scrollWidth")
            if sw > MOBILE_W:
                overflows.append(f"{path}: scrollWidth={sw}")
            if path.rstrip("/") in ("/en", ""):
                h1_px = page.evaluate(
                    """() => {
                      const root = document.querySelector('[data-screen-label]');
                      const h1 = root?.querySelector('h1');
                      return h1 ? parseFloat(getComputedStyle(h1).fontSize) : null;
                    }"""
                )
                if h1_px is None or h1_px > 80:
                    overflows.append(f"{path}: hero h1 font-size={h1_px}px (expected <=80)")
        browser.close()
    assert not overflows, "horizontal overflow at 390px:\n" + "\n".join(overflows)