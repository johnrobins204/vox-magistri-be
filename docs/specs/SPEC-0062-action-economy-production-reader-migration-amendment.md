---
id: SPEC-0062
requirement: REQ-0072
adr: ADR-0050
amends: SPEC-0060
status: draft
date: 2026-12-11
---

# Action-economy production reader migration amendment

## 1. Requirement

[REQ-0072](../requirements/LOG.md#req-0072). This amendment extends
[SPEC-0060](./SPEC-0060-action-economy-compatibility-removal.md) after
[SPEC-0061](./SPEC-0061-action-economy-fixture-migration-amendment.md), under
accepted [ADR-0050](../adr/0050-action-economy-compatibility-removal.md).

- Production readers use one strict `Character`/`NPCProfile` interpretation:
  `identity`, `hit_points`, `progression`, economy submodels and long-form
  `AbilityScores` names; removed flat or uppercase stored fields are not read.
- Abbreviated roll/attack vocabulary and uppercase ability labels may remain at
  the user/output boundary, but must be translated only to canonical long-form
  typed fields.
- Prompt, world detection, encounter and mutation behavior remains unchanged;
  only the field-access and serialization path changes.
- No fallback, alias, compatibility constructor, projection, serializer,
  decoder, permissive validator or shim is allowed.

## 2. Test Spec

Run the exact named pytest files offline. Tests assert observable behavior with
canonical fixtures; they do not relax output, expected-count, cleanup or
code-habit assertions.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Read character abilities through the `/roll` and `/attack` production paths | Canonical long-form scores produce the same modifiers, roll metadata, weapon choice, preflight behavior and error behavior as before | `tests/test_character_mods.py`, `tests/test_roll_character.py`, `tests/test_attack_tool.py` |
| T-1.2 | Build chat, campaign and opening prompts from canonical nested character fields | Name, species/subspecies selection, class display, total level, HP, AC, abilities and conditions preserve the existing bounded prompt behavior; no flat field is consulted | `tests/test_character_section.py`, `tests/test_opening_narration.py`, `tests/test_campaign_prompt.py`, `tests/test_prompt_canonical_package.py`, `tests/test_prompt_pipeline.py` |
| T-1.3 | Mine world candidates while a canonical Character exists | `identity.name` is used as the mention stoplist value and detection count/content behavior is unchanged | `tests/test_world_detection_worker.py`, `tests/test_detect_replay.py`, `tests/test_world_injection.py` |
| T-1.4 | Compact narration state and serialize linked-encounter or mutation state | Canonical Character and participant `NPCProfile` values round-trip through compact display, encounter and game-mutation consumers without a dict legacy branch or field projection | `tests/test_encounter_service.py`, `tests/test_game_mutation_service.py`, `tests/test_mutation_workflow.py`, `tests/test_combat_mutation.py`, `tests/test_game_mutation_api.py` |
| T-1.5 | Inspect the named production scope and execute all named tests | No production reader references removed flat/uppercase Character fields, and no fallback/shim/alias/decoder is introduced; directly changed outputs and mechanics remain covered | The files in WP-1 |

## 3. Work Packages

### WP-1: Migrate canonical production readers and direct tests
- **Code-writer:** Python Developer
- **Files:**
  Production: `app/intelligence/character_mods.py`,
  `app/intelligence/prompts/chat.py`,
  `app/intelligence/prompts/workflow.py`,
  `app/intelligence/tools/attack.py`,
  `app/intelligence/tools/roll.py`,
  `app/intelligence/tools/narrate.py`,
  `app/services/inference_service.py`,
  `app/services/encounter_service.py`,
  `app/services/game_mutation_service.py`,
  `app/services/game_mutation_workflow.py`.
  Tests: `tests/test_character_mods.py`,
  `tests/test_roll_character.py`,
  `tests/test_attack_tool.py`,
  `tests/test_character_section.py`,
  `tests/test_opening_narration.py`,
  `tests/test_campaign_prompt.py`,
  `tests/test_prompt_canonical_package.py`,
  `tests/test_prompt_pipeline.py`,
  `tests/test_world_detection_worker.py`,
  `tests/test_detect_replay.py`,
  `tests/test_world_injection.py`,
  `tests/test_encounter_service.py`,
  `tests/test_game_mutation_service.py`,
  `tests/test_mutation_workflow.py`,
  `tests/test_combat_mutation.py`,
  `tests/test_game_mutation_api.py`.
- **Inputs:** SPEC-0060 canonical models/boundaries and SPEC-0061 canonical
  fixtures exist. `Character` fields are `identity.name`,
  `identity.species_slug`, `identity.subspecies_slug`, `hit_points`,
  `progression.classes`/`total_level`, `ac`, `conditions` and long-form
  `abilities`; encounter participants own typed `npc_profile` values.
  `ADR-0050` is accepted.
- **Outputs:** The listed production consumers strictly validate/read canonical
  typed values and explicitly translate external roll abbreviations to
  long-form ability fields. Prompt/display/encounter/mutation outputs and
  serialization remain equivalent for canonical input. Direct test fixtures
  and dereferences in the listed tests use only canonical paths.
- **Acceptance criteria:** T-1.1 through T-1.5 pass. A raw canonical persisted
  Character is validated once at the relevant consumer boundary before typed
  nested access; NPC state is read from `npc_profile` rather than a projected
  profile. No reader uses flat `name`, `lineage`, `species_id`, `char_class`,
  `level`, `hp_current`, `hp_max` or uppercase ability-score keys for Character
  documents. Roll/attack UI abbreviations and displayed abbreviations remain
  supported only as input/output labels. Encounter recharge and
  character/encounter/audit commit paths retain copy-first and atomic behavior.
  No file outside this exact list is edited, and no fallback, alias, shim,
  decoder, compatibility serializer/property or migration is added.
- **Patterns used/created:** PAT-ARCH-021 and PAT-ARCH-026 applied;
  PAT-SPEC-001 applied to the focused cleanup; none created.

## 4. Other Details
- **Risks:** A field-path-only migration could accidentally alter prompt bytes or mutation state; preserve values and observable output except unavoidable canonical source paths.
- **Rollback plan:** Revert only WP-1's exact named files; no data migration or runtime compatibility rollback exists.
- **Patterns applied/created:** PAT-ARCH-021, PAT-ARCH-026, PAT-SPEC-001; none created.
- **Non-goals:** unrelated backlog/schema work, code-habit expected-count changes, prompt-cleanup assertions, new ADRs/patterns, frontend, persistence migration, dependencies or production-hardening.
