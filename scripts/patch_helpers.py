"""Shared HTML shell / bundler loader patches (imported by build_site)."""

from __future__ import annotations

import re


def upgrade_bundler_responsive_restore(html: str) -> str:
    """Upgrade loaders that already have restoreThtShellSeo but lose #tht-responsive CSS."""
    if "__thtResponsiveCss" in html:
        return html
    if "__thtShellTitle" not in html:
        return html
    html = re.sub(
        r"window\.__thtShellTitle = document\.title \|\| '';\s*"
        r"window\.__thtShellHeadTags = Array\.from\(document\.head\.querySelectorAll\(\s*"
        r"'title, meta\[name=\"description\"\], meta\[name=\"viewport\"\], link\[rel=\"canonical\"\], "
        r"link\[rel=\"alternate\"\], link\[rel=\"icon\"\], meta\[property\^=\"og:\"\], meta\[name\^=\"twitter:\"\], "
        r"script\[type=\"application/ld\+json\"\], style#tht-responsive'\s*\)\)\.map\(\(n\) => n\.cloneNode\(\)\);",
        """window.__thtShellTitle = document.title || '';
    window.__thtResponsiveCss = (function () {
      let css = '';
      for (const node of document.head.querySelectorAll('style#tht-responsive')) {
        const t = (node.textContent || '').trim();
        if (t.length > css.length) css = node.textContent || css;
      }
      return css;
    })();
    window.__thtShellHeadTags = Array.from(document.head.querySelectorAll(
      'title, meta[name="description"], meta[name="viewport"], link[rel="canonical"], link[rel="alternate"], link[rel="icon"], meta[property^="og:"], meta[name^="twitter:"], script[type="application/ld+json"]'
    )).map((n) => n.cloneNode(true));""",
        html,
        count=1,
        flags=re.DOTALL,
    )
    if "window.__thtResponsiveCss" not in html:
        return html
    old_restore = (
        "      for (const node of tags) head.appendChild(node);\n"
        "      if (window.__thtShellLang)"
    )
    new_restore = (
        "      for (const node of tags) head.appendChild(node);\n"
        "      if (window.__thtResponsiveCss) {\n"
        "        const st = document.createElement('style');\n"
        "        st.id = 'tht-responsive';\n"
        "        st.textContent = window.__thtResponsiveCss;\n"
        "        head.appendChild(st);\n"
        "      }\n"
        "      if (window.__thtShellLang)"
    )
    if old_restore in html and new_restore not in html:
        html = html.replace(old_restore, new_restore, 1)
    return html


def patch_bundler_preserve_seo(html: str) -> str:
    html = upgrade_bundler_responsive_restore(html)
    if "__thtShellTitle" in html:
        return html
    needle = "document.documentElement.replaceWith(doc.documentElement);"
    if needle not in html:
        return html
    helper = """
    function restoreThtShellSeo() {
      const tags = window.__thtShellHeadTags;
      if (!tags || !tags.length) return;
      const head = document.head;
      head.querySelectorAll('title, meta[name="description"], meta[name="viewport"], link[rel="canonical"], link[rel="alternate"], link[rel="icon"], meta[property^="og:"], meta[name^="twitter:"], script[type="application/ld+json"], style#tht-responsive').forEach((n) => n.remove());
      for (const node of tags) head.appendChild(node);
      if (window.__thtResponsiveCss) {
        const st = document.createElement('style');
        st.id = 'tht-responsive';
        st.textContent = window.__thtResponsiveCss;
        head.appendChild(st);
      }
      if (window.__thtShellLang) document.documentElement.setAttribute('lang', window.__thtShellLang);
      if (window.__thtShellTitle) {
        document.title = window.__thtShellTitle;
        let t = head.querySelector('title');
        if (!t) { t = document.createElement('title'); head.appendChild(t); }
        t.textContent = window.__thtShellTitle;
      }
    }
"""
    save = """
    window.__thtShellLang = document.documentElement.getAttribute('lang') || '';
    window.__thtShellTitle = document.title || '';
    window.__thtResponsiveCss = (function () {
      let css = '';
      for (const node of document.head.querySelectorAll('style#tht-responsive')) {
        const t = (node.textContent || '').trim();
        if (t.length > css.length) css = node.textContent || css;
      }
      return css;
    })();
    window.__thtShellHeadTags = Array.from(document.head.querySelectorAll(
      'title, meta[name="description"], meta[name="viewport"], link[rel="canonical"], link[rel="alternate"], link[rel="icon"], meta[property^="og:"], meta[name^="twitter:"], script[type="application/ld+json"]'
    )).map((n) => n.cloneNode(true));
"""
    html = html.replace(
        "    const doc = new DOMParser().parseFromString(template, 'text/html');",
        save + helper + "    const doc = new DOMParser().parseFromString(template, 'text/html');",
        1,
    )
    html = html.replace(needle, needle + "\n    restoreThtShellSeo();", 1)
    if "window.Babel.transformScriptTags" in html:
        html = html.replace(
            "      window.Babel.transformScriptTags();\n    }",
            "      window.Babel.transformScriptTags();\n    }\n    restoreThtShellSeo();",
            1,
        )
    # Remove legacy inline restore blocks from earlier passes.
    html = re.sub(
        r"\n    \(function restoreThtShellSeo\(\) \{.*?\}\)\(\);\n",
        "\n",
        html,
        count=1,
        flags=re.DOTALL,
    )
    return html


