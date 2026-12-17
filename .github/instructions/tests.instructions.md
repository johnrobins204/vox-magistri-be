---
description: "Test conventions for tests/."
applyTo: "tests/**"
---
Repository-wide workflow policy is owned by
[.github/copilot-instructions.md](../../.github/copilot-instructions.md); this
scope retains test-only directions below.

- Use the `app` / `client` fixtures from `tests/conftest.py` (real app, in-memory
  repos, `enable_tool_discovery=False`); no network or Ollama.
- Each test should map to a Test Spec entry in `docs/specs/` when one exists.
- `.github/BACKLOG.json` is the sole canonical requirements source, and
  `docs/requirements/LOG.md` is its generated, read-only view. Requirement
  mutations MUST go only through `scripts/backlog.py`; never read or hand-edit
  either aggregate file. `add` and `set` regenerate the full LOG; `sync`
  regenerates it and `sync --check` checks for drift. Keep the script, schema
  constants and `tests/architecture/test_backlog_schema.py` in sync.
- `tests/architecture/test_patterns.py` is the pattern linter; add a check there when a pattern gains
  a checkable rule, and list it in `docs/patterns/INDEX.md`.
- For backlog workflow changes, first run `./venv-dnd-server/bin/python -m pytest -q tests/architecture/test_backlog_cli.py tests/architecture/test_backlog_schema.py`.
- Use `pytest.mark.regression` only for fast, cross-cutting tests that protect
  production wiring or a high-risk integration seam. Run the curated set with
  `scripts/quick-regression.sh`; use `--frontend` for the small frontend smoke
  set. Keep the quick suite intentionally bounded and add tests only when a
  full-gate failure exposes a missing regression.
- Gate before declaring done with `scripts/gate.sh`, which runs `pytest -q`,
  `ruff check app tests scripts`, `black --check app tests scripts`, then
  `npm ci`, `npm run test` and `npm run build` in `frontend/`. CI runs the same
  Python and frontend product scopes.
