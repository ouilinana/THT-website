"""Ouili homepage agenda must not be collapsed to a single placeholder row."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

_AGENDA_BLOCK = re.compile(
    r'id="agenda".*?</div>\s*</div>\s*<div id="ateliers"',
    re.DOTALL,
)


def _agenda_block(template: str) -> str:
    match = _AGENDA_BLOCK.search(template)
    assert match, "agenda section missing"
    return match.group(0)


def test_fr_home_agenda_keeps_ouili_workshop_and_fleur():
    _, template = bs.parse_bundle((ROOT / "index.html").read_text(encoding="utf-8"))
    agenda = _agenda_block(template)
    assert "15–19.02.27" in agenda or "15-19.02.27" in agenda
    assert "WORKSHOP" in agenda
    assert "12.03.27" in agenda
    assert "FLEUR" in agenda
    assert "Sur quel pied danser" in agenda
    assert "12 mars 2027" not in agenda
    assert agenda.count('padding:14px 0;border-top') >= 2


def test_en_home_agenda_keeps_ouili_rows():
    _, template = bs.parse_bundle((ROOT / "en" / "index.html").read_text(encoding="utf-8"))
    agenda = _agenda_block(template)
    assert "WORKSHOP" in agenda
    assert "12.03.27" in agenda
    assert "FLEUR" in agenda
    assert agenda.count('padding:14px 0;border-top') >= 2


def test_no_home_agenda_mirrors_two_rows():
    _, template = bs.parse_bundle((ROOT / "no" / "index.html").read_text(encoding="utf-8"))
    agenda = _agenda_block(template)
    assert "15–19.02.27" in agenda or "15-19.02.27" in agenda
    assert "WORKSHOP" in agenda
    assert "12.03.27" in agenda
    assert "FLEUR" in agenda
    assert "Sur quel pied danser" in agenda
    assert agenda.count('padding:14px 0;border-top') >= 2