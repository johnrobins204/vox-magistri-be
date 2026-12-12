---
id: SPEC-0061
requirement: REQ-0072
adr: ADR-0050
amends: SPEC-0060
status: draft
date: 2026-12-11
---

# Action-economy fixture migration amendment

## 1. Requirement

[REQ-0072](../requirements/LOG.md#req-0072). This amendment extends
[SPEC-0060](./SPEC-0060-action-economy-compatibility-removal.md) under
[ADR-0050](../adr/0050-action-economy-compatibility-removal.md); it adds no
architecture and requires no new ADR.

- Authorize only fixture migration in the named test files; production files
  are unchanged.
- Character fixtures use canonical `identity.name`, `hit_points`, `progression`
  and long-form ability names.
- Participant fixtures use canonical typed `NPCProfile`, resource and
  spellcasting shapes; compatibility spellings are not restored.
- Preserve each test's mechanics and observable intent; only setup literals,
  directly dependent dereferences and result paths required by the migration
  may change.

## 2. Test Spec

Run the complete named pytest set offline after the fixture edits. The evidence
is fixture acceptance plus unchanged test intent: no compatibility decoder,
production change or unrelated assertion allowance is introduced.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Construct, persist, submit and consume Character fixtures in the named suites | Every Character-shaped fixture uses `identity.name`, canonical `hit_points`, `progression.classes` and long-form ability keys; existing mechanics and prompt/store/API outcomes remain unchanged | The named files in WP-1 |
| T-1.2 | Construct participant/NPC economy fixtures in the named suites | `NPCProfile`, resources and spellcasting are supplied through their canonical typed submodels, with no legacy profile, resource-count, slot or spell spelling retained | The named files in WP-1 |
| T-1.3 | Execute the complete migration-only file set | All named test files pass; unrelated expected counts, prompt cleanup, backlog/code-habit tests and production behavior are not relaxed | The named files in WP-1 and `pytest` |

## 3. Work Packages

### WP-1: Migrate the remaining canonical test fixtures
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_resolutions.py`,
  `tests/test_attack_tool.py`, `tests/test_campaign_prompt_api.py`,
  `tests/test_character_dice_dispatch.py`, `tests/test_character_wiring.py`,
  `tests/test_combat_mutation.py`, `tests/test_detect_replay.py`,
  `tests/test_encounter_store.py`, `tests/test_game_mutation_api.py`,
  `tests/test_prompt_pipeline.py`, `tests/test_session_character_store.py`,
  `tests/test_turn_api.py`, `tests/test_turn_store.py`,
  `tests/test_world_detection_worker.py`,
  `tests/test_world_injection.py` and
  `tests/test_mutation_store.py` (identity fixture only).
- **Inputs:** SPEC-0060's WP-2 through WP-4 canonical models and boundaries are
  in place; failures in this file set arise from old test fixture documents.
  `Character`, `NPCProfile`, `PersistentResourceState` and
  `SpellcastingProfile` are the current typed contracts.
- **Outputs:** Canonical fixture literals and directly required fixture
  construction in the listed files, plus updates to assertions that directly
  read the migrated fields. Character data uses `identity.name`, nested
  `hit_points.current/maximum/temporary`, `progression.classes` and ability keys
  `strength`, `dexterity`, `constitution`, `intelligence`, `wisdom`, `charisma`.
  NPC data is a typed `NPCProfile`; economy resources and spell slots/spells use
  their canonical typed models. The `test_mutation_store.py` edit, if still
  needed, is limited to the Character identity fixture and its direct dependent
  identity expectations.
- **Acceptance criteria:** T-1.1 through T-1.3 pass. Existing numeric values,
  mechanics, call paths, prompt intent, audit behavior and expected output
  remain the same unless a direct canonical field path requires an equivalent
  assertion update. No file outside the explicit list is edited. No
  compatibility constructor, legacy alias, projection, serializer, decoder,
  shim or permissive validator is added. Backlog, production code, pattern,
  ADR, frontend, code-habit, prompt-cleanup expected-count and unrelated
  regression assertions are not changed.
- **Patterns used/created:** PAT-SPEC-001 and PAT-ARCH-026 applied; none created.

## 4. Other Details
- **Risks:** A broad fixture rewrite could mask a behavior regression; keep values and assertion intent fixed.
- **Rollback plan:** Revert only this package's named test-file edits; no runtime or data rollback is needed.
- **Patterns applied/created:** PAT-SPEC-001, PAT-ARCH-026; none created.
- **Non-goals:** Production, architecture, backlog, prompt cleanup, code-habit, frontend, schema, persistence, dependency or ADR changes.
