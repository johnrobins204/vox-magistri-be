---
id: SPEC-0051
requirement: REQ-0064
adr: ADR-0043
status: accepted
date: 2026-12-11
---

# Canonical overlapping turn and encounter shapes

## 1. Requirement
REQ-0064; [restatement](../requirements/LOG.md#req-0064). Architecture:
[ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).

- `app/models/character/ability.py` and concrete `Character` submodels are already canonical and complete; their code and consumers are not modified here.
- Creature/reference ability-score data is explicitly deferred and cannot block either package in this spec.
- Draft and action-economy plans use one action-economy-owned step union while retaining their distinct empty-plan lifecycle rules.
- Encounter intent, direct tool arguments and tool execution converge on one `EncounterSpec` owned by `encounter_schema.py`, with behavior preserved at each input boundary.

## 2. Test Spec
Run the focused pytest targets while each package is in progress. Tighten or add the characterization tests before changing that package's production modules; the package's own tests define its pass/fail contract.

### WP-1
- `T-1.1` — Validate the completed character ownership baseline. Expected: `Character.abilities` is the `AbilityScores` from `app/models/character/ability.py`, concrete character submodels remain typed, and character-model/action-economy character consumers keep their current validation and serialization. File: `tests/test_models_phase1_foundation.py`.
- `T-1.2` — Exercise ability modifiers through an existing `Character` consumer. Expected: current modifier calculations and rejection behavior are unchanged. File: `tests/test_character_mods.py`.
- `T-1.3` — Inspect the named completed character surfaces. Expected: no package code edit introduces a new `AbilityScores`, a compatibility alias, a `Creature` import, or `Any` for a concrete character submodel. File: `tests/test_models_phase1_foundation.py`.

### WP-2
- `T-2.1` — Validate all nine step kinds through both `TurnDraftPlan` and `ActionEconomyPlan`. Expected: both containers instantiate the exact same step classes, draft permits zero steps, action economy rejects zero steps, and both reject mixed rulesets and duplicate end-turn steps. File: `tests/test_turn_draft_contract.py`.
- `T-2.2` — Validate a draft plan carrying the closed `tool`, `args`, `target_id` and `target_ids` metadata, then validate the same data directly as an action-economy plan. Expected: workflow behavior can read the metadata, mechanics fields validate identically, no adapter is called, and mechanics-only serialization of `ActionEconomyPlan` does not expose draft/tool metadata. File: `tests/test_turn_draft_contract.py`.
- `T-2.3` — Run preview and commit workflows using the shared steps. Expected: ordering, preflight, target handling, tool calls, validation failures, committed effects and receipts match the characterized behavior. Files: `tests/test_turn_draft_contract.py`, `tests/test_turn_draft_service.py`, `tests/test_turn_commit_workflow.py`.
- `T-2.4` — Inspect the named turn and economy surfaces. Expected: `adapt_draft_plan` and Draft-prefixed duplicate step classes no longer exist, and preview/commit call sites construct `ActionEconomyPlan` directly. File: `tests/test_turn_draft_contract.py`.

### WP-3
- `T-3.1` — Build `EncounterSpec` values from `IntentResult`, mappings and direct tool arguments across level, region, edition, difficulty, family, theme, role and explicit CR bounds. Expected: normalization, precedence, accepted values, validation errors and CR outputs match current behavior. File: `tests/test_encounter_tool.py`.
- `T-3.2` — Assert `build_search` returns the `EncounterSpec` owned by `encounter_schema.py`. Expected: the mapper has no `EncounterSearch`, the tool has no local specification dataclass, and `_spec_from_mapped` is absent. File: `tests/test_encounter_tool.py`.
- `T-3.3` — Exercise tool declaration, help, filtering, candidate selection, rendering and metadata for direct arguments and mapped intent. Expected: region/edition matching, explicit CR overrides, difficulty mapping, random choice count, rendered fields and `ToolError` messages remain unchanged. File: `tests/test_encounter_tool.py`.

## 3. Work Packages

### WP-1: Characterize the completed canonical Character baseline
- **Code-writer:** Python Developer
- **Files:** `tests/test_models_phase1_foundation.py`, `tests/test_character_mods.py`.
- **Inputs:** The completed `AbilityScores` owner in `app/models/character/ability.py`; the concrete `Character` fields in `app/models/character/character.py`; existing consumers in `app/models/action_economy/actors.py` and `app/intelligence/character_mods.py`; [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).
- **Outputs:** A focused characterization/ownership guard proving the character implementation is complete and remains stable while WP-2 and WP-3 run; production code remains unchanged.
- **Acceptance criteria:** Complete `T-1.1` through `T-1.3`. Do not edit or relocate `app/models/character/ability.py`, `app/models/character/character.py`, character submodels, `app/models/action_economy/actors.py`, `app/intelligence/character_mods.py`, or serialized character payloads. Do not import, rename, test or project `app.reference.creatures` here. Any discovered Character drift is reported rather than solved through compatibility aliases or creature-model unification.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026.

### WP-2: Unify action-economy and draft steps
- **Code-writer:** Python Developer
- **Files:** `app/schemas/action_economy.py`, `app/schemas/turn.py`, `app/intelligence/turn_plan.py`, `app/services/turn/turn_draft_service.py`, `app/services/turn/turn_workflow_commit.py`, `tests/test_turn_draft_contract.py`, `tests/test_turn_draft_service.py`, `tests/test_turn_commit_workflow.py`.
- **Inputs:** The nine current action-economy step contracts; draft metadata (`tool`, `args`, `target_id`, `target_ids`); current preview and commit behavior; [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).
- **Outputs:** One canonical discriminated `PlanStep` union in `app/schemas/action_economy.py`; shared step classes carry the closed mechanics and draft/tool fields; `TurnDraftPlan` imports that union and permits an empty list; `ActionEconomyPlan` reuses it with a non-empty rule; services validate it directly.
- **Acceptance criteria:** Complete `T-2.1` through `T-2.4` test-first. Delete `adapt_draft_plan` and all imports/exports; delete Draft-prefixed duplicate step classes and imports. Keep plan containers closed and frozen where currently frozen, retain the 20-step limit and ruleset/end-turn checks, and preserve actor defaults. Shared steps keep workflow-visible metadata, but `ActionEconomyPlan`'s mechanics serialization excludes it. Preview, preflight, target resolution, action ordering, tool calls, failure messages, committed effects and receipts keep their characterized behavior. Do not touch Character, creature/reference ability data or encounter files.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026, PAT-ARCH-021, PAT-ARCH-022.

### WP-3: Reconcile encounter specifications
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/encounter_schema.py`, `app/intelligence/encounter_mapper.py`, `app/intelligence/tools/encounter.py`, `tests/test_encounter_tool.py`.
- **Inputs:** `IntentResult`; the current tool declaration; direct argument parser; difficulty-to-CR formula; direct level-to-CR table; candidate filtering, rendering and metadata; [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).
- **Outputs:** `encounter_schema.py` owns one closed `EncounterSpec` and the existing encounter tool declaration; `build_search` returns that model; `_resolve_spec` accepts direct arguments or mapped `IntentResult`/mapping input and returns it without a local dataclass or mapping adapter.
- **Acceptance criteria:** Complete `T-3.1` through `T-3.3` test-first. Remove `EncounterSearch`, the tool-local dataclass and `_spec_from_mapped`; retain direct parsing and intent mapping as distinct explicit input boundaries. Preserve the existing tool declaration and every currently accepted direct form, direct level-to-CR table and explicit CR precedence. Preserve the mapped-intent `difficulty` formula (`max(0, level - 2)` to `level + 1`, with easy/hard/deadly adjustments), and carry the currently accepted `family`, `theme` and `role` fields even where filtering does not yet consume them. Keep current help text, validation/ambiguity `ToolError` messages, filtering, random selection, rendered text and metadata. Do not import or reconcile creature ability-score models; do not touch turn or Character files.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026, PAT-ARCH-006, PAT-ARCH-011.

## 4. Other Details (at most ten lines)
- **Risks:** Step metadata could leak into mechanics serialization; encounter input paths currently use different CR rules and must remain distinguishable.
- **Rollback plan:** Revert one package's focused commit independently; restore only its previous step classes/adapter or encounter models and tests, without backlog mutation.
- **Patterns applied/created:** PAT-SPEC-001 (proposed), PAT-ARCH-006 (accepted), PAT-ARCH-011 (accepted), PAT-ARCH-021 (proposed), PAT-ARCH-022/PAT-ARCH-026 (accepted); no new pattern.
- **Non-goals:** Character/ability refactoring, creature/reference ability-score unification, data migrations, encounter balancing, draft lifecycle changes, action-economy semantic changes and frontend behavior.
