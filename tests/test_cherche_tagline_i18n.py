"""Cherche en Corps tagline and Norwegian body copy."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

TAGLINE = {
    "fr": "Une quête de sens dans un monde en mouvement.",
    "en": "A search for meaning in a world in motion.",
    "no": "En søken etter mening i en verden i bevegelse.",
}

PATHS = {
    "fr": ROOT / "cherche-en-corps.html",
    "en": ROOT / "en" / "cherche-en-corps.html",
    "no": ROOT / "no" / "cherche-en-corps.html",
}

EN_LEFTOVER = re.compile(
    r"(What are we looking for|The title plays on|Attraction-Repulsion; Similarity)"
)


def test_cherche_tagline_all_locales():
    for lang, path in PATHS.items():
        _, template = bs.parse_bundle(path.read_text(encoding="utf-8"))
        assert TAGLINE[lang] in template
        assert "joy" not in template.lower()
        assert "joie" not in template
        if lang == "no":
            assert "glede" not in template


def test_no_cherche_has_no_english_body_paragraphs():
    _, template = bs.parse_bundle(PATHS["no"].read_text(encoding="utf-8"))
    assert not EN_LEFTOVER.search(template)
    assert "Hva leter vi etter?" in template
    assert "Tittelen leker med" in template