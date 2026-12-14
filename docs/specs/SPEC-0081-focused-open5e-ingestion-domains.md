---
id: SPEC-0081
requirement: REQ-0091
adr: ADR-0062
status: draft
date: 2026-12-14
---

# Focused Open5e ingestion domains

## 1. Requirement

[REQ-0091](../requirements/LOG.md#req-0091); proposed [ADR-0062](../adr/0062-focused-open5e-ingestion-domains.md). This follows, and does not replace, REQ-0089 and accepted [ADR-0061](../adr/0061-build-time-ingestion-package-boundary.md).

- Build on the staged `scripts/ingest_open5e.py` to `scripts/ingestion/open5e.py` migration; REQ-0089 remains in progress.
- Add focused weapons, creatures, classes and rules/conditions modules plus cohesive core, config, IO and attribution modules.
- Keep `python -m scripts.ingestion.open5e` as the only CLI; `open5e.py` owns argument handling and dispatch, not transforms.
- Preserve behavior, test outcomes, offline/build-time ownership, attribution and generated JSON bytes; add no compatibility aliases.
- Treat concurrent staged and unstaged work as immutable baseline state; edit only named files and never reset or rewrite unrelated work.

## 2. Test Spec

Tests are written first in WP-1 and then extended with each extraction. Synthetic ingestion tests MUST remain network-free and snapshot-independent; structural tests MUST inspect source rather than import `app/`. The final focused suites are `tests/test_ingest_open5e.py`, `tests/test_ingest_rules.py`, `tests/test_ingest_creatures.py`, `tests/test_ingest_classes.py`, `tests/test_open5e_attribution.py`, `tests/test_creatures_budget_measurement.py`, `tests/test_creature_model.py`, and `tests/test_reference_budget.py`, followed by the Python gate.

### WP-1

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| DOM-01 | Inspect `scripts/ingestion/` ownership | `weapons.py`, `creatures.py`, `classes.py`, `rules_conditions.py`, `core.py`, `config.py`, `io.py` and `attribution.py` exist; package `__init__` exports no legacy or convenience aliases | `tests/test_reference_budget.py` |
| DOM-02 | Inspect `open5e.py` | Only CLI parsing/reporting and dispatch helpers are defined there; no domain projection, normalization, record-building, measurement, class-census, attribution or file-transform logic remains | `tests/test_reference_budget.py` |
| DOM-03 | Inspect import and dependency direction | Ingestion remains build-time, modules do not import runtime `scripts.ingestion.open5e` facades, `app/` never imports ingestion, and only `scripts/sync_open5e.py` owns the upstream host/network concern | `tests/test_reference_budget.py` |
| BYTES-01 | Regenerate each current dataset into a temporary directory from the same available local snapshots and compare bytes | `weapons.json`, `creatures.json`, `classes.json`, `rules.json`, `conditions.json` when present, `ATTRIBUTION.md`, and `LICENSE-OGL.txt` when applicable are byte-identical to checked-in outputs; no committed reference file is edited during the test | `tests/test_reference_budget.py` |
| MIG-01 | Inspect migration residue and worktree-sensitive paths | `scripts/ingest_open5e.py` is absent; no wrapper/re-export/`sys.modules`/`sys.path` alias exists; repository-root paths still resolve from the package | `tests/test_reference_budget.py`, `tests/test_ingest_open5e.py` |

### WP-2

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| CORE-01 | Exercise allowlisting, slugging, metadata normalization, id reservation/precedence, overlays, projection, rendering and budgets | Existing synthetic cases return exactly the same records, errors, ordering and bytes from the shared modules | `tests/test_ingest_open5e.py` |
| IO-01 | Exercise reserved-id, overlay, document, JSON and directory I/O | Reads/writes retain current validation, newline, encoding, missing-file and OGL-copy behavior | `tests/test_ingest_open5e.py`, `tests/test_open5e_attribution.py` |
| ATT-01 | Render and merge attribution | Per-document sections, special class notice, license text, OGL detection, ordering and repeated-write bytes are unchanged | `tests/test_open5e_attribution.py` |
| CFG-01 | Resolve repository configuration | Root, snapshots, reference, overlay, license, budget, document and consumer constants resolve at the same paths and values | `tests/test_ingest_open5e.py` |

### WP-3

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| WPN-01 | Project and ingest weapons | Exact field set, edition/source mappings, ids, overlays, allowlist behavior, OGL handling and deterministic bytes remain unchanged | `tests/test_ingest_open5e.py` |
| RUL-01 | Resolve/project/ingest rules and conditions | Document resolution, source rules, verbatim descriptions, duplicate-name id fallback, conditions projection, attribution and failure-before-write behavior remain unchanged | `tests/test_ingest_rules.py` |
| WPN-02 | Reject unknown datasets at the domain dispatch boundary | The same consumer-gated failure is observed without adding a fallback transform or alias | `tests/test_ingest_open5e.py` |

### WP-4

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| CRE-01 | Project creature scalars, lists, actions and dropped fields | Exact catalog keys, defaults, ordering, usage labels, unknown-action errors and no dropped-entry regressions remain unchanged | `tests/test_ingest_creatures.py` |
| CRE-02 | Measure creature projections and budgets | `fields_present`, `fields_absent`, per-field bytes, SRD allowlist selection, totals and inclusive limits remain unchanged | `tests/test_creatures_budget_measurement.py`, `tests/test_ingest_creatures.py` |
| CRE-03 | Keep runtime creature schema aligned | `Creature` field order still equals the creature projection order while `app/` has no ingestion import | `tests/test_creature_model.py`, `tests/test_reference_budget.py` |

### WP-5

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| CLS-01 | Build and ingest the audited class catalog | The 24 sorted fact-only records, rights validation, subclass links, audited census errors, casing normalization and deterministic bytes remain unchanged | `tests/test_ingest_classes.py` |
| CLS-02 | Keep class attribution exact | The 2024 special notice and retained prior sections remain byte-identical through repeated writes | `tests/test_ingest_classes.py`, `tests/test_open5e_attribution.py` |
| CLS-03 | Keep class dispatch owned by the domain | Dispatch to class ingest produces the same count/output without a class transform in `open5e.py` | `tests/test_ingest_classes.py`, `tests/test_reference_budget.py` |

### WP-6

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| CLI-01 | Invoke requested/all datasets and `--measure` | Argument validation, sorted default dispatch, messages, usage text, exit behavior and measurement JSON remain unchanged | `tests/test_ingest_open5e.py` |
| CLI-02 | Resolve the canonical module command | `python -m scripts.ingestion.open5e` succeeds as an entrypoint contract; the legacy module remains unresolved | `tests/test_ingest_open5e.py`, `tests/test_reference_budget.py` |
| CLI-03 | Scan the final package | `open5e.py` has no domain transform, every active test imports the owning module, and all no-alias/offline/current-byte guards pass | `tests/test_reference_budget.py` |

## 3. Work Packages

### WP-1: Lock the focused-package architecture and byte baseline
- **Code-writer:** Python Developer
- **Files:** `tests/test_reference_budget.py`; `tests/test_ingest_open5e.py`; no production files.
- **Inputs:** REQ-0089 and [SPEC-0080](./SPEC-0080-build-time-ingestion-package-boundary.md) define the staged package move; ADR-0061 remains authoritative; the current worktree already has `scripts/ingestion/open5e.py`; unrelated staged and unstaged files must remain untouched.
- **Outputs:** tests-first structural, generated-byte and CLI-contract coverage for the WP-1 Test Spec; failures identify missing focused modules or remaining `open5e.py` ownership.
- **Acceptance criteria:** Add the named guards before production extraction. Record the current checked-in reference bytes as the immutable baseline in test logic or test setup without editing `app/reference/`; make regeneration tests operate in temporary directories and skip only an unavailable local snapshot with an explicit reason. Assert the complete focused-module inventory, AST-level domain ownership, the absence of aliases and `scripts.ingest_open5e`, the offline boundary, and canonical CLI resolution. Do not reset, restore, stage or modify unrelated work. The new tests may fail only because extraction has not yet occurred. Pass `./venv-dnd-server/bin/pytest` for this package's tests where they characterize the present state.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); PAT-SPEC-001 (proposed); none created.

### WP-2: Extract shared config, core, IO and attribution concerns
- **Code-writer:** Python Developer
- **Files:** add `scripts/ingestion/config.py`, `scripts/ingestion/core.py`, `scripts/ingestion/io.py`, `scripts/ingestion/attribution.py`; update `scripts/ingestion/open5e.py`, `tests/test_ingest_open5e.py`, `tests/test_open5e_attribution.py`.
- **Inputs:** WP-1 tests identify the target boundaries; current constants and helpers in `scripts/ingestion/open5e.py`; the staged move, package paths and all unrelated worktree state are the baseline.
- **Outputs:** config/path/budget/consumer ownership in `config.py`, cross-dataset normalization/id/overlay/render/budget policy in `core.py`, snapshot/reference JSON and side-effect operations in `io.py`, license/attribution generation in `attribution.py`; direct tests import each owner rather than the entrypoint.
- **Acceptance criteria:** Extract behavior without changing algorithms, ordering, exception text, encodings, newlines or public observable results. Keep configuration values, repository-root calculations and runtime/app exclusions exact. `io.py` alone owns cohesive file reads/writes/copies used by ingestion; `attribution.py` owns section parsing/rendering and license decisions. No extracted symbol is re-exported from `open5e.py`, `scripts/ingestion/__init__.py`, or another compatibility surface. Update tests first, then production imports; satisfy the WP-2 Test Spec. Do not edit generated `app/reference/` bytes or unrelated files.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); none created.

