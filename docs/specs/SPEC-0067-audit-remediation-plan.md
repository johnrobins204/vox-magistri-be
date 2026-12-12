---
id: SPEC-0067
requirement: REQ-0075
adr: ADR-0052
status: accepted
date: 2026-12-12
---

# Dependency-ordered audit remediation

## 1. Requirement
- [REQ-0075](../requirements/LOG.md); ADR: [ADR-0052](../adr/0052-audit-remediation-sequencing.md) (accepted).
- Use [codebase_audit_report.md](../../codebase_audit_report.md) as evidence, not as a confirmed defect list.
- Establish and test one repo-owned audit scope before planning or editing any reported defect; generated artifacts and tool failures are classified as noise/configuration, not code debt.
- Sequence confirmed work as backend dependency direction, turn complexity, action-economy complexity, inference complexity, frontend ownership/cycle, CSS, then audit closure.
- Characterize behavior before refactoring, make the smallest edit, keep packages independently revertible, and do not add compatibility or production-hardening work.

## 2. Test Spec

Every work package is test-first. Tests name the observable contract before cleanup; implementation validation uses the package's focused tests plus the stated Ruff, type/build, or audit commands. A package may proceed only with a confirmed baseline item; a finding that cannot be reproduced in the scoped audit is recorded as noise or tool configuration and receives no source refactor.

### WP-1
- `test-audit-scope-excludes-generated-trees`: exercise the audit path collector; expected: `venv*`, `mutants`, caches, `node_modules`, build/dist/output and report artifacts never enter counts or analyzer inputs. Target: `tests/test_audit_scope.py`.
- `test-audit-tools-fail-on-invalid-invocation`: run each analyzer with the planned scope/config; expected: config errors, zero-module scans, crashes, broken pipes and unexpected tool exits are surfaced rather than presented as valid findings. Target: `tests/test_audit_scope.py`.
- `test-audit-inventory-classification`: inspect a fixture report; expected: each retained finding has `confirmed`, `noise`, or `tool-error`, evidence, owner path and remediation priority. Target: `tests/test_audit_scope.py`.

### WP-2
- `test-python-import-layers-are-acyclic`: scan only confirmed runtime Python edges; expected: no cycle remains and package re-export edges are not mistaken for runtime dependency cycles. Target: `tests/test_audit_dependency_remediation.py`.
- `test-schemas-and-pure-builders-do-not-import-runtime-services`: inspect named modules; expected: schemas/builders consume neutral models and import no service locator, route, or runtime provider in the prohibited direction. Target: `tests/test_audit_dependency_remediation.py`.
- `test-confirmed-dependency-surfaces-preserve-contracts`: exercise affected route/service/model entry points; expected: dependency injection, prompt text, validation errors and serialized output remain unchanged. Target: existing focused backend tests plus `tests/test_audit_dependency_remediation.py`.

### WP-3
- `test-turn-complexity-characterization`: exercise draft start/record/preview, commit success/failure, replay/projection and rollback; expected: receipts, pending effects, audit state, persistence and error behavior are byte/value-equivalent to the characterized baseline. Target: `tests/test_turn_audit_characterization.py`.
- `test-turn-extraction-boundaries`: inspect named turn modules; expected: any extracted helper is cohesive and pure where intended, and no duplicate execution path or compatibility alias is introduced. Target: `tests/test_turn_audit_characterization.py`.
- `test-turn-complexity-regression`: run the confirmed hotspot metric on the touched turn modules; expected: named hotspots fall from their baseline and no public turn interface regresses in complexity. Target: `tests/test_turn_audit_characterization.py`.

### WP-4
- `test-action-economy-complexity-characterization`: exercise step dispatch, successful and failed checks/saves/spells/resources, ordered effects, and atomic writes; expected: outputs, exceptions, metadata and persisted resources match baseline. Target: `tests/test_action_economy_audit_characterization.py`.
- `test-action-economy-extraction-boundaries`: inspect executor/resolution ownership; expected: dispatch has no duplicated resolution logic, domain shapes remain canonical, and no widened `Any` or alternate model is added. Target: `tests/test_action_economy_audit_characterization.py`.
- `test-action-economy-complexity-regression`: measure confirmed touched hotspots; expected: complexity decreases at the named functions without increasing adjacent hotspot scores. Target: `tests/test_action_economy_audit_characterization.py`.

