"""French copy polish: no em dashes outside preserved Ouili agenda rows."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

FR_PAGES = [
    "index.html",
    "cherche-en-corps.html",
    "fleur.html",
    "windows.html",
    "ateliers.html",
    "contact.html",
]

AGENDA_MARKERS = ("Le Chaplin — Mantes-la-Jolie", "Festival « Sur quel pied danser » — Le Chaplin")

def test_fr_native_contact_intro():
    _, template = bs.parse_bundle((ROOT / "contact.html").read_text(encoding="utf-8"))
    assert "nous répondons rapidement" in template


def test_fr_teaser_labels_use_comma_not_em_dash():
    _, index_t = bs.parse_bundle((ROOT / "index.html").read_text(encoding="utf-8"))
    assert "▶ Cherche en Corps, teaser" in index_t
    _, cherche_t = bs.parse_bundle((ROOT / "cherche-en-corps.html").read_text(encoding="utf-8"))
    assert 'title="Cherche en Corps, teaser"' in cherche_t


def test_agenda_still_has_ouili_em_dash_venues():
    _, template = bs.parse_bundle((ROOT / "index.html").read_text(encoding="utf-8"))
    assert bs.HOMEPAGE_AGENDA_ROWS_OUILI in template
    for marker in AGENDA_MARKERS:
        assert marker in template


def test_fr_native_replacements_on_deployed_pages():
    checks = [
        ("index.html", "photo et vidéo : une équipe"),
        ("cherche-en-corps.html", "Une quête de sens dans un monde en mouvement."),
        ("cherche-en-corps.html", "« encore » : l'exploration"),
        ("cherche-en-corps.html", "captation intégrale"),
        ("contact.html", "nous répondons rapidement"),
        ("windows.html", "en noir de scène"),
        ("ateliers.html", "Dites-nous ce que vous imaginez :"),
    ]
    for page, needle in checks:
        _, template = bs.parse_bundle((ROOT / page).read_text(encoding="utf-8"))
        assert needle in template, f"missing native FR copy {needle!r} in {page}"