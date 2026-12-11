---
id: SPEC-0053
requirement: REQ-0066
adr: ADR-0045
status: draft
date: 2026-12-11
---

# App-owned dependency wiring and acyclic service layers

## 1. Requirement

[REQ-0066](../requirements/LOG.md#req-0066). Architecture decision:
[ADR-0045](../adr/0045-app-owned-dependency-wiring.md).

- The FastAPI application owns the service registry on `app.state`; no module-global registry is permitted.
- Dependency providers read request application state, and the turn route receives its workflow through `Depends`.
- Schemas remain data-only; shared input limits come from a neutral module.
- Domain models used by action economy and attack are imported at module scope after the import graph is made acyclic.
- Prompt behavior remains unchanged while `prompt_builders.py` becomes the canonical pure implementation home.

## 2. Test Spec

Tests are network-free and use in-memory stores, FastAPI dependency overrides, AST checks for named boundaries, and string characterization before refactoring. Production edits follow the tests in each package.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Create two apps with distinct service objects and resolve dependencies through each app | Each provider returns only that app's object; one app cannot observe the other's registry | `tests/test_dependency_wiring.py` |
| T-1.2 | Override `get_turn_workflow_service` and submit every turn lifecycle action | The override receives every dispatch directly; the route never performs a service lookup inside the handler, and established status/error mapping remains intact | `tests/test_dependency_wiring.py` |
| T-1.3 | Inspect `app/deps.py` and `app/factory.py` | Neither file defines `_services` or `set_services`; `create_app` installs the supplied registry on `app.state`; named getters accept request context | `tests/test_dependency_wiring.py` |
| T-1.4 | Run existing route and WebSocket integration suites after test access moves to `app.state.services` | Session, opening, turn, world and WebSocket behavior is unchanged and no test relies on a process-global getter | `tests/test_turn_api.py`, `tests/test_websocket.py`, `tests/test_build_services.py`, `tests/test_campaign_notes_api.py`, `tests/test_encounter_api.py`, `tests/test_session_character_api.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Inspect imports from `app/schemas/turn.py` | The turn schema imports no `app.services` module and obtains `MAX_INPUT_CHARS` from the neutral limits module | `tests/test_schema_import_boundaries.py` |
| T-2.2 | Inspect `app/schemas/` import edges | Schema modules contain no runtime service imports | `tests/test_schema_import_boundaries.py` |
| T-2.3 | Submit exact-limit and over-limit prompts/dialogue through REST, WebSocket and turn validation | Responses preserve the current 4096-character acceptance boundary and existing 400/422 error behavior | `tests/test_turn_workflow_classification.py`, `tests/test_message_corrections_api.py`, `tests/test_messages_corrections.py`, `tests/test_websocket.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | AST-inspect `action_economy_service.py` and `tools/attack.py` | Neither file contains function-local imports from `app.models`; `Character`, `EncounterState`, and action-economy contracts are module-scope dependencies | `tests/test_domain_import_boundaries.py` |
| T-3.2 | Import the action-economy service and attack tool, then exercise plan preparation, preview, commit and attack preflight with real in-memory fixtures | Existing validation, copy, resource, target, damage, and error outcomes remain unchanged | `tests/test_action_economy_service.py`, `tests/test_action_economy_store.py`, `tests/test_action_economy_attack.py`, `tests/test_attack_tool.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Capture representative session and long-form guidance outputs before moving implementation | Exact text, section order, spacing, fallbacks, and list rendering remain byte-for-byte for representative campaign contexts and all four guidance modes | `tests/test_prompt_consolidation.py` |
| T-4.2 | Capture representative `WorldGuide.build_prompt` output | The compact `WORLD_GUIDANCE:` JSON format, sorted-key serialization, and values remain byte-for-byte | `tests/test_prompt_consolidation.py` |
| T-4.3 | Inspect prompt modules after consolidation | `prompt_builders.py` owns `CampaignContext` and the pure builders for both semantics; `prompting.py`, `prompts.py`, and `world_guide.py` expose thin adapters/re-exports with no duplicated construction logic | `tests/test_prompt_consolidation.py` |
| T-4.4 | Re-run the established prompt pipeline and cleanup suites | Narration, adjudication, voice, recap, tool, campaign and WorldGuide callers retain their public imports and output semantics; `prompt_builders.py` remains free of runtime service, store, transport and `app.deps` imports | `tests/test_prompt_cleanup.py`, `tests/test_prompt_builders.py`, `tests/test_prompt_pipeline.py`, `tests/test_patterns.py` |

## 3. Work Packages

### WP-1: Move service providers to FastAPI app state
- **Code-writer:** Python Developer
- **Files:** `tests/test_dependency_wiring.py` (new),
  `app/deps.py`, `app/factory.py`, `app/main.py`, `app/api/v1/turn.py`,
  `tests/test_build_services.py`, `tests/test_turn_api.py`,
  `tests/test_websocket.py`, `tests/test_campaign_notes_api.py`,
  `tests/test_encounter_api.py`, `tests/test_session_character_api.py`.
- **Inputs:** `create_app(services=...)` remains the construction boundary; services may still be a dictionary or the currently supported attr-access object.
- **Outputs:** `app.state.services` owns the registry; request-aware named providers; a turn handler parameter injected with `Depends(get_turn_workflow_service)`; direct runtime/test registry consumers use explicit app-owned state rather than dependency functions.
- **Acceptance criteria:** Remove `_services` and `set_services`; do not introduce a global fallback or compatibility alias. Preserve provider names, missing-service responses, lifecycle behavior, and all route contracts. `turn_workflow` must not call a getter inside the handler or use a function-local dependency import. App A and app B state are isolated. Tests T-1.1–T-1.4 pass.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-025; no new pattern.

### WP-2: Make request limits schema-neutral
- **Code-writer:** Python Developer
- **Files:** `tests/test_schema_import_boundaries.py` (new), `app/limits.py` (new),
  `app/schemas/turn.py`, `app/services/messages.py`, `app/api/v1/session.py`,
  `app/api/v1/ws.py`, `tests/test_turn_workflow_classification.py`,
  `tests/test_message_corrections_api.py`, `tests/test_messages_corrections.py`.
- **Inputs:** The current `MAX_INPUT_CHARS` behavior is 4096 and all named callers share that boundary.
- **Outputs:** One neutral owner for the constant, service/API/schema imports that point to it, and structural checks preventing schema-to-service imports.
- **Acceptance criteria:** The value and all validation/status behavior remain unchanged. `app/schemas/` has no import of `app.services`; remove the old service-layer re-export/import dependency rather than adding an alias. Tests T-2.1–T-2.3 pass.
- **Patterns used/created:** PAT-ARCH-025, PAT-SPEC-001; no new pattern.

### WP-3: Hoist domain model imports to acyclic module scope
- **Code-writer:** Python Developer
- **Files:** `tests/test_domain_import_boundaries.py` (new),
  `app/services/action_economy_service.py`, `app/intelligence/tools/attack.py`,
  and existing behavioral tests `tests/test_action_economy_service.py`,
  `tests/test_action_economy_store.py`, `tests/test_action_economy_attack.py`,
  `tests/test_attack_tool.py`.
- **Inputs:** `Character`, `EncounterState`, and action-economy plan contracts are canonical models; their module graph must be inspected before moving imports.
- **Outputs:** Module-scope model imports in both named production files and removal of every function-local `app.models` import used to conceal dependency direction.
- **Acceptance criteria:** No local model imports remain in either file; no circular-import workaround or service locator is added. Existing action-economy preview/commit, attack damage, target, economy, and validation behavior is unchanged. If a real cycle is exposed, fix its owning edge without moving it into another local import. Tests T-3.1–T-3.2 pass.
- **Patterns used/created:** PAT-ARCH-025, PAT-SPEC-001; PAT-ARCH-020 and PAT-ARCH-021 contracts remain unchanged.

### WP-4: Consolidate pure prompt builders without semantic drift
- **Code-writer:** Python Developer
- **Files:** `tests/test_prompt_consolidation.py` (new),
  `app/intelligence/prompt_builders.py`, `app/intelligence/prompting.py`,
  `app/intelligence/prompts.py`, `app/intelligence/world_guide.py`.
- **Inputs:** Existing long-form session/world guidance and compact `WorldGuide` outputs are the characterization baselines; PAT-ARCH-003 purity is authoritative.
- **Outputs:** Pure canonical builders and their prompt-only types/constants in `prompt_builders.py`; `prompting.py`, `prompts.py`, and `WorldGuide` delegate or re-export without restating formatting logic.
- **Acceptance criteria:** Preserve public import paths and exact representative output strings. Long-form and compact world-guidance semantics remain distinct. Adapters contain no independent text/layout assembly, and moving code introduces no I/O, runtime service, store, transport, `app.deps`, or `sqlite3` import into `prompt_builders.py`. Tests T-4.1–T-4.4 pass.
- **Patterns used/created:** PAT-ARCH-003, PAT-ARCH-025, PAT-SPEC-001; no new pattern.

## 4. Other Details (at most ten lines)
- **Risks:** App-state isolation can expose tests that relied on global state; prompt extraction can silently alter whitespace or JSON ordering.
- **Rollback plan:** Revert one work package independently; keep characterization tests to identify any behavior drift.
- **Patterns applied:** PAT-ARCH-001, PAT-ARCH-003, PAT-ARCH-020, PAT-ARCH-021, PAT-ARCH-025 (proposed), PAT-SPEC-001 (proposed).
- **Patterns created:** None; PAT-ARCH-025 already exists for ADR-0045.
- **Non-goals:** Lifespan-owned construction, typed service-container redesign, prompt wording changes, API changes, action-economy/turn behavior changes, and cleanup assigned to REQ-0067.