### WP-5
- `test-inference-complexity-characterization`: exercise queue handling, cancellation, streaming events, final persistence, exceptions and single locked transport entry; expected: event order, model calls, retries/fallback metadata and completion semantics remain unchanged. Target: `tests/test_inference_audit_characterization.py`.
- `test-inference-extraction-boundaries`: inspect the touched service/client graph; expected: every model transport remains behind the inference service and extracted state-transition helpers do not perform I/O. Target: `tests/test_inference_audit_characterization.py`.
- `test-inference-complexity-regression`: measure `_worker_loop` and only confirmed adjacent inference hotspots; expected: measured complexity decreases and focused latency-independent concurrency tests remain deterministic. Target: `tests/test_inference_audit_characterization.py`.

### WP-6
- `test-character-type-cycle-is-removed`: run the scoped TypeScript graph check; expected: `lib/character.ts` and `types.ts` have no runtime cycle, while any required type-only dependency is intentional. Target: `frontend/src/lib/character.audit.test.ts`.
- `test-canonical-character-shape-contract`: exercise character conversion/API helpers; expected: exact parsed objects, invalid-data behavior and emitted payloads match baseline, with one owning shape and explicit boundary projections. Target: `frontend/src/lib/character.audit.test.ts`.
- `test-frontend-audit-graph`: run the supported graph command on `frontend/src`; expected: a complete nonzero module scan and no confirmed cycle regression. Target: `frontend/src/lib/character.audit.test.ts` plus command output assertion.

### WP-7
- `test-css-audit-overrides`: exercise each confirmed selector/order edit in its relevant visible state; expected: hover, selected, disabled, reduced-motion and responsive cascade results are unchanged. Target: `frontend/src/styles/style-audit.test.ts` plus focused component tests.
- `test-css-specificity-and-important`: run scoped stylelint; expected: confirmed project violations are resolved, intentional accessibility/motion exceptions are explicit, and `!important` does not silently return outside those exceptions. Target: `frontend/src/styles/style-audit.test.ts`.
- `test-css-scope`: inspect stylelint input; expected: virtualenv, mutant, coverage and generated CSS are absent. Target: `tests/test_audit_scope.py`.

### WP-8
- `test-audit-is-reproducible`: invoke the documented audit entry point twice without network-dependent source changes; expected: tool invocation succeeds or emits a documented unsupported-tool result, and the same owned paths/count shape are produced. Target: `tests/test_audit_reproducible.py`.
- `test-audit-closure-inventory`: inspect the final classification artifact; expected: every original report category is `confirmed-resolved`, `confirmed-deferred-with-owner`, `noise`, or `tool-error`, with no silent zero-scan. Target: `tests/test_audit_reproducible.py`.
- `test-standard-gates-remain-green`: run focused and repository gates; expected: Python tests/Ruff/Black and frontend tests/TypeScript/build pass after closure. Target: `tests/test_audit_reproducible.py`.

## 3. Work Packages

### WP-1: Establish trustworthy audit scope and classification
- **Code-writer:** Python Developer
- **Files:** `audit.sh`; `tests/test_audit_scope.py`; `docs/audit/audit-scope.json`; `docs/audit/audit-findings.md`.
- **Inputs:** The report's contaminated counts and the known Biome, dependency-cruiser, Wallace, stylelint and jscpd failures; existing `pyproject.toml` exclusions and normal project gates.
- **Outputs:** One tested include/exclude contract, pinned/compatible analyzer invocation, checked tool exit handling and a priority-ordered inventory separating confirmed defects, noise and tool errors.
- **Acceptance criteria:** The scope excludes `venv*`, `mutants`, caches, dependencies, build products, generated reports and copied output; every analyzer either scans at least one expected owned module or fails explicitly; Biome and Wallace configuration errors and dependency-cruiser's zero-module scan cannot be treated as findings; the inventory names exact backend/frontend/CSS paths and baseline metrics consumed by later packages. Source behavior is unchanged.
- **Patterns used/created:** PAT-SPEC-001.

