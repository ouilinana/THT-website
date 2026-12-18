"""Pytest hooks: ensure static site is served for Playwright guardrails."""
from __future__ import annotations

import os
from pathlib import Path

import pytest

from guardrails.server import LOCAL, server_reachable, start_ci_caddy, wait_for_server

_caddy_proc = None


@pytest.fixture(scope="session", autouse=True)
def _guardrails_static_site():
    global _caddy_proc
    if server_reachable(LOCAL):
        yield
        return
    if os.environ.get("CI") != "true" and os.environ.get("GUARDRAILS_START_CADDY") != "1":
        yield
        return
    os.environ.setdefault("CI_SITE_ROOT", str(Path(__file__).resolve().parents[1]))
    _caddy_proc = start_ci_caddy()
    try:
        wait_for_server(LOCAL)
        os.environ["THT_TEST_BASE_URL"] = LOCAL
        yield
    finally:
        if _caddy_proc and _caddy_proc.poll() is None:
            _caddy_proc.terminate()
            try:
                _caddy_proc.wait(timeout=5)
            except Exception:
                _caddy_proc.kill()