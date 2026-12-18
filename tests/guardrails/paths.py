"""Canonical routes and viewports for site guardrails."""
from __future__ import annotations

ALL_EIGHTEEN_PATHS: list[str] = [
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

VIEWPORT_LAYOUT: list[tuple[str, int, int]] = [
    ("mobile", 390, 844),
    ("tablet", 1024, 768),
    ("desktop", 1920, 1080),
]

GUTTER_PX = 14