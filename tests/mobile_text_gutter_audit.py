"""Backward-compatible exports for text gutter audits."""
from __future__ import annotations

from guardrails.paths import ALL_EIGHTEEN_PATHS
from guardrails.text_gutter import text_gutter_audit_js

MOBILE_GUTTER_MIN_LEFT = 14
MOBILE_GUTTER_MAX_RIGHT = 376

ALL_EIGHTEEN_MOBILE_PATHS = ALL_EIGHTEEN_PATHS
MOBILE_TEXT_GUTTER_AUDIT_JS = text_gutter_audit_js(MOBILE_GUTTER_MIN_LEFT)