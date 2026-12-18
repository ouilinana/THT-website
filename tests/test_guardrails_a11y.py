"""Accessibility guardrails: contrast and readable body type."""
from __future__ import annotations

import pytest

from guardrails.contrast_audit import CONTRAST_AUDIT_JS
from guardrails.paths import ALL_EIGHTEEN_PATHS
from guardrails.server import wait_for_page_ready

pytest.importorskip("playwright.sync_api")
from playwright.sync_api import sync_playwright  # noqa: E402


@pytest.mark.parametrize("width", [390, 1920])
def test_wcag_contrast_all_routes(width: int):
    failures: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": 900})
        for path in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, path, need_menu=False)
            page.wait_for_timeout(300)
            result = page.evaluate(CONTRAST_AUDIT_JS)
            for row in result.get("violations", []):
                failures.append(
                    f"{path}@{width}: ratio {row['ratio']}:1 < {row['need']} "
                    f"\"{row['snippet']}\" fg={row['fg']} bg={row['bg']}"
                )
        browser.close()
    assert not failures, "Contrast failures:\n" + "\n".join(failures[:35])


def test_body_text_minimum_font_size_390():
    failures: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844})
        for path in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, path, need_menu=False)
            bad = page.evaluate(
                """() => {
                  const hits = [];
                  const root = document.querySelector('[data-screen-label]');
                  for (const p of root.querySelectorAll('p')) {
                    const d = p.closest('.tht-nav-drawer');
                    if (d && d.hasAttribute('hidden')) continue;
                    const cs = getComputedStyle(p);
                    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
                    if (!p.offsetParent) continue;
                    const fs = parseFloat(cs.fontSize);
                    const text = (p.textContent || '').replace(/\\s+/g, ' ').trim();
                    if (text.length < 24) continue;
                    if (fs > 0 && fs < 14) hits.push(text.slice(0, 50));
                  }
                  return hits.slice(0, 5);
                }"""
            )
            for snippet in bad:
                failures.append(f"{path}: body font <14px \"{snippet}\"")
        browser.close()
    assert not failures, "\n".join(failures)