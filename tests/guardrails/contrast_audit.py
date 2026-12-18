"""WCAG contrast ratio audits in the browser."""
from __future__ import annotations

CONTRAST_AUDIT_JS = """() => {
  const root = document.querySelector('[data-screen-label]');
  if (!root) return { err: 'no root', violations: [] };

  function visible(el) {
    if (!el) return false;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || r.bottom < 0 || r.top > window.innerHeight) return false;
    return true;
  }

  function parseRgb(css) {
    const m = css.match(/rgba?\\(\\s*([\\d.]+)\\s*,\\s*([\\d.]+)\\s*,\\s*([\\d.]+)/);
    if (!m) return null;
    const a = css.includes('rgba')
      ? parseFloat(css.split(',').pop().trim().replace(')', ''))
      : 1;
    return { r: +m[1], g: +m[2], b: +m[3], a: Number.isFinite(a) ? a : 1 };
  }

  function blend(fg, bg) {
    const a = fg.a + bg.a * (1 - fg.a);
    if (a <= 0) return bg;
    return {
      r: (fg.r * fg.a + bg.r * bg.a * (1 - fg.a)) / a,
      g: (fg.g * fg.a + bg.g * bg.a * (1 - fg.a)) / a,
      b: (fg.b * fg.a + bg.b * bg.a * (1 - fg.a)) / a,
      a,
    };
  }

  function relLum(c) {
    const ch = [c.r, c.g, c.b].map((v) => {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2];
  }

  function contrast(fg, bg) {
    const l1 = relLum(fg);
    const l2 = relLum(bg);
    const hi = Math.max(l1, l2);
    const lo = Math.min(l1, l2);
    return (hi + 0.05) / (lo + 0.05);
  }

  function effectiveBg(el) {
    let cur = { r: 255, g: 255, b: 255, a: 0 };
    let node = el;
    while (node && node !== document.documentElement) {
      const bg = parseRgb(getComputedStyle(node).backgroundColor);
      if (bg && bg.a > 0) cur = blend(bg, cur);
      if (cur.a > 0.95) break;
      node = node.parentElement;
    }
    if (cur.a < 0.05) cur = { r: 0, g: 0, b: 0, a: 1 };
    return cur;
  }

  function inHiddenDrawer(el) {
    const d = el.closest('.tht-nav-drawer');
    return d && d.hasAttribute('hidden');
  }

  function skipText(parent, rect) {
    if (rect.left < -50) return true;
    const t = (parent.textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase();
    if (t === 'leave blank') return true;
    return false;
  }

  const violations = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const text = (node.textContent || '').replace(/\\s+/g, ' ').trim();
    if (text.length < 3) continue;
    const parent = node.parentElement;
    if (!parent || !visible(parent) || inHiddenDrawer(parent)) continue;
    if (parent.closest('script, style, noscript, img')) continue;

    const range = document.createRange();
    range.selectNodeContents(node);
    const rect = range.getBoundingClientRect();
    if (rect.width < 1 || rect.height < 1) continue;
    if (skipText(parent, rect)) continue;

    const cs = getComputedStyle(parent);
    const fg = parseRgb(cs.color);
    if (!fg || fg.a < 0.1) continue;
    const bg = effectiveBg(parent);
    const ratio = contrast(
      { ...fg, a: 1 },
      { r: bg.r, g: bg.g, b: bg.b, a: 1 }
    );
    const fs = parseFloat(cs.fontSize) || 16;
    const fw = parseInt(cs.fontWeight, 10) || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 600);
    const need = large ? 3.0 : 4.5;
    if (ratio + 1e-6 < need) {
      violations.push({
        snippet: text.slice(0, 48),
        ratio: Math.round(ratio * 100) / 100,
        need,
        fg: cs.color,
        bg: `rgb(${bg.r | 0},${bg.g | 0},${bg.b | 0})`,
        fs,
      });
    }
  }
  return { violations: violations.slice(0, 40) };
}"""