def patch_bundler_dynamic_scripts(html: str) -> str:
    """Defer on parser-inserted scripts is ignored when re-created after DOMContentLoaded."""
    old = (
        "    const dead = Array.from(document.scripts);\n"
        "    for (const old of dead) {\n"
        "      const s = document.createElement('script');\n"
        "      for (const a of old.attributes) s.setAttribute(a.name, a.value);\n"
        "      s.textContent = old.textContent;"
    )
    new = (
        "    const dead = Array.from(document.scripts);\n"
        "    for (const old of dead) {\n"
        "      const s = document.createElement('script');\n"
        "      for (const a of old.attributes) {\n"
        "        if (a.name === 'defer') continue;\n"
        "        s.setAttribute(a.name, a.value);\n"
        "      }\n"
        "      s.textContent = old.textContent;"
    )
    if old in html and new not in html:
        html = html.replace(old, new, 1)
    ensure_fn = """
    async function ensureThtMobileNav() {
      if (document.querySelector('.tht-menu-btn')) return;
      if (!window.matchMedia('(max-width: 1099px)').matches) return;
      var marker = document.querySelector('script[src*="tht-mobile-nav"]');
      var src = marker && marker.getAttribute('src');
      if (!src) src = '/assets/js/tht-mobile-nav.js?v=6';
      if (src.indexOf('http') !== 0 && src.indexOf('blob:') !== 0) {
        src = new URL(src, location.href).href;
      }
      await new Promise(function (resolve) {
        var s = document.createElement('script');
        s.src = src.split('?')[0] + '?bundler=' + Date.now();
        s.onload = s.onerror = resolve;
        document.body.appendChild(s);
      });
    }
"""
    if "ensureThtMobileNav" not in html:
        dead_needle = "    const dead = Array.from(document.scripts);"
        if dead_needle in html:
            html = html.replace(dead_needle, ensure_fn + dead_needle, 1)
        tail = "    restoreThtShellSeo();\n  } catch (err) {"
        if tail in html:
            html = html.replace(
                tail,
                "    restoreThtShellSeo();\n    await ensureThtMobileNav();\n  } catch (err) {",
                1,
            )
    return html


def strip_bundler_thumbnail(html: str, page: str) -> str:
    """Remove the THT loading splash; keep a dark shell background until the bundle mounts."""
    bg = "#000" if page == "cherche-en-corps.html" else "#08090c"
    html = re.sub(
        r"\n  <div id=\"__bundler_thumbnail\">.*?</div>\n",
        "\n",
        html,
        count=1,
        flags=re.DOTALL,
    )
    html = re.sub(r"\n    #__bundler_thumbnail \{[^}]+\}", "", html, count=1)
    html = re.sub(r"\n    #__bundler_thumbnail svg \{[^}]+\}", "", html, count=1)
    html = re.sub(
        r"body \{ background: #faf9f5; display: flex; align-items: center; justify-content: center; min-height: 100vh; font-family: ([^}]+)\}",
        rf"html, body {{ background: {bg}; min-height: 100%; margin: 0; padding: 0; }} body {{ font-family: \1; }}",
        html,
        count=1,
    )
    html = re.sub(
        r"html, body \{ background: #[0-9a-fA-F]+; min-height: 100%; margin: 0; padding: 0; \} body \{ font-family: ([^}]+)\s*$",
        rf"html, body {{ background: {bg}; min-height: 100%; margin: 0; padding: 0; }} body {{ font-family: \1; }}",
        html,
        count=1,
        flags=re.MULTILINE,
    )
    html = re.sub(
        r"html, body \{ background: #[0-9a-fA-F]+; min-height: 100%; margin: 0; padding: 0; \} body \{ font-family: ([^;\n}]+);? ?\}?\s*\n",
        rf"html, body {{ background: {bg}; min-height: 100%; margin: 0; padding: 0; }} body {{ font-family: \1; }}\n",
        html,
        count=1,
    )
    if f"background: {bg}" not in html.split("#__bundler_placeholder", 1)[0]:
        html = re.sub(
            r"(\* \{ margin: 0; padding: 0; box-sizing: border-box; \}\s*)",
            rf"\1html, body {{ background: {bg}; min-height: 100%; margin: 0; padding: 0; }} body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; }}\n    ",
            html,
            count=1,
        )
    return html.replace("sans-serif; ; }", "sans-serif; }")


def sync_shell_seo(html: str, seo_block: str) -> str:
    """Replace shell <head> SEO tags (keep bundler loader styles + noscript)."""
    m_loader = re.search(
        r"(<style>\s*\* \{ margin: 0;.*?#__bundler_placeholder.*?</style>)",
        html,
        re.DOTALL,
    )
    loader = m_loader.group(1) if m_loader else ""
    m_noscript = re.search(r"(<noscript>.*?</noscript>)", html, re.DOTALL)
    noscript = m_noscript.group(1) if m_noscript else ""
    head = f"""<head>
  <meta charset="utf-8">
{seo_block.strip()}
  {loader}
  {noscript}
</head>"""
    return re.sub(r"<head>.*?</head>", head, html, count=1, flags=re.DOTALL)