### WP-3: Extract weapons and rules/conditions transforms
- **Code-writer:** Python Developer
- **Files:** add `scripts/ingestion/weapons.py`, `scripts/ingestion/rules_conditions.py`; update `scripts/ingestion/open5e.py`, `scripts/ingestion/config.py`, `tests/test_ingest_open5e.py`, `tests/test_ingest_rules.py`.
- **Inputs:** shared modules from WP-2; existing weapon and rules tests; current conditions behavior from the generic transform path; current JSON fixtures and `CONSUMERS` policy.
- **Outputs:** weapon projection/transform/ingest ownership in `weapons.py`; rules and conditions projection, document resolution, transform and ingest ownership in `rules_conditions.py`; tests use those module owners.
- **Acceptance criteria:** Preserve all weapon and text-dataset fields and errors, including rules verbatim text, conditions descriptions, SRD allowlists, reserved ids, duplicate-name fallback, overlays and attribution side effects. The domain modules consume shared core/config/IO/attribution concerns but do not import the CLI module or runtime app services. Remove migrated transform callables from `open5e.py` rather than leaving wrappers. Unknown datasets still fail at dispatch; no alias or generic fallback is added. Satisfy the WP-3 Test Spec and leave committed reference bytes untouched.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); none created.

### WP-4: Extract creature projection and measurement
- **Code-writer:** Python Developer
- **Files:** add `scripts/ingestion/creatures.py`; update `scripts/ingestion/open5e.py`, `tests/test_ingest_creatures.py`, `tests/test_creatures_budget_measurement.py`, `tests/test_creature_model.py`, `tests/test_reference_budget.py`.
- **Inputs:** shared modules from WP-2 and the remaining entrypoint dispatch; current creature fixtures, candidate measurement fields and runtime `Creature` model are the characterization baseline.
- **Outputs:** creature field constants, action/usage transforms, projection, ingest, measurement and allowlist-fitting logic owned by `creatures.py`; tests import that owner.
- **Acceptance criteria:** Preserve exact projection key order, defaults, dropped keys, action ordering, validation errors, measurement shape and size calculations. Keep measurement observational and writing-free. The runtime model remains aligned through its existing comparison test, with no import from `app/` into ingestion or vice versa. Remove creature transforms and measurement implementation from `open5e.py`; update only direct active imports. Satisfy the WP-4 Test Spec and byte baseline without touching `app/reference/*.json`.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); none created.

