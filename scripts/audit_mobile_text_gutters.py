#!/usr/bin/env python3
"""One-off audit: mobile text gutters on all 18 bundled routes."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "tests"))

from mobile_text_gutter_audit import (  # noqa: E402
    ALL_EIGHTEEN_MOBILE_PATHS,
    MOBILE_TEXT_GUTTER_AUDIT_JS,
)

LOCAL = os.environ.get("THT_TEST_BASE_URL", "http://127.0.0.1:8080")
MOBILE_W = 390

PAGES = ALL_EIGHTEEN_MOBILE_PATHS
AUDIT_JS = MOBILE_TEXT_GUTTER_AUDIT_JS


def main() -> int:
    all_v: list[dict] = []
    all_a: list[dict] = []
    audit = AUDIT_JS
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": MOBILE_W, "height": 844})
        for path in PAGES:
            page.goto(LOCAL + path, wait_until="load", timeout=120_000)
            page.wait_for_selector("[data-screen-label]", timeout=90_000)
            page.wait_for_timeout(800)
            result = page.evaluate(audit)
            for v in result.get("violations", []):
                all_v.append({"page": path, **v})
            for a in result.get("allowed", []):
                all_a.append({"page": path, **a})
        browser.close()

    print(f"Violations: {len(all_v)}")
    for row in all_v:
        sides = []
        if row["badLeft"]:
            sides.append(f"left={row['left']}")
        if row["badRight"]:
            sides.append(f"right={row['right']}")
        print(
            f"  {row['page']}: [{', '.join(sides)}] <{row['tag']}> \"{row['snippet']}\""
        )
    if all_a:
        print(f"Allowed exceptions: {len(all_a)}")
        for row in all_a[:20]:
            print(f"  ({row['reason']}) {row['page']}: \"{row['snippet'][:40]}\"")
    out = Path("/opt/cursor/artifacts/mobile-gutter-violations-before.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"violations": all_v, "allowed": all_a}, indent=2), encoding="utf-8")
    print("wrote", out)
    return 1 if all_v else 0


if __name__ == "__main__":
    raise SystemExit(main())