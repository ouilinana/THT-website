"""Fleur FR bundle copy guard — update checksum only with Ouili's approval."""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402

FLEUR_FR = ROOT / "fleur.html"
CHECKSUM_FILE = ROOT / "tests" / "fixtures" / "fleur_fr_bundle.sha256"


def fleur_fr_template_fingerprint() -> str:
    _, template = bs.parse_bundle(FLEUR_FR.read_text(encoding="utf-8"))
    normalized = re.sub(r"/assets/css/site-ux\.css\?v=\d+", "/assets/css/site-ux.css", template)
    normalized = re.sub(
        r"/assets/js/tht-mobile-nav\.js\?v=\d+",
        "/assets/js/tht-mobile-nav.js",
        normalized,
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def test_fleur_fr_bundle_checksum():
    expected = CHECKSUM_FILE.read_text(encoding="utf-8").strip().split()[0]
    digest = fleur_fr_template_fingerprint()
    assert digest == expected, (
        "Fleur FR template changed (layout/asset-only bumps are OK if fingerprint unchanged). "
        "Do not edit Fleur copy without Ouili; after approval, re-run fingerprint per tests/README.md"
    )