---
id: SPEC-0051
requirement: REQ-0064
adr: ADR-0043
status: draft
date: 2026-12-11
---

# Canonical overlapping domain shapes

## 1. Requirement
REQ-0064; [restatement](../requirements/LOG.md#req-0064). Architecture: [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).

- Canonical models are owned near the domain concept; boundary projections preserve published JSON and reference-data forms.
- Character ability data, creature ability data and ability consumers share one in-process shape.
- Concrete Character spellcasting, progression, proficiency and skill state use typed domain models, never `Any`.
- Draft and action-economy plans share one step union while retaining different empty-plan lifecycle rules.
- Encounter mapping and tool execution consume one complete specification without changing selection, parsing or error behavior.

## 2. Test Spec
Run the focused pytest targets while each package is in progress. Add or tighten characterization and structural tests before changing the corresponding production module; the relevant failing tests define the cleanup's pass/fail contract.

### WP-1
- `T-1.1` — Assert that Character and Creature expose the same class from `app.models.character.identity` as their ability model, and that it validates all six scores. Expected: identity of the model class is shared, score bounds are enforced, and no second ability-score class remains in Character or creature modules. File: `tests/test_canonical_character_shapes.py`.
- `T-1.2` — Construct Character with spellcasting, progression, proficiencies and skills, then inspect its Pydantic field annotations. Expected: each field is the existing concrete character-domain type and none is annotated `Any`; valid legacy session forms normalize without changing serialized character payloads. File: `tests/test_canonical_character_shapes.py`.
- `T-1.3` — Exercise session and portable character round trips, creature JSON validation and character modifier helpers with canonical and boundary spellings. Expected: observable field names and values remain compatible, uppercase/short and reference/long spellings project correctly, and modifiers return the same results as before. Files: `tests/test_canonical_character_shapes.py`, `tests/test_character_mods.py`, `tests/test_creature_model.py`.
- `T-1.4` — Inspect named AST surfaces for duplicate class definitions and `Any` on the four Character fields. Expected: the canonical class declarations occur only in their owner modules and the four fields are concrete. File: `tests/test_canonical_character_shapes.py`.

### WP-2
- `T-2.1` — Validate all nine step kinds through both `TurnDraftPlan` and `ActionEconomyPlan`. Expected: both containers instantiate the exact same step classes, draft permits zero steps, action economy rejects zero steps, and both reject mixed rulesets and duplicate end-turn steps. File: `tests/test_turn_draft_contract.py`.
- `T-2.2` — Validate a draft plan containing closed server/tool metadata and use it directly as an action-economy plan. Expected: metadata remains available to draft/workflow behavior, action-economy serialization does not leak draft-only metadata, required mechanics fields are preserved, and no adapter call is required. File: `tests/test_turn_draft_contract.py`.
- `T-2.3` — Run preview and commit workflows using the canonical plan. Expected: action ordering, preview, tool preflight, target handling, validation failures and committed receipts match the current characterized behavior. Files: `tests/test_turn_draft_contract.py`, `tests/test_turn_commit_workflow.py`.
- `T-2.4` — Inspect production source/imports in the named turn and economy surfaces. Expected: no `adapt_draft_plan` symbol remains, no Draft-prefixed duplicate step class remains in `schemas/turn.py`, and workflow services construct/validate `ActionEconomyPlan` directly. File: `tests/test_turn_draft_contract.py`.

### WP-3
- `T-3.1` — Build encounter specifications from `IntentResult`, mappings and direct tool arguments covering level, region, edition, difficulty, family, theme, role and explicit CR bounds. Expected: normalized values, validation errors and difficulty-to-CR output equal the current behavior. Files: `tests/test_encounter_tool_contract.py`.
- `T-3.2` — Assert that `build_search` and the `/encounter` tool return and consume the `EncounterSpec` defined in `encounter_schema.py`. Expected: the mapper contains no `EncounterSearch`, the tool contains no local specification dataclass or mapping adapter, and both sides preserve the same object shape. File: `tests/test_encounter_tool_contract.py`.
- `T-3.3` — Characterize tool declaration, help, filtering, candidate selection, rendering and metadata for direct arguments and mapped intent. Expected: valid regions/editions, CR overrides, difficulty mapping, random choice count, rendered creature fields and result metadata are unchanged; invalid or ambiguous input raises the same `ToolError`. File: `tests/test_encounter_tool_contract.py`.

## 3. Work Packages

### WP-1: Canonicalize character and ability models
- **Code-writer:** Python Developer
- **Files:** `app/models/character/identity.py`, `app/models/character/character.py`, `app/models/character/__init__.py`, `app/models/__init__.py`, `app/reference/creatures.py`, `app/intelligence/character_mods.py`, `tests/test_canonical_character_shapes.py`, `tests/test_character_mods.py`, `tests/test_creature_model.py`.
- **Inputs:** Current character domain submodels in `identity.py`, `spellcasting.py`, `progression.py`, `proficiencies.py` and `skills.py`; existing session, portable and creature payload fixtures; [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).
- **Outputs:** `identity.AbilityScores` is the sole ability-score model; Character and Creature use it internally; Character concrete fields use `SpellcastingProfile`, `CharacterProgression`, `CharacterProficiencies` and `CharacterSkills`; explicit normalization/projection preserves existing external spellings; character modifiers use the canonical score API without dynamic per-call shape invention.
- **Acceptance criteria:** Complete `T-1.1` through `T-1.4` test-first. Character no longer declares duplicate ability, identity, skill, proficiency, spellcasting or progression models whose canonical counterparts exist under `app/models/character/`. Stored/session and portable Character JSON remains behavior-compatible, creature dataset JSON keeps its existing long-form ability keys, and ability/modifier, skill and save outputs remain unchanged. Unknown or invalid external fields still fail at the established boundary rather than being silently discarded. Do not add compatibility aliases; update imports/exports to canonical names.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026, PAT-ARCH-006.

### WP-2: Unify action-economy and draft steps
- **Code-writer:** Python Developer
- **Files:** `app/schemas/action_economy.py`, `app/schemas/turn.py`, `app/intelligence/turn_plan.py`, `app/services/turn_draft_service.py`, `app/services/turn_workflow_service.py`, `tests/test_turn_draft_contract.py`, `tests/test_turn_commit_workflow.py`.
- **Inputs:** The existing nine action-economy step contracts, draft-only metadata (`tool`, `args`, `target_id`, `target_ids`), and the current characterized preview/commit behavior; [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).
- **Outputs:** One canonical discriminated step union owned by `app.schemas.action_economy`; shared step types carry only closed mechanics plus the server-owned draft/tool metadata they currently need; `TurnDraftPlan` imports the union and permits an empty step list; `ActionEconomyPlan` reuses it with a non-empty rule; direct `ActionEconomyPlan` validation replaces adaptation.
- **Acceptance criteria:** Complete `T-2.1` through `T-2.4` test-first. `adapt_draft_plan` and its imports/exports are deleted, `schemas/turn.py` has no second set of Draft-prefixed step classes, and services use direct canonical validation. Draft metadata does not alter mechanics validation or leak from action-economy serialization. Preview and commit continue to produce the same accepted/rejected outcomes, tool calls, target behavior, receipts and plan errors for valid and invalid inputs. Keep the draft container frozen and preserve the existing 20-step limit and ruleset/end-turn checks.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026, PAT-ARCH-021, PAT-ARCH-022.

### WP-3: Reconcile encounter specifications
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/encounter_schema.py`, `app/intelligence/encounter_mapper.py`, `app/intelligence/tools/encounter.py`, `tests/test_encounter_tool_contract.py`.
- **Inputs:** `IntentResult`, the existing encounter tool declaration, `build_search`, direct argument parsing, level/difficulty CR rules, candidate filtering and rendering; [ADR-0043](../adr/0043-canonical-overlapping-domain-shapes.md).
- **Outputs:** `encounter_schema.py` owns one closed `EncounterSpec` covering accepted intent/filter fields and CR bounds and owns the tool declaration for that same contract; `build_search` returns it; the tool validates direct args and mapped intent into it without a local dataclass or mapping projection.
- **Acceptance criteria:** Complete `T-3.1` through `T-3.3` test-first. Remove `EncounterSearch`, the tool-local `EncounterSpec`, and `_spec_from_mapped`; retain direct-argument parsing as the input boundary and intent mapping as the schema boundary. Preserve current level/difficulty-to-CR behavior, level/region/edition and CR override precedence, accepted family/theme/role intent fields, random candidate selection, rendered text, metadata, help text and `ToolError` messages. No duplicate encounter model may remain in the three named modules.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-026, PAT-ARCH-006, PAT-ARCH-011.

## 4. Other Details (at most ten lines)
- **Risks:** Legacy character JSON may expose richer validation than the old `Any` fields; action draft metadata could leak unless projection is characterized; encounter mapper formulas differ from direct parsing.
- **Rollback plan:** Revert this spec's focused package commit; restore the prior serialization projections, step classes or encounter mapper independently without backlog mutation.
- **Patterns applied/created:** PAT-SPEC-001 (accepted), PAT-ARCH-006 (accepted), PAT-ARCH-011 (accepted), PAT-ARCH-021/PAT-ARCH-022 (proposed/accepted), PAT-ARCH-026 (proposed; already authored for ADR-0043).
- **Non-goals:** No character data migration, new abilities/game rules, API redesign, draft lifecycle change, action-economy semantics change, encounter balancing change or frontend behavior change.
