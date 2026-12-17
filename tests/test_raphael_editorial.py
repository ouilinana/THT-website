"""Raphaël-approved FR editorial copy and WINDOWS creation year."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402


def test_cherche_fr_editorial():
    _, t = bs.parse_bundle((ROOT / "cherche-en-corps.html").read_text(encoding="utf-8"))
    assert "Elle accueille l'incertitude" in t
    assert "Similarité-Différence" in t
    assert "qu'ils créent leur façon d'appréhender" in t
    assert "surprendre le public" in t
    assert "Pour une date isolée." in t
    assert "Différentialité" not in t


def test_ateliers_fr_editorial():
    _, t = bs.parse_bundle((ROOT / "ateliers.html").read_text(encoding="utf-8"))
    assert "temps de pratique et d'échange" in t
    assert "tarif dégressif s'applique dès deux activités" in t


def test_windows_creation_year_not_performance_date():
    for rel in ("windows.html", "en/windows.html", "no/windows.html"):
        _, t = bs.parse_bundle((ROOT / rel).read_text(encoding="utf-8"))
        assert "Création 2025" in t or "2025 creation" in t or "A 2025 creation" in t
        assert "Création 2024" not in t
        assert "A 2024 creation" not in t
    _, fr = bs.parse_bundle((ROOT / "windows.html").read_text(encoding="utf-8"))
    assert "GROOV'On, Les Mureaux, 2024" in fr


def test_windows_fr_scenography_line():
    _, t = bs.parse_bundle((ROOT / "windows.html").read_text(encoding="utf-8"))
    assert "énergie des danseurs" in t
    assert "performative des danseurs" not in t


def test_fr_newsletter_subtitle_spacing():
    _, t = bs.parse_bundle((ROOT / "index.html").read_text(encoding="utf-8"))
    assert "Dates, créations, battles : quelques mails par saison." in t