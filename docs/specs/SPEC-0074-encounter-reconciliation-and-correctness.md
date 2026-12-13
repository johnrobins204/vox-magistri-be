---
id: SPEC-0074
requirement: REQ-0081
adr: ADR-0055
status: draft
date: 2026-12-13
---

# Encounter reconciliation and correctness

## 1. Requirement
[REQ-0081](../requirements/LOG.md#L87) is governed by proposed
[ADR-0055](../adr/0055-encounter-reconciliation-and-correctness.md).

- Preserve the direct `/encounter` `LEVEL_CR_TABLE` policy, expose it through one
  pure projection for both direct and mapped inputs, and apply difficulty only
  to generated upper bounds; explicit bounds win.
- `EncounterSpec`, `TOOL_SCHEMA`, direct parsing and mapped intent MUST expose
  the same accepted encounter fields, excluding intent-envelope metadata.
- The tool consumes validated `Creature` values with explicit typed projections;
  recursive `Any`-based catalog, attribute and mapping fallbacks do not remain.
- Participant removal MUST prune the matching actor economy before
  `EncounterState` revalidation; start/add share one participant normalizer;
  advance converts only expected commit errors and propagates unexpected bugs.
- Routes, persistence, action-economy ownership and creature serialization remain
  unchanged.

## 2. Test Spec
Tests are written before production changes. Use the focused command for the
package (`pytest -q` on its named test files), then the normal repository gate.
Tool tests use validated `Creature` fixtures rather than dictionary or
`SimpleNamespace` stand-ins for the production catalog.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| T1.1 | Direct and mapped level-to-CR policy for levels 1–20 and `None`, `easy`, `hard`, `deadly`; candidate filtering for representative low/middle/high levels; explicit one-sided and two-sided bounds. | The two input paths produce the same `EncounterSpec` and candidate ids. The table lower/max pair is authoritative; easy subtracts 2, hard adds 2 and deadly adds 4 to the generated max, with max clamped to min. Explicit bounds override generated values, and omitted level generates no bounds. | `tests/test_encounter_tool.py` |
| T1.2 | Structural parity among `EncounterSpec`, `TOOL_SCHEMA`, parser-used names, `IntentResult` fields and `normalize_intent` output; discovery schema includes edition and CR bounds. | The accepted field set is exactly `level`, `region`, `edition`, `difficulty`, `family`, `theme`, `role`, `cr_min`, `cr_max`; missing or extra used/declared names fail. Only `tool`, `tags` and `confidence` are excluded as intent-envelope metadata. | `tests/test_encounter_tool.py` |
| T1.3 | Typed `Creature` filtering and rendering, including CR, edition aliases (`5e`/`2014`, `5.5e`/`2024`), and a region word in explicitly projected Creature-owned text such as a trait description. | Only the typed fixture matching all filters is offered to RNG; rendered text and meta preserve id, name, CR, size, type and alignment, with no recursive catalog fallback. | `tests/test_encounter_tool.py` |
| T1.4 | Real `ToolService` discovery/invocation with the server-owned typed creature catalog. | The discoverable encounter tool selects the `Creature` from the default context; a client replacement catalog cannot alter the result. | `tests/test_encounter_tool_service.py` |
| T1.5 | Source-level typing guard for the encounter catalog consumer. | The production tool has no `Any`-typed creature APIs, `_get` mapping/attribute probing, or recursive `_flatten` fallback for reference creatures. | `tests/test_encounter_tool.py` |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| T2.1 | Pure participant removal when removing active middle, active last, active predecessor and a sole participant. | Successful copies have only participant ids in `actor_economies`; active successor and round semantics remain deterministic; final removal yields inactive state with no participants, active id or economies. | `tests/test_encounter_service.py` |
| T2.2 | Service and API deletion of an existing participant, followed by read and revalidation; deletion of the final participant. | Service deletion succeeds without `EncounterState` validation failure, returns remaining state with no stale economy key and can be read again. `DELETE /participants/{id}` returns 200 for an existing participant, and the last deletion returns JSON `null`; unknown id remains 404. | `tests/test_encounter_service.py`; `tests/test_encounter_api.py` |
| T2.3 | Linked participant and default-NPC normalization through start and add. | Both operations use the same one-way normalizer: linked HP/conditions come from the current session `Character`; unlinked missing profiles receive the same default `NPCProfile`; participant copies validate and ordering is retained. | `tests/test_encounter_service.py` |
| T2.4 | Advance commit failure mapping with injected `KeyError`, `ValueError` and unexpected `RuntimeError`. | Expected key/value failures become `EncounterError(409)`; the unexpected `RuntimeError` propagates and is not wrapped as 500. A source guard confirms `advance` has no broad `Exception` handler. | `tests/test_encounter_service.py` |

## 3. Work Packages

### WP-1: Reconcile encounter input policy and typed creatures
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/encounter_schema.py`;
  `app/intelligence/encounter_mapper.py`;
  `app/intelligence/intent_models.py`;
  `app/intelligence/intent_normalizer.py`;
  `app/intelligence/tools/encounter.py`;
  `tests/test_encounter_tool.py`;
  `tests/test_encounter_tool_service.py`.
- **Inputs:** The canonical `Creature` Pydantic model is loaded at service build
  time and supplied as `context["reference"]["creatures"]`; `EncounterSpec` is
  owned by `encounter_schema.py`; ADR-0055 option 1 and PAT-ARCH-004/006 are the
  governing contracts. Existing `tests/creature_fixtures.make_creature` is
  available as a test input.
- **Outputs:** One pure level/difficulty CR projection used by direct and mapped
  boundaries; one nine-field encounter declaration; normalized intent that
  carries edition and explicit CR bounds; and one typed `Creature`-only selection
  and rendering path.
- **Acceptance criteria:** Direct `_parse_args` and `build_search` use the same
  level table and difficulty adjustments, with no generated CR bounds when level
  is absent and independent explicit-bound override. `TOOL_SCHEMA`,
  `EncounterSpec`, parser-used names, `IntentResult` encounter fields and
  normalized intent agree on the exact field set in T1.2. Tool discovery succeeds.
  Catalog APIs are typed `Creature`, and matching/rendering read only model fields
  and explicit text projections, with no generic mapping/attribute probing or
  recursive fallback. All WP-1 Test Spec entries pass.
- **Patterns used/created:** PAT-ARCH-004 and PAT-ARCH-006 applied;
  PAT-ARCH-026 semantics applied without a status edit; none created.

### WP-2: Reconcile encounter removal, normalization and advance failures
- **Code-writer:** Python Developer
- **Files:** `app/services/encounter_transitions.py`;
  `app/services/encounter_service.py`;
  `tests/test_encounter_service.py`;
  `tests/test_encounter_api.py`.
- **Inputs:** `EncounterState` requires every actor-economy key to identify a
  participant and initializes missing entries during validation; encounter
  deletion is exposed by the existing participant DELETE route; linked
  character and default NPC normalization rules are defined by the existing
  `Character`, `CombatParticipant` and `NPCProfile` models.
- **Outputs:** Removal transitions that prune economies atomically with
  participant removal; successful service/API deletion of existing and final
  participants; one shared typed participant normalizer called by start and add;
  and narrow advance commit error translation.
- **Acceptance criteria:** Every successful removal result revalidates
  immediately with no stale economy ids, preserving the active successor and
  round rules in T2.1. Service and route deletion of an existing id returns
  successfully, and final deletion clears the stored encounter. Start and add
  retain current linked HP/conditions and default-NPC behavior through one
  normalizer returning `CombatParticipant`. `advance` maps `KeyError`/`ValueError`
  to `EncounterError(409)` but does not catch or wrap an unexpected exception.
  All WP-2 Test Spec entries pass and no route, storage contract or
  action-economy ownership change is introduced.
- **Patterns used/created:** PAT-ARCH-018 applied; none created.

## 4. Other Details (at most ten lines)
- **Risks:** A changed mapped CR range is intentional; typed fixtures may expose prior tests that depended on unsupported loose objects.
- **Rollback plan:** Revert the two package commits independently, preserving ADR-0055 and this spec as the review record.
- **Patterns applied/created:** PAT-ARCH-004/006/018 and ADR-0043 semantics; proposed PAT-ARCH-026 applied semantically. No pattern created or status changed.
- **Human decision required:** Approve or explicitly authorize execution under proposed ADR-0055 before implementation.
- **Non-goals:** Route/storage redesign, migrations, creature model or JSON changes, action-economy ownership, frontend changes, broad cleanup, production hardening.
