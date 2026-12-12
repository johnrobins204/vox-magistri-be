---
id: SPEC-0068
requirement: REQ-0076
adr: ADR-0052
status: draft
date: 2026-12-12
---

# Green gate recovery extension

## 1. Requirement
- [REQ-0076](../requirements/LOG.md); accepted path: [ADR-0052](../adr/0052-audit-remediation-sequencing.md) and [SPEC-0067](./SPEC-0067-audit-remediation-plan.md).
- Reconcile only stale expectations or measured baselines; genuine defects must be corrected semantically, never ignored or suppressed.
- Preserve canonical backlog history, accepted pattern/spec contracts, and current frontend behavior.
- After focused reruns, `scripts/gate.sh` is the completion gate, including the 89 frontend tests and build.

## 2. Test Spec

Run focused checks package-by-package with the repository venv. Commands below are the pass/fail contract; every listed pytest or Ruff command must exit 0. Do not add per-line ignores, broaden exclusions, or weaken an assertion merely to obtain green output.

### WP-1
- `T-01 backlog item-count baseline`: run `tests/test_backlog_schema.py::test_backlog_items_match_schema`; expected: canonical items include the completed requirement history, ids remain unique and ordered, and the generated LOG round-trip check remains strict. Target: `tests/test_backlog_schema.py`.
- `T-02 backlog history baseline`: run `tests/test_backlog_schema.py::test_canonical_restatements_preserve_history_and_backfill_missing_items`; expected: the historical-restatement digest equals the digest of the approved current canonical history, while every backfilled restatement remains byte-for-byte fixed. Target: `tests/test_backlog_schema.py`.
- `T-03 backlog/view consistency`: run `./venv-dnd-server/bin/python scripts/backlog.py sync --check`, then the full `tests/test_backlog_schema.py`; expected: no drift and no schema, task, path, or generated-row contract failure. Target: `.github/BACKLOG.json`, `docs/requirements/LOG.md`, and `tests/test_backlog_schema.py` as applicable.

### WP-2
- `T-04 action-economy inventory paths`: run `./venv-dnd-server/bin/python -m pytest -q tests/test_patterns.py tests/test_action_economy_compat_cutover.py`; expected: the five completed package-move path expectations name the current `app/services/action_economy/` or canonical model paths while the accepted no-legacy/no-compatibility contracts remain intact. Targets: `tests/test_patterns.py` and `tests/test_action_economy_compat_cutover.py`.
- `T-05 Ruff policy inventory`: run `./venv-dnd-server/bin/python -m pytest -q tests/test_code_habits_inventory.py::test_t01_ruff_configuration_and_command_scope tests/test_code_habits_inventory.py::test_t11_current_ruff_policy_has_machine_readable_zero_baseline tests/test_code_habits_inventory.py::test_t13_candidate_rules_are_not_enabled_or_suppressed_without_approval`; expected: all policy-list assertions include `SIM` in the same position as `pyproject.toml`, with no added suppression or per-file exception. Target: `tests/test_code_habits_inventory.py`.
- `T-06 measured baselines`: run `./venv-dnd-server/bin/python -m pytest -q tests/test_code_habits_inventory.py::test_t12_candidate_rule_measured_in_isolation tests/test_code_habits_inventory.py::test_t02_t04_consultant_candidate_counts`; expected: only the measured `ANN401` and `Any arguments` values are changed to the current approved audit-remediation measurements, and every other budget/ratchet remains unchanged or tightens. Target: `tests/test_code_habits_inventory.py`.

### WP-3
- `T-07 SIM inventory`: capture `./venv-dnd-server/bin/ruff check app tests scripts --select SIM --no-cache --output-format concise`; expected after edits: exit 0 with exactly no `SIM` diagnostics. Target: each Python file named by the pre-edit 24-diagnostic inventory.
- `T-08 focused behavior`: rerun the focused tests for every SIM-touched behavior or structural guard, plus `tests/test_backlog_schema.py tests/test_code_habits_inventory.py tests/test_patterns.py tests/test_action_economy_compat_cutover.py`; expected: all tests pass and observable outcomes, error paths, persistence, and accepted architectural assertions are unchanged. Targets: the existing owning test files for each touched module.
- `T-09 lint/format and full gate`: run `./venv-dnd-server/bin/ruff check app tests scripts`, `./venv-dnd-server/bin/black --check app tests scripts`, then `scripts/gate.sh`; expected: all Python checks, 89 frontend tests, and the frontend build pass with no exclusions, suppressions, or behavior changes added. Target: repository gate.