### WP-5: Extract the audited class domain
- **Code-writer:** Python Developer
- **Files:** add `scripts/ingestion/classes.py`; update `scripts/ingestion/open5e.py`, `tests/test_ingest_classes.py`, `tests/test_open5e_attribution.py`.
- **Inputs:** shared modules from WP-2; current audited class facts and `build_class_catalog`/`ingest_classes` behavior in `open5e.py`; current class census and attribution tests.
- **Outputs:** audited facts, class document validation, catalog building and class ingestion owned by `classes.py`; tests import that owner.
- **Acceptance criteria:** Preserve the 24-record 2024-only catalog, source/parent/rights checks, fact projection, sort order, errors, attribution merge and deterministic output. Keep class-specific audited constants in the domain module rather than config. Remove class transforms and wrappers from `open5e.py`, with no compatibility alias. Satisfy the WP-5 Test Spec and verify `classes.json` bytes remain unchanged.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); none created.

### WP-6: Reduce the canonical module to CLI and dispatch
- **Code-writer:** Python Developer
- **Files:** `scripts/ingestion/open5e.py`; `tests/test_ingest_open5e.py`; `tests/test_reference_budget.py`.
- **Inputs:** all focused domain and shared modules from WP-2 through WP-5 are present; ADR-0061's command/path and no-alias decision remain in force; staged and unrelated work remains preserved.
- **Outputs:** `open5e.py` contains only argument interpretation, usage/errors, dataset dispatch, result printing and the module guard; a closed mapping selects owners for weapons, creatures, classes, rules and conditions.
- **Acceptance criteria:** Keep `python -m scripts.ingestion.open5e`, requested/all dataset order, `--measure`, missing-snapshot behavior and output text unchanged. Delegate measurements and all domain transforms to owning modules; `open5e.py` MUST NOT normalize, project, construct records, validate domains, measure data, read/write generated content, render attribution or retain duplicate helpers. Resolve no legacy module and add no forwarding exports, aliases, delegators, `sys.modules`, `sys.path`, or old/new import names. Satisfy the WP-6 and WP-1 Test Specs, rerun all focused ingestion tests, confirm the checked-in reference byte baseline, and run the Python/full gate. Do not regenerate, stage or alter unrelated files as part of this package.
- **Patterns used/created:** PAT-ARCH-006 (accepted); PAT-ARCH-007 (accepted); none created.

## 4. Other Details (at most ten lines)
- **Risks:** a large moved module can hide stale transforms or import cycles; AST ownership and direct-owner imports guard the decomposition.
- **Risks:** refactoring file reads or monkeypatch targets can change side effects; fixture-first tests and byte comparisons guard them.
- **Risks:** concurrent staged work may overlap the existing migration; work packages MUST inspect and preserve the live index/worktree and touch only named files.
- **Rollback plan:** revert only this follow-up's focused-module edits in reverse package order, retaining the REQ-0089 package move and leaving unrelated work/reference JSON untouched.
- **Patterns applied/created:** PAT-ARCH-006 and PAT-ARCH-007 accepted; PAT-SPEC-001 proposed; no pattern changes or new patterns.
- **Non-goals:** changing ingest semantics, datasets, sync/network behavior, runtime loading, public APIs, dependencies, historical specs, or adding compatibility aliases.
