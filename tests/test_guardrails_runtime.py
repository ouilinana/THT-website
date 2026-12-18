"""Runtime guardrails: console, network, images, internal links."""
from __future__ import annotations

import re
from urllib.parse import urlparse

import pytest

from guardrails.paths import ALL_EIGHTEEN_PATHS
from guardrails.server import LOCAL, wait_for_page_ready

pytest.importorskip("playwright.sync_api")
from playwright.sync_api import sync_playwright  # noqa: E402

_ORIGIN = urlparse(LOCAL).netloc
_ALLOWED_CONSOLE = re.compile(
    r"(React DevTools|favicon|posthog|googletagmanager|google-analytics|cloudflareinsights|youtube|googlevideo)",
    re.I,
)


@pytest.mark.parametrize("path", ALL_EIGHTEEN_PATHS)
def test_no_console_or_page_errors(path: str):
    console_errors: list[str] = []
    page_errors: list[str] = []
    failed_requests: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844})

        def on_console(msg):
            if msg.type != "error":
                return
            text = msg.text or ""
            if _ALLOWED_CONSOLE.search(text):
                return
            console_errors.append(text[:200])

        def on_pageerror(err):
            page_errors.append(str(err)[:200])

        def on_response(resp):
            try:
                if urlparse(resp.url).netloc != _ORIGIN:
                    return
                if resp.request.resource_type not in ("document", "script", "stylesheet", "image", "font", "fetch", "xhr"):
                    return
                if resp.status >= 400:
                    failed_requests.append(f"{resp.status} {resp.url}")
            except Exception:
                pass

        page.on("console", on_console)
        page.on("pageerror", on_pageerror)
        page.on("response", on_response)

        wait_for_page_ready(page, path, need_menu=False)
        page.wait_for_timeout(1200)

        broken_imgs = page.evaluate(
            """() => {
              const hits = [];
              for (const img of document.querySelectorAll('img')) {
                if (getComputedStyle(img).display === 'none' || !img.offsetParent) continue;
                if (!img.complete || img.naturalWidth === 0) {
                  hits.push(img.getAttribute('src') || '(no src)');
                }
              }
              return hits.slice(0, 8);
            }"""
        )
        browser.close()

    assert not page_errors, f"{path}: pageerror {page_errors}"
    assert not console_errors, f"{path}: console.error {console_errors}"
    assert not failed_requests, f"{path}: HTTP failures {failed_requests}"
    assert not broken_imgs, f"{path}: broken images {broken_imgs}"


def test_internal_links_resolve():
    failures: list[str] = []
    seen: set[str] = set()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(base_url=LOCAL)
        page = context.new_page()
        page.set_viewport_size({"width": 390, "height": 844})

        for route in ALL_EIGHTEEN_PATHS:
            wait_for_page_ready(page, route, need_menu=False)
            hrefs = page.evaluate(
                """() => [...document.querySelectorAll('a[href]')]
                  .map(a => a.getAttribute('href'))
                  .filter(h => h && h.startsWith('/') && !h.startsWith('//'))
                """
            )
            for href in hrefs:
                clean = href.split("#")[0] or href
                if clean in seen:
                    continue
                seen.add(clean)
                try:
                    resp = context.request.get(clean, max_redirects=5, timeout=30_000)
                    if resp.status >= 400:
                        failures.append(f"{clean} -> {resp.status} (from {route})")
                except Exception as exc:
                    failures.append(f"{clean} failed: {exc} (from {route})")

        browser.close()

    assert not failures, "Broken internal links:\n" + "\n".join(failures[:40])