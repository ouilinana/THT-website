# Test suite

## Guardrails (18 FR/EN/NO routes)

| Module | What it checks |
|--------|----------------|
| `test_guardrails_layout.py` | Text gutters (390 + 1024), horizontal overflow (all viewports), desktop 1400px cap, header/drawer, Fleur layout |
| `test_guardrails_a11y.py` | WCAG contrast ratios, body font ≥ 14px |
| `test_guardrails_runtime.py` | Console/page errors, same-origin HTTP, images, internal links |
| `test_guardrails_seo.py` | Title/description/canonical/hreflang, sitemap, robots, UX asset versions |
| `test_fleur_copy_guard.py` | SHA-256 of `fleur.html` (see below) |

## Local Playwright

```bash
# Serve the static tree (repo root) on :8080
export CI_SITE_ROOT="$(pwd)"
caddy run --config Caddyfile.ci &

export THT_TEST_BASE_URL=http://127.0.0.1:8080
pytest tests/ -q
```

Or set `GUARDRAILS_START_CADDY=1` and have `caddy` on `PATH`; `tests/conftest.py` will start `Caddyfile.ci` when nothing is listening.

## Fleur copy

Do **not** change editorial text in `fleur.html` without Ouili. After an approved copy change, refresh the checksum:

```bash
python3 -c "from test_fleur_copy_guard import fleur_fr_template_fingerprint; print(fleur_fr_template_fingerprint())" \
  | awk '{print $1}' > tests/fixtures/fleur_fr_bundle.sha256
```

(Run from `tests/` with `PYTHONPATH=..`, or use the same logic in `tests/test_fleur_copy_guard.py`.)