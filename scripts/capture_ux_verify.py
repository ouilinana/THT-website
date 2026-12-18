#!/usr/bin/env python3
"""Capture before/after UX verification shots (headless Chromium)."""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/opt/cursor/artifacts/tht-ux-verify")
OUT.mkdir(parents=True, exist_ok=True)

VIEWPORTS = [
    ("1920x1080", 1920, 1080),
    ("1440x900", 1440, 900),
    ("1024x768", 1024, 768),
    ("390x844", 390, 844),
]

SHOTS = [
    ("home", "/"),
    ("cherche-fr", "/cherche-en-corps"),
    ("windows", "/windows"),
    ("fleur", "/fleur"),
    ("ateliers", "/ateliers"),
    ("contact", "/contact"),
]


def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for vp_name, w, h in VIEWPORTS:
            page = browser.new_page(viewport={"width": w, "height": h})
            for slug, path in SHOTS:
                page.goto(BASE + path, wait_until="load", timeout=120_000)
                page.wait_for_selector("[data-screen-label]", timeout=90_000)
                if w <= 1099:
                    page.wait_for_selector(".tht-menu-btn", timeout=30_000)
                page.wait_for_timeout(400)
                out = OUT / f"{slug}_{vp_name}.png"
                page.screenshot(path=str(out), full_page=vp_name != "390x844")
                print("wrote", out)
            page.close()
        browser.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())