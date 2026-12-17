"""Cherche page: teaser only, localized contact line."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

CASES = [
    ("fr", ROOT / "cherche-en-corps.html", "Contactez-nous", "/contact", "captation intégrale"),
    ("en", ROOT / "en" / "cherche-en-corps.html", "Contact us", "/en/contact", "full recording"),
    ("no", ROOT / "no" / "cherche-en-corps.html", "Kontakt oss", "/no/contact", "hele opptaket"),
]


def test_cherche_teaser_only_and_contact_line():
    for _lang, path, link, href, snippet in CASES:
        _, template = bs.parse_bundle(path.read_text(encoding="utf-8"))
        embeds = re.findall(r"youtube\.com/embed/[A-Za-z0-9_-]+", template)
        assert len(embeds) == 1, f"{path}: expected 1 embed, got {embeds}"
        assert "TjewwAOC488" in embeds[0]
        assert "K9OICzieSfc" not in template
        assert link in template and href in template and snippet in template
        assert "RÉFÉRENCE · SAN FRANCISCO" not in template
        assert "REFERENCE · SAN FRANCISCO" not in template
        assert ">Vidéos<" not in template and ">Videos<" not in template and ">Videoer<" not in template
        assert "Bruxelles — Centre culturel Bruegel" not in template
        assert "San Francisco — Palace of Fine Arts" not in template
        assert 'iframe src="?rel=' not in template
        interp = re.search(
            r"Les interprètes|The performers|Utøverne",
            template,
            re.IGNORECASE,
        )
        gal = template.find("Galerie") if "Galerie" in template else template.find("Gallery")
        assert interp and gal > interp.start()
        between = template[interp.start() : gal]
        assert not re.search(
            r'aspect-ratio:16/9;background:#000"></div>',
            between,
        ), f"{path}: empty video shell between interpreters and gallery"