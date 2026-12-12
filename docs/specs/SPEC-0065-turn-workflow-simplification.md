---
id: SPEC-0065
requirement: REQ-0073
adr: ADR-0034
status: draft
date: 2026-12-12
---

# Simplify turn workflow around direct draft and atomic commit services

## 1. Requirement

[REQ-0073](../requirements/LOG.md#req-0073). Existing coverage is
[ADR-0034](../adr/0034-single-prompt-draft-turn-lifecycle.md) and
[ADR-0038](../adr/0038-cleanup-sprint-sequencing.md); no new ADR is required.

- Retain accepted PAT-ARCH-022's server-owned draft lifecycle and atomic commit
  boundary; proposed PAT-ARCH-020, PAT-ARCH-025 and other workflow extraction
  proposals are not approval prerequisites for this cleanup.
- `TurnDraftService` owns draft operations and is exposed directly by routes and
  the registry; `TurnWorkflowService` owns only commit preparation and atomic
  store submission.
- Remove the production-unused immediate `execute` path and dependencies used
  only by it or by draft/display forwarding, not the committed-turn behavior.
- Commit persistence and the returned/exposed result must agree that a deferred
  pending effect became a committed effect.
- Use test-first cleanup and one canonical shape; add no compatibility alias,
  dynamic method probe, fallback provider or old response surface.

## 2. Test Spec

Run focused nodes first with the local venv, then the full Python gate. Write the
structural and regression expectations before production edits; the copy-order
regression must fail until commit results are marked before payload copying.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Inspect workflow, wiring and route ownership | `TurnWorkflowService` has no `execute`, draft lifecycle forwarding or unrelated display/encounter/world/planning dependency; the route calls `TurnDraftService` directly for draft actions and `TurnWorkflowService` only for commit; no `getattr` provider probe or compatibility alias exists | `tests/test_cleanup_surfaces.py`, `tests/test_patterns.py`, `tests/test_build_services.py` |
| T-1.2 | Exercise direct production registry wiring | `build_services` returns one `turn` commit service and one separately addressable `turn_draft`; `get_turn_draft_service()` returns the latter directly, and lifecycle requests retain start/update/preview/cancel/restart behavior | `tests/test_build_services.py`, `tests/test_turn_api.py` |
| T-1.3 | Characterize atomic commit success, replay and failure | Commit still performs one store commit, rejects stale/later-step failures without writes and replays the same immutable receipt; successful results remain non-narrating and expose copied action evidence | `tests/test_turn_commit_workflow.py` |
| T-1.4 | Commit one attack result containing a deferred pending effect | `prepared_turn.tool_results`, `prepared_turn.outcomes`, receipt evidence outcomes, the returned outcomes/action evidence and replayed turn all show `committed: True`, `committed_effect` equal to the original effect and `pending_effect: None`; copied shapes do not alias the tool input or one another | `tests/test_turn_commit_workflow.py` |
| T-1.5 | Run route-level lifecycle and commit contract | The closed discriminated endpoint keeps current statuses and 404/409/422 mappings while draft actions are resolved from the direct draft provider and commit from the commit provider | `tests/test_turn_api.py` |

## 3. Work Packages

### WP-1: Test-first cutover to direct draft ownership and commit-only workflow
- **Code-writer:** Python Developer
- **Files:** `tests/test_turn_commit_workflow.py`,
  `tests/test_turn_api.py`, `tests/test_build_services.py`,
  `tests/test_cleanup_surfaces.py`, `tests/test_patterns.py`,
  `tests/test_turn_workflow_service.py`,
  `tests/test_turn_commit_adjudication.py`,
  `app/services/turn/turn_workflow_service.py`,
  `app/services/turn/turn_workflow_display.py`,
  `app/services/build_services.py`, `app/deps.py`,
  `app/api/v1/turn.py`.
- **Inputs:** Python 3.13 and `./venv-dnd-server/bin/python` are available.
  [ADR-0034](../adr/0034-single-prompt-draft-turn-lifecycle.md) owns the
  lifecycle, [PAT-ARCH-022](../patterns/architecture/PAT-ARCH-022-single-prompt-draft-turn-lifecycle.md)
  keeps preview draft-owned and commit atomic, and
  [ADR-0038](../adr/0038-cleanup-sprint-sequencing.md) requires test-first
  behavior locks and independently verifiable cleanup. Current production has
  a direct `TurnDraftService`, but `TurnWorkflowService` still exposes
  `execute`, draft forwarding and unrelated legacy collaborators. Current
  `commit_draft` calls `build_commit_payload` before
  `mark_committed_effects`, causing persisted copied results to retain the
  pre-commit pending shape.
- **Outputs:** First, updated tests that pin T-1.1 through T-1.5 and demonstrate
  the copy-order failure. Then, production cutover in the listed files:
  `TurnWorkflowService` has one canonical commit entry point and only the
  collaborators used by atomic commit (`tool_service`, store, action economy
  and RNG); its immediate execute, draft forwarding/display/legacy helpers and
  corresponding imports/fields are removed. `turn_workflow_display.py` retains
  only live non-legacy helpers needed by their actual callers; obsolete result
  helpers used solely by removed `execute` are deleted rather than aliased.
  `build_services` exposes the draft service as `turn_draft` beside `turn`,
  and `app.deps.get_turn_draft_service()` reads that provider directly.
  The route uses the direct draft service for all lifecycle actions and the
  workflow service only for `commit_turn`; it performs no callable/`getattr`
  capability fallback. `mark_committed_effects` runs on copied commit inputs
  before `build_commit_payload`, so persisted and returned shapes agree. Remove
  or migrate only tests that exercise the retired path; preserve commit,
  replay, failure and draft behavior tests.
- **Acceptance criteria:** T-1.1 through T-1.5 pass. A focused pre-edit run
  proves T-1.4 fails at the persisted pending-effect shape; after the fix
  `./venv-dnd-server/bin/python -m pytest -q tests/test_turn_commit_workflow.py
  tests/test_turn_api.py tests/test_build_services.py
  tests/test_cleanup_surfaces.py tests/test_patterns.py
  tests/test_turn_workflow_service.py tests/test_turn_commit_adjudication.py`
  and then `scripts/gate.sh` pass. Draft actions retain
  their current request/response, error mapping and server-owned lifecycle
  semantics. `execute`, `start_draft`, `update_draft`, `preview_draft`,
  `cancel_draft`, `restart_draft`, legacy narration/world-mining/advance
  dependencies and draft-service injection are absent from
  `TurnWorkflowService`. The registry has a direct `turn_draft` provider;
  routes contain no `getattr` or fallback from workflow to draft. Commit remains
  one atomic store operation, stale/idempotent behavior is unchanged, and no
  narration or other post-commit side effect is introduced. Persisted commit,
  receipt evidence, exposed evidence and replay use the committed-effect
  metadata shape from T-1.4. No compatibility method, alias, dual constructor,
  dynamic collaborator lookup or dependency is added.
- **Patterns used/created:** PAT-SPEC-001 and PAT-ARCH-022 applied; none created.

## 4. Other Details
- **Risks:** Retiring a broad legacy class may leave tests coupled to its path; migrate only assertions whose canonical owner is now explicit.
- **Risks:** Reordering marking can mutate shared nested inputs; tests must prove copy isolation and the payload/result shapes.
- **Rollback plan:** Revert WP-1 as one diff; restore no compatibility bridge.
- **Patterns applied/created:** PAT-SPEC-001, PAT-ARCH-022; none created.
- **Non-goals:** PAT-ARCH-020/025/023 promotion, ADR or backlog changes, frontend work, narration redesign, new commit phases, schema/migration changes and broad display-module extraction.