### WP-2: Repair confirmed backend import direction and cycles
- **Code-writer:** Python Developer
- **Files:** `app/models/__init__.py`; `app/models/action_economy/__init__.py`; `app/models/character/__init__.py`; confirmed entries among `app/models/action_economy/actors.py`, `app/models/character/character.py`, `app/models/campaign/campaign.py`, `app/models/campaign/campaign_npc.py`, `app/type_defs.py`, `app/deps.py`, `app/factory.py`, `app/schemas/turn.py`, `app/api/v1/turn.py`, `app/intelligence/prompts/chat.py`; `tests/test_audit_dependency_remediation.py`; exact affected existing tests.
- **Inputs:** WP-1 inventory with confirmed runtime edges, a current characterization of each affected public boundary, PAT-ARCH-025/026 and the existing route/model ownership patterns.
- **Outputs:** Minimal module/type/provider moves that remove only confirmed cycles and inverted dependencies; a named scoped AST graph invariant.
- **Acceptance criteria:** All WP-2 tests pass; no runtime import cycle or prohibited schema-to-service/provider edge remains; route collaborators come through app-owned providers where that is the confirmed defect; canonical model ownership has no duplicate in-process shape; prompt text, API JSON, validation and dependency-wiring behavior remain unchanged. Validation: focused pytest, `ruff check` on touched Python, and the scoped import check.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-025, PAT-ARCH-026.

### WP-3: Reduce confirmed turn-path complexity
- **Code-writer:** Python Developer
- **Files:** `app/services/turn/turn_workflow_service.py`; `app/services/turn/turn_draft_service.py`; `app/services/turn/turn_workflow_display.py`; `app/services/turn/turn_workflow_projection.py`; confirmed cohesive helper file(s) under `app/services/turn/`; `tests/test_turn_audit_characterization.py`.
- **Inputs:** Confirmed turn hotspots after WP-2, their baseline metrics, and focused existing turn/draft/commit tests.
- **Outputs:** Characterization tests, targeted extraction of cohesive turn phases/helpers and an unchanged public service/router contract.
- **Acceptance criteria:** All WP-3 tests pass; draft and commit behavior, ordering, persistence, rollback, receipts, effects and projection outputs are unchanged; only the inventory-confirmed hotspots are refactored; named function complexity decreases or documented structural necessity is explicitly preserved; no duplicate legacy path or compatibility alias is added. Validation: focused turn pytest, touched-file Ruff, and Python type/test checks applicable to the affected files.
- **Patterns used/created:** PAT-SPEC-001.

### WP-4: Reduce confirmed action-economy complexity
- **Code-writer:** Python Developer
- **Files:** `app/services/action_economy/action_economy_executor.py`; `app/services/action_economy/action_economy_resolutions.py`; `app/services/action_economy/action_economy_effects.py`; confirmed helper file(s) under that directory; `tests/test_action_economy_audit_characterization.py`.
- **Inputs:** WP-1 baseline and the stable canonical model/import boundaries from WP-2; focused action-economy, resource and transaction tests.
- **Outputs:** Characterized step semantics and minimal extraction of dispatch/resolution/effect phases.
- **Acceptance criteria:** All WP-4 tests pass; check/save/spell/resource outcomes, effect ordering, failures and atomic resource writes match baseline; canonical action shapes are reused rather than duplicated or widened; named hotspots decrease in complexity without replacing the action-economy ownership model. Validation: focused action-economy pytest, touched-file Ruff, and applicable Python type checks.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026.

### WP-5: Reduce confirmed inference-path complexity
- **Code-writer:** Python Developer
- **Files:** `app/services/inference_service.py`; `app/intelligence/client.py`; confirmed pure state/helper file(s) under `app/services/` or `app/intelligence/`; `tests/test_inference_audit_characterization.py`.
- **Inputs:** Confirmed inference hotspots, single-transport architecture evidence, current streaming/cancellation tests and the stable post-WP-2 import graph.
- **Outputs:** Characterized worker/stream state transitions and a minimal extraction of pure or cohesive lifecycle logic.
- **Acceptance criteria:** All WP-5 tests pass; queue semantics, lock ownership, cancellation, event/final persistence order, error handling and transport call counts are unchanged; no new model/HTTP entry point exists; `_worker_loop` complexity and any named confirmed helper improve. Validation: focused inference/stream pytest, touched-file Ruff and applicable Python type checks.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-025.