## 3. Work Packages

### WP-1: Reconcile canonical backlog baselines
- **Code-writer:** Python Developer
- **Files:** `tests/test_backlog_schema.py`; `.github/BACKLOG.json` and `docs/requirements/LOG.md` are read-only validation inputs, not implementation targets.
- **Inputs:** REQ-0075 and REQ-0076 are approved canonical backlog additions; `scripts/backlog.py` is the sole generator; `HISTORICAL_RESTATEMENTS_SHA256`, the item count, backfill set, and generated-row checks are existing contracts.
- **Outputs:** The smallest test-baseline update for the new canonical item count and resulting non-backfilled historical digest, with generated-log drift checked before and after the edit.
- **Acceptance criteria:** T-01 through T-03 pass. Do not edit the canonical JSON or generated LOG by hand, do not remove history checks, and do not alter IDs, restatements, statuses, task validation, row order, or the fixed backfill map.
- **Patterns used/created:** PAT-SPEC-001; none created.

### WP-2: Align audit and action-economy policy inventories
- **Code-writer:** Python Developer
- **Files:** `tests/test_patterns.py`; `tests/test_action_economy_compat_cutover.py`; `tests/test_code_habits_inventory.py`; validation inputs `pyproject.toml` and `app/services/action_economy/`.
- **Inputs:** The completed action-economy package is under `app/services/action_economy/`; `SIM` is intentionally selected in `pyproject.toml`; the approved audit remediation changed only the measured `ANN401` and `Any arguments` counts supplied by the requirement.
- **Outputs:** Five stale path expectations point to the completed canonical action-economy package locations; three Ruff policy assertions include `SIM`; the two explicitly named measured baselines equal a fresh isolated measurement without changing unrelated budgets.
- **Acceptance criteria:** T-04 through T-06 pass. Preserve the exact no-legacy, canonical-shape, approved-BLE001-ignore, zero-current-Ruff-diagnostics, and ratchet intent. A count may be updated only after running its measurement; no expected count may be raised for an unrelated regression.
- **Patterns used/created:** PAT-SPEC-001; none created.

### WP-3: Remove the 24 SIM diagnostics and prove the full gate
- **Code-writer:** Python Developer
- **Files:** `app/**/*.py`, `tests/**/*.py`, and `scripts/**/*.py`, restricted to the exact diagnostic-bearing files reported by T-07 plus their existing focused test files; no config or policy file may be changed in this package.
- **Inputs:** WP-1 and WP-2 focused checks pass; `ruff` emits exactly the stated 24 current `SIM` diagnostics; each diagnostic is classified as a behavior-preserving simplification or a real source defect before editing.
- **Outputs:** Equivalent control-flow, collection, context-manager, or exception handling edits that remove every reported diagnostic; targeted fixes for any genuine defect; no diagnostic suppression. Focused tests are updated only to add missing characterization when a touched behavior lacks an observable guard.
- **Acceptance criteria:** Execute each edit dependency-first: preserve current inputs and terminal outcomes; rerun the directly owning test immediately; then run T-07 through T-09. All 24 diagnostics disappear, no public behavior, accepted pattern, API, persistence, or frontend contract changes, and `scripts/gate.sh` exits 0.
- **Patterns used/created:** PAT-SPEC-001 and PAT-CODE-001; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Mechanical SIM rewrites can change short-circuit, exception, or empty-collection behavior; baseline edits can conceal a real regression if measurements are not rerun.
- **Rollback plan:** Revert one package, rerun its focused tests, and retain the characterization failure before attempting a narrower fix.
- **Patterns applied/created:** PAT-SPEC-001 (accepted) and PAT-CODE-001 (accepted); no new pattern.
- **Non-goals:** source or test refactors outside the 24 diagnostics, rule suppression, lint/policy relaxation, backlog mutation, dependency changes, frontend redesign, production hardening, or compatibility shims.
