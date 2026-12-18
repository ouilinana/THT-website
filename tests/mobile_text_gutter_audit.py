"""Shared JS for mobile horizontal text gutter audits (390px viewport)."""
from __future__ import annotations

MOBILE_GUTTER_MIN_LEFT = 14
MOBILE_GUTTER_MAX_RIGHT = 376

MOBILE_TEXT_GUTTER_AUDIT_JS = """() => {
  const MIN_LEFT = __MIN_LEFT__;
  const MAX_RIGHT = __MAX_RIGHT__;
  const vw = window.innerWidth;
  const root = document.querySelector('[data-screen-label]');
  if (!root) return { err: 'no root', violations: [], allowed: [] };

  function visible(el) {
    if (!el) return false;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 1 && r.height < 1) return false;
    return true;
  }

  function inHiddenDrawer(el) {
    const d = el.closest('.tht-nav-drawer');
    return d && d.hasAttribute('hidden');
  }

  function skipText(parent, rect) {
    if (rect.left < -50 || rect.top < -1000) return true;
    const label = parent.closest('label') || parent;
    const t = (label.textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase();
    if (t === 'leave blank') return true;
    return false;
  }

  function carouselOffscreen(rect, el) {
    const car = el.closest('.fleur-car');
    if (!car) return false;
    if (rect.right < MIN_LEFT || rect.left > MAX_RIGHT) return true;
    const host = el.closest('.fleur-car img, .fleur-car a, .fleur-car > *') || el.parentElement;
    const hr = host ? host.getBoundingClientRect() : rect;
    return hr.right < MIN_LEFT || hr.left > vw;
  }

  function decorativeOutline(el, rect) {
    const h1 = el.closest('h1');
    if (!h1 || !visible(h1)) return false;
    const cs = getComputedStyle(h1);
    const fs = parseFloat(cs.fontSize) || 0;
    if (fs < 48) return false;
    const hl = h1.getBoundingClientRect().left;
    return hl >= MIN_LEFT && rect.left < MIN_LEFT;
  }

  const violations = [];
  const allowed = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const text = (node.textContent || '').replace(/\\s+/g, ' ').trim();
    if (text.length < 2) continue;
    const parent = node.parentElement;
    if (!parent || !visible(parent) || inHiddenDrawer(parent)) continue;
    if (parent.closest('script, style, noscript')) continue;

    const range = document.createRange();
    range.selectNodeContents(node);
    const rects = Array.from(range.getClientRects()).filter(
      (r) => r.width > 0.5 && r.height > 0.5
    );
    if (!rects.length) {
      const br = range.getBoundingClientRect();
      if (br.width > 0.5 && br.height > 0.5) rects.push(br);
    }
    for (const rect of rects) {
      const left = Math.round(rect.left * 10) / 10;
      const right = Math.round(rect.right * 10) / 10;
      const badLeft = left < MIN_LEFT;
      const badRight = right > MAX_RIGHT;
      if (!badLeft && !badRight) continue;
      if (skipText(parent, rect)) continue;
      const snippet = text.slice(0, 56);
      const tag = parent.tagName;
      const reason = carouselOffscreen(rect, parent)
        ? 'carousel_offscreen'
        : decorativeOutline(parent, rect)
          ? 'decorative_outline_title'
          : null;
      const row = { left, right, snippet, tag, badLeft, badRight };
      if (reason) allowed.push({ ...row, reason });
      else violations.push(row);
    }
  }
  return { violations, allowed };
}""".replace("__MIN_LEFT__", str(MOBILE_GUTTER_MIN_LEFT)).replace(
    "__MAX_RIGHT__", str(MOBILE_GUTTER_MAX_RIGHT)
)


ALL_EIGHTEEN_MOBILE_PATHS = [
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