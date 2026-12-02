---
id: SPEC-0026
requirement: REQ-0032
adr: ADR-0021
status: accepted
date: 2026-12-02
---

# Build a session-local initiative and combat tracker

## 1. Requirement

REQ-0032 and ADR-0021.

- One active encounter MAY exist per session.
- Participants MUST persist name, side, initiative, HP, conditions, and stable order.
- The system MUST advance turns/rounds deterministically and support HP/condition
  updates.
- One participant MAY link to the session character; its HP/conditions MUST update
  that character snapshot.
- Narrator and side-chat prompts MUST include compact active encounter state.
- The frontend MUST expose a compact tracker.
- Attack resolution, action economy, damage automation, and full rules enforcement
  are explicitly out of scope.

## 2. Test Spec

Tests run without network/Ollama unless the package is frontend/manual.

### WP-1 tests

- Participant and encounter schemas reject invalid HP, duplicate ids, and invalid
  active participant references.
- Condition strings are normalized, bounded, deduplicated, and immutable at input
  boundaries.
- `CombatSide` emits stable API values.
- Files: `tests/test_encounter_models.py`.

### WP-2 tests

- Pure initiative ordering is stable for ties and follows creation order.
- First participant is active; advancing wraps and increments round.
- Removing the active participant selects a deterministic successor.
- Files: `tests/test_encounter_order.py`.

### WP-3 tests

- Migration v6 adds `sessions.encounter` and opens old-file databases.
- Store reads/writes return fresh encounter dictionaries.
- Unknown sessions raise `KeyError`; existing APIs remain stable.
- A linked player update writes HP/conditions to the session character in the same
  transaction.
- Files: session-store migration and encounter-store tests.

### WP-4 tests

- Service start/add/update/remove/advance/end flows enforce approved 400/404 cases.
- A linked player update changes both encounter and character state.
- Monster/NPC update never changes the character sheet.
- Files: `tests/test_encounter_service.py`.

### WP-5 tests

- REST routes have response models, return stable status codes, and serialize
  participants in turn order.
- Starting an active encounter returns 400; no encounter returns 404.
- Removing the final participant returns `200 null`; explicit ending returns 204.
- Participant PATCH requests reject explicit null values with 422.
- OpenAPI snapshot changes only for encounter routes/schemas.
- Files: route tests and `tests/test_openapi.py`.

### WP-6 tests

- A pure prompt builder renders a bounded encounter section.
- Both narrator and side-chat include active state; no encounter is a no-op.
- Current round, active participant, HP, and conditions are present.
- Prompt logs contain counts only.
- Files: `tests/test_encounter_prompt.py` and prompt-pipeline tests.

### WP-7 tests

- Frontend build passes.
- Manual checklist: tracker displays turn order, highlights active participant,
  advances, edits HP/conditions, ends encounter, and survives reload.
- Files: `frontend/` build plus a checked-in manual checklist in the spec.

### WP-8 tests

- No application or test import references deleted duplicate combat/effect modules.
- Existing character and model suites pass.
- Files: `tests/test_models_phase1_foundation.py`,
  `tests/test_models_phase3_inventory.py`, pattern checks.

## 3. Work Packages

### WP-1: Define encounter API models

- **Files:** `app/schemas/v1.py`, `app/models/` as appropriate, tests.
- **Inputs:** Existing pydantic and character conventions.
- **Outputs:** Encounter/participant payload and response models, normalized conditions.
- **Acceptance:** WP-1 tests pass; API boundaries are typed and bounded.
- **Patterns:** PAT-ARCH-005, PAT-ARCH-008.

### WP-2: Implement pure encounter transitions

- **Files:** `app/services/encounter.py` or equivalent pure helpers, tests.
- **Inputs:** WP-1 models.
- **Outputs:** Stable ordering, advance, add/remove, and update logic.
- **Acceptance:** WP-2 tests pass; helpers perform no I/O and do not mutate inputs.
- **Patterns:** PAT-ARCH-003 pure-builder style, project smallest-edit rule.

### WP-3: Persist encounters and linked character updates

- **Files:** `app/services/repos.py`, `app/type_defs.py`, migration/store tests.
- **Inputs:** PAT-ARCH-008 migration ladder and WP-1/2.
- **Outputs:** v6 encounter column, get/set/update encounter methods, atomic linked
  participant/character write-back.
- **Acceptance:** WP-3 tests pass; old files migrate; unknown ids and malformed writes
  remain explicit; no message-store behavior changes.
- **Patterns:** PAT-ARCH-002, PAT-ARCH-008.

### WP-4: Add encounter service

- **Files:** `app/services/encounter_service.py`, `app/services/build_services.py`,
  service tests.
- **Inputs:** WP-2 and WP-3.
- **Outputs:** Start/get/add/remove/update/advance/end operations and error mapping.
- **Acceptance:** WP-4 tests pass and character write-back occurs only for linked
  participants.
- **Patterns:** PAT-ARCH-002, PAT-ARCH-001.

### WP-5: Expose encounter REST routes

- **Files:** `app/api/v1/encounter.py`, router wiring, schemas/OpenAPI tests.
- **Inputs:** WP-4 service.
- **Outputs:** Session-scoped encounter routes with response models.
- **Acceptance:** WP-5 tests pass; 400/404 defaults and turn-order serialization are
  stable; OpenAPI is refreshed intentionally.
- **Patterns:** PAT-ARCH-005.

### WP-6: Inject encounter context

- **Files:** `app/intelligence/prompt_builders.py`,
  `app/services/inference_service.py`, prompt tests.
- **Inputs:** Stored encounter and existing system-prompt pipeline.
- **Outputs:** Bounded encounter section for narrator and side-chat jobs.
- **Acceptance:** WP-6 tests pass; no encounter is unchanged; counts-only logs; no
  direct store access enters prompt builders.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-004.

### WP-7: Build compact frontend tracker

- **Files:** `frontend/src/` only where existing app structure requires.
- **Inputs:** WP-5 routes and generated/shared API types pattern.
- **Outputs:** Compact encounter tracker with setup, ordered roster, active turn,
  HP/conditions, advance, remove, and end controls.
- **Acceptance:** Build passes and manual checklist is completed; no speculative
  combat automation or redesign of unrelated screens.
- **Patterns:** PAT-ARCH-014 for display-derived UI.

### WP-8: Remove dead duplicate combat modules

- **Files:** `app/models/character/combat.py`,
  `app/models/character/effects.py`, affected tests/imports.
- **Inputs:** WP-1 confirms the active `Character` model supplies needed conventions.
- **Outputs:** Removal of unused duplicate modules.
- **Acceptance:** WP-8 tests pass with no imports and no behavior change.
- **Patterns:** smallest-edit charter; cleanup must remain behavior-neutral.

## 4. Other Details

- **Risks:** write-back can create surprising character changes; strict validation and
  an explicit `character_link` prevent name-based mutation.
- **Rollback:** End encounters and stop exposing routes; migration v6 is append-only.
- **Patterns:** PAT-ARCH-002/003/005/008/014.
- **Manual frontend checklist:** start with the linked player plus one opponent;
  verify turn-order sorting and active highlight, advance through round wrap,
  edit HP and conditions, remove an opponent, reload and retain state, end the
  encounter, and confirm the linked player's HP/conditions remain on the character.
- **Concurrency:** service transitions use explicit read-modify-write operations;
  simultaneous multi-user editing is intentionally not supported in this slice.
- **Non-goals:** attack or damage calculation, initiative proficiency, death saves,
  action economy, spells, encounter balancing, campaign/scene schema, or multi-user
  simultaneous editing.
