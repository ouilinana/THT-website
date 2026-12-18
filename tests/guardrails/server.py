"""Static site server helpers for Playwright guardrails."""
from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

LOCAL = os.environ.get("THT_TEST_BASE_URL", "http://127.0.0.1:8080")


def server_reachable(url: str | None = None) -> bool:
    target = url or LOCAL
    try:
        subprocess.run(
            ["curl", "-sf", "-o", "/dev/null", f"{target}/"],
            timeout=5,
            check=True,
        )
        return True
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, FileNotFoundError):
        return False


def start_ci_caddy() -> subprocess.Popen[bytes]:
    env = os.environ.copy()
    env.setdefault("CI_SITE_ROOT", str(ROOT))
    return subprocess.Popen(
        ["caddy", "run", "--config", str(ROOT / "Caddyfile.ci"), "--adapter", "caddyfile"],
        cwd=ROOT,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def wait_for_server(url: str, attempts: int = 40, delay: float = 0.25) -> None:
    for _ in range(attempts):
        if server_reachable(url):
            return
        time.sleep(delay)
    raise RuntimeError(f"Static server not reachable at {url}")


def wait_for_page_ready(
    page,
    path: str,
    *,
    need_menu: bool = False,
    timeout_ms: int = 90_000,
) -> None:
    page.goto(LOCAL + path, wait_until="load", timeout=120_000)
    page.wait_for_selector("[data-screen-label]", timeout=timeout_ms)
    if not need_menu:
        page.wait_for_timeout(600)
        return
    page.wait_for_function(
        "() => !!document.querySelector('.tht-menu-btn')",
        timeout=timeout_ms,
    )