### WP-6: Repair confirmed frontend type cycle and ownership
- **Code-writer:** React Developer
- **Files:** `frontend/src/lib/character.ts`; `frontend/src/types.ts`; only confirmed dependent files listed by the WP-1 graph; `frontend/src/lib/character.audit.test.ts`.
- **Inputs:** WP-1's complete scoped frontend graph and characterized current character API/type conversions; PAT-ARCH-026.
- **Outputs:** The smallest type move, type-only edge or explicit boundary projection that removes the confirmed cycle and a scoped cycle regression test.
- **Acceptance criteria:** All WP-6 tests pass; runtime graph has no `character.ts`/`types.ts` cycle; one module owns the shared in-process shape; wire projections preserve current JSON; unrelated orphan files, exports and dependencies are untouched. Validation: focused Vitest, TypeScript check/build, and the scoped Madge/dependency graph command.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026.

### WP-7: Repair confirmed CSS specificity and overrides
- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/base.css`; `frontend/src/styles/motion.css`; `frontend/src/styles/playboard.css`; `frontend/src/styles/primitives.css`; `frontend/src/styles/responsive.css`; `frontend/src/styles/components/combat.css`; `frontend/src/styles/components/menu.css`; `frontend/src/styles/components/narrative-log.bubble.css`; `frontend/src/styles/components/roster.css`; `frontend/src/styles/style-audit.test.ts`; only affected component tests.
- **Inputs:** WP-1's project-only stylelint inventory, current cascade behavior and explicit distinction between true defects and accessibility/motion exceptions.
- **Outputs:** Minimal selector ordering, specificity and `!important` corrections plus focused cascade assertions and documented intentional exceptions.
- **Acceptance criteria:** All WP-7 tests pass; confirmed project stylelint violations are removed without visual redesign; hover, disabled, selected, responsive and reduced-motion states retain intended behavior; no exception is broader than the named rule; generated/third-party CSS is absent from the result. Validation: scoped stylelint, focused frontend tests and `npm run build`.
- **Patterns used/created:** PAT-SPEC-001.

### WP-8: Close the reproducible audit
- **Code-writer:** Python Developer
- **Files:** `audit.sh`; `docs/audit/audit-scope.json`; `docs/audit/audit-findings.md`; `docs/audit/README.md`; `tests/test_audit_reproducible.py`; normal gate configuration only if a proven local audit command is missing.
- **Inputs:** Closed WP-1 through WP-7 evidence, unchanged standard test/lint/build commands, and any intentionally deferred finding with an explicit owner.
- **Outputs:** A reproducible scoped audit command and checked-in closure inventory that documents resolved, deferred, noise and unsupported findings.
- **Acceptance criteria:** Re-running the audit neither includes generated paths nor reports a silent/partial success; each original category is classified; confirmed remediations retain their focused tests/structural guards; unsupported optional tools have a named reason and fallback rather than an error masked as success; the standard Python and frontend gates pass. No source behavior, dependency, toolchain modernization or productionization change is introduced solely for closure.
- **Patterns used/created:** PAT-SPEC-001.

## 4. Other Details (at most ten lines)
- **Risks:** Graph heuristics can overstate `__init__` or type-only edges; complexity metrics can reward mechanical extraction; CSS rule removal can alter cascade.
- **Rollback plan:** Revert one work package at a time; retain its characterization and structural tests as failure evidence; rerun the scoped audit before any redesign.
- **Patterns applied/created:** PAT-SPEC-001 (accepted); PAT-ARCH-025 and PAT-ARCH-026 (proposed). No new pattern created.
- **Non-goals:** source changes during planning; broad productionization; dependency/toolchain modernization; speculative compatibility; orphan/dead-code cleanup without a confirmed defect; whole-repository complexity or style redesign.
