# Deterministic Codebase Audit Report
- **Generated:** 2026-12-17 01:34:46 UTC
- **Root:** vox-magistri-be
- **Owned files:** 570
- **Scope contract:** docs/audit/audit-scope.json

Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.

## Scope inventory & largest files

| Extension | Files | Lines |
| :--- | ---: | ---: |
| `.css` | 33 | 4,151 |
| `.py` | 390 | 66,908 |
| `.ts` | 72 | 10,224 |
| `.tsx` | 75 | 10,892 |
| **Total** | **570** | **92,175** |

### Top 15 largest owned files

| Lines | File |
| ---: | :--- |
| 1,463 | `tests/architecture/test_patterns.py` |
| 1,155 | `app/services/inference_service.py` |
| 924 | `tests/inference/test_prompt_canonical_package.py` |
| 886 | `tests/architecture/test_req0079_domain_boundaries.py` |
| 823 | `tests/api/test_ws_session.py` |
| 747 | `tests/api/test_turn_api.py` |
| 746 | `tests/tools/test_tool_calling.py` |
| 742 | `tests/repos/test_store_migration.py` |
| 741 | `app/repos/turns.py` |
| 735 | `tests/repos/test_repo_helpers.py` |
| 735 | `frontend/src/types.ts` |
| 690 | `tests/inference/test_inference_streaming.py` |
| 677 | `frontend/src/shared/lib/api.ts` |
| 659 | `tests/tools/test_slash_dispatch.py` |
| 577 | `frontend/src/shared/lib/character.ts` |

## Ruff structural diagnostics (app)

```text
app/api/v1/ws.py:75:11: PLR0911 Too many return statements (7 > 6)
app/api/v1/ws.py:204:11: PLR0913 Too many arguments in function definition (6 > 5)
app/api/v1/ws.py:204:11: PLR0911 Too many return statements (7 > 6)
app/api/v1/ws.py:240:11: C901 `_await_reply` is too complex (11 > 10)
app/api/v1/ws.py:317:11: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/adjudication.py:69:5: C901 `assemble_adjudication_state` is too complex (13 > 10)
app/intelligence/adjudication.py:69:5: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/adjudication.py:69:5: PLR0912 Too many branches (15 > 12)
app/intelligence/prompts/chat.py:86:5: C901 `build_bounded_canon_narrative_context` is too complex (12 > 10)
app/intelligence/prompts/chat.py:340:5: PLR0913 Too many arguments in function definition (7 > 5)
app/intelligence/prompts/chat.py:434:5: PLR0913 Too many arguments in function definition (15 > 5)
app/intelligence/prompts/formats.py:21:5: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/prompts/one_shot.py:30:9: PLR0911 Too many return statements (9 > 6)
app/intelligence/tools/encounter.py:124:5: C901 `_parse_args` is too complex (19 > 10)
app/intelligence/tools/encounter.py:124:5: PLR0912 Too many branches (20 > 12)
app/repos/__init__.py:97:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/__init__.py:134:9: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/__init__.py:164:9: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/__init__.py:284:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/__init__.py:303:9: PLR0913 Too many arguments in function definition (7 > 5)
app/repos/messages.py:215:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/repo_helpers.py:230:5: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/turns.py:159:5: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/turns.py:369:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/turns.py:437:9: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/turns.py:501:9: PLR0913 Too many arguments in function definition (7 > 5)
app/repos/turns.py:633:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/turns.py:690:9: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/world.py:47:9: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_effects.py:200:5: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_executor.py:97:9: PLR0913 Too many arguments in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:158:9: PLR0913 Too many arguments in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:264:9: PLR0913 Too many arguments in function definition (6 > 5)
app/services/action_economy/action_economy_executor.py:280:9: PLR0913 Too many arguments in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:414:5: PLR0913 Too many arguments in function definition (12 > 5)
app/services/action_economy/action_economy_resolutions.py:80:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/action_economy/action_economy_resolutions.py:120:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/action_economy/action_economy_resolutions.py:248:5: PLR0913 Too many arguments in function definition (9 > 5)
app/services/action_economy/action_economy_service.py:73:9: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_service.py:158:9: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_service.py:213:9: PLR0913 Too many arguments in function definition (8 > 5)
app/services/action_economy/action_economy_service.py:239:9: PLR0913 Too many arguments in function definition (6 > 5)
app/services/adjudication_pipeline.py:88:5: C901 `_fallback_outcome` is too complex (11 > 10)
app/services/game_mutation_service.py:103:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/inference_service.py:739:9: PLR0913 Too many arguments in function definition (8 > 5)
app/services/inference_service.py:874:9: PLR0913 Too many arguments in function definition (6 > 5)
app/services/inference_service.py:1006:9: PLR0913 Too many arguments in function definition (6 > 5)
app/services/turn/turn_draft_service.py:349:9: PLR0913 Too many arguments in function definition (9 > 5)
app/services/turn/turn_plan_guide.py:40:9: PLR0911 Too many return statements (9 > 6)
app/services/turn/turn_workflow_commit.py:189:5: PLR0913 Too many arguments in function definition (9 > 5)
app/services/turn/turn_workflow_commit.py:229:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/turn/turn_workflow_display.py:7:5: PLR0913 Too many arguments in function definition (12 > 5)
app/services/turn/turn_workflow_display.py:103:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/turn/turn_workflow_projection.py:49:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/world_mining.py:24:5: PLR0913 Too many arguments in function definition (6 > 5)
app/type_defs.py:55:9: PLR0913 Too many arguments in function definition (7 > 5)
app/type_defs.py:136:9: PLR0913 Too many arguments in function definition (6 > 5)
app/type_defs.py:152:9: PLR0913 Too many arguments in function definition (14 > 5)
app/type_defs.py:176:9: PLR0913 Too many arguments in function definition (8 > 5)
app/type_defs.py:206:9: PLR0913 Too many arguments in function definition (6 > 5)
app/type_defs.py:221:9: PLR0913 Too many arguments in function definition (8 > 5)
app/type_defs.py:359:9: PLR0913 Too many arguments in function definition (8 > 5)
app/type_defs.py:371:9: PLR0913 Too many arguments in function definition (6 > 5)
scripts/backlog.py:265:5: C901 `main` is too complex (11 > 10)
scripts/detect_replay.py:66:5: C901 `_scan` is too complex (11 > 10)
scripts/ingestion/classes.py:142:5: C901 `build_class_catalog` is too complex (24 > 10)
scripts/ingestion/classes.py:142:5: PLR0912 Too many branches (23 > 12)
scripts/ingestion/classes.py:142:5: PLR0915 Too many statements (68 > 50)
scripts/ingestion/rules_conditions.py:97:5: C901 `build_records` is too complex (11 > 10)
Found 69 errors.
Classification: analyzer-complete
```

## Radon cyclomatic complexity (app)

```text
/home/johnro/vox-magistri-be/app/api/v1/turn.py
    F 225:0 turn_workflow - C (12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py
    F 204:0 _dispatch_reply_event - C (11)
    F 240:0 _await_reply - C (11)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py
    F 69:0 assemble_adjudication_state - C (17)
    F 47:0 _reject_non_json - C (12)
/home/johnro/vox-magistri-be/app/intelligence/client.py
    M 233:4 OllamaClient.embed - C (15)
/home/johnro/vox-magistri-be/app/intelligence/embeddings.py
    F 4:0 cosine_similarity - C (11)
/home/johnro/vox-magistri-be/app/intelligence/monster_blocks.py
    F 156:0 find_creature - C (14)
    F 46:0 _header_lines - C (11)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py
    F 86:0 build_bounded_canon_narrative_context - C (17)
    F 225:0 select_recap_turns - C (17)
    F 292:0 build_encounter_section - C (17)
    F 158:0 build_character_section - C (15)
    F 256:0 pack_recap_turns - C (11)
    F 385:0 select_world_entities - C (11)
/home/johnro/vox-magistri-be/app/intelligence/prompts/workflow.py
    F 23:0 build_opening_narration_prompt - C (18)
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py
    F 46:0 run - C (15)
    F 180:0 _lookup - C (12)
/home/johnro/vox-magistri-be/app/intelligence/tools/encounter.py
    F 124:0 _parse_args - C (20)
/home/johnro/vox-magistri-be/app/intelligence/tools/narrate.py
    F 53:0 run - C (20)
    F 119:0 _load_latest_committed_turn - C (17)
    F 399:0 _build_adjudication_state - C (11)
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py
    F 318:0 run - C (14)
    F 222:0 _embed_question - C (13)
/home/johnro/vox-magistri-be/app/intelligence/world_mentions.py
    F 230:0 _tally_runs - C (15)
    F 140:0 _runs - C (11)
    F 261:0 _filter_and_build_candidates - C (11)
/home/johnro/vox-magistri-be/app/models/character/character.py
    M 166:4 Character.from_portable_document - C (12)
/home/johnro/vox-magistri-be/app/models/encounter.py
    C 45:0 EncounterState - C (15)
    M 57:4 EncounterState._validate_participants - C (14)
/home/johnro/vox-magistri-be/app/reference/classes.py
    C 34:0 ClassCatalogEntry - C (11)
/home/johnro/vox-magistri-be/app/repos/db.py
    M 179:4 SqliteDatabase._migrate - C (11)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py
    F 271:0 validate_audit_target - C (11)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_effects.py
    F 129:0 validate_pending_damage - C (11)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py
    M 97:4 ActionEconomyExecutor.execute - C (16)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py
    F 80:0 resolve_check - C (13)
    F 120:0 resolve_save - C (12)
    F 157:0 resolve_spell - C (12)
    F 202:0 resolve_resource - C (12)
    F 248:0 dispatch_step_resolution - C (12)
/home/johnro/vox-magistri-be/app/services/adjudication_pipeline.py
    F 88:0 _fallback_outcome - C (18)
/home/johnro/vox-magistri-be/app/services/encounter_transitions.py
    F 93:0 remove_participant - C (18)
    F 149:0 apply_combat_outcome - C (13)
    F 44:0 advance_turn - C (12)
/home/johnro/vox-magistri-be/app/services/inference_service.py
    M 1027:4 OllamaInferenceService.embed - C (11)
/home/johnro/vox-magistri-be/app/services/tool_service.py
    M 169:4 ToolService.invoke - C (17)
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py
    M 67:4 TurnDraftService.start_turn - C (19)
    M 518:4 TurnDraftService._preview_whole_plan - C (14)
    M 349:4 TurnDraftService._record_interview - C (12)
/home/johnro/vox-magistri-be/app/services/turn/turn_plan_guide.py
    M 40:4 TurnPlanGuide.plan - C (12)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_display.py
    F 7:0 build_commit_payload - C (11)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_projection.py
    F 49:0 committed_display_result - C (15)
    F 102:0 replay_committed_result - C (12)
/home/johnro/vox-magistri-be/scripts/audit_test_evidence.py
    F 199:0 main - C (14)
/home/johnro/vox-magistri-be/scripts/backlog.py
    F 265:0 main - C (11)
/home/johnro/vox-magistri-be/scripts/detect_replay.py
    F 66:0 _scan - C (20)
/home/johnro/vox-magistri-be/scripts/ingestion/armor.py
    F 58:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/backgrounds.py
    F 67:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/classes.py
    F 142:0 build_class_catalog - F (42)
    F 120:0 _validate_class_document - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/core.py
    F 212:0 build_records - C (16)
    F 190:0 _assign_ids - C (15)
    F 89:0 _creature_fields - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/creatures.py
    F 175:0 build_records - C (16)
    F 245:0 measure - C (15)
    F 127:0 _transform - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/feats.py
    F 69:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/magicitems.py
    F 65:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/rules_conditions.py
    F 97:0 build_records - D (23)
    F 58:0 _transform - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/sections.py
    F 74:0 build_records - C (19)
/home/johnro/vox-magistri-be/scripts/ingestion/spells.py
    F 96:0 build_records - C (16)
    F 41:0 _transform - C (13)
/home/johnro/vox-magistri-be/scripts/ingestion/weapons.py
    F 62:0 build_records - C (16)

74 blocks (classes, functions, methods) analyzed.
Average complexity: C (14.445945945945946)
Classification: analyzer-complete
```

## Radon maintainability index (app)

```text
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py - C (8.57)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py - B (15.06)
/home/johnro/vox-magistri-be/app/repos/turns.py - B (9.73)
/home/johnro/vox-magistri-be/app/services/inference_service.py - C (6.53)
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py - B (12.64)
/home/johnro/vox-magistri-be/scripts/ingestion/core.py - B (18.63)
Classification: analyzer-complete
```

## Vulture dead code (app)

```text

Classification: analyzer-complete
```

## Python architecture boundaries (app)

```text
Checked 152 app modules: 0 circular dependencies, 0 layer boundary violations.
Classification: analyzer-complete
```

## Ruff test hygiene

```text
All checks passed!
Classification: analyzer-complete
```

## Python test protection evidence

```text
TOOL-ERROR: Missing mutation evidence: /home/johnro/vox-magistri-be/mutmut.txt
Run: mutmut run && mutmut results > mutmut.txt
Classification: tool-error
```

## Biome frontend diagnostics

```text
/home/johnro/vox-magistri-be/frontend/src/features/campaign-browser/useNewCampaignModal.ts:66:47 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    64 │   );
    65 │ 
  > 66 │   const handleGenerate = useCallback(async () => {
       │                                               ^^^
    67 │     if (generating || starting || locked) return;
    68 │     const brief = prompt;
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/campaign-browser/useNewCampaignModal.ts:94:30 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    93 │   const handleStart = useCallback(
  > 94 │     async (event: FormEvent) => {
       │                              ^^^
    95 │       event.preventDefault();
    96 │       if (starting || generating || !prompt.trim()) {
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/CharacterRosterModal.tsx:125:52 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 28 detected (max: 15).
  
    123 │                   <div hidden={selected !== undefined}>
    124 │                     <ul className="roster-list">
  > 125 │                       {characters?.map((candidate) => (
        │                                                    ^^^
    126 │                         <li
    127 │                           key={candidate.id}
  
  i Please refactor this function to reduce its complexity score from 28 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/CharacterRosterModal.tsx:18:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 33 detected (max: 15).
  
    16 │ }
    17 │ 
  > 18 │ export function CharacterRosterModal({
       │                 ^^^^^^^^^^^^^^^^^^^^
    19 │   open,
    20 │   onClose,
  
  i Please refactor this function to reduce its complexity score from 33 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/wizard/ConsequenceSelector.tsx:24:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 22 detected (max: 15).
  
    22 │   | { kind: 'no-parent' }
    23 │ 
  > 24 │ export function ConsequenceSelector({
       │                 ^^^^^^^^^^^^^^^^^^^
    25 │   label,
    26 │   selectedId,
  
  i Please refactor this function to reduce its complexity score from 22 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/editor/characterValidation.ts:168:98 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    166 │   timestamp('economy_profile.resources.updated_at', character.economy_profile.resources.updated_at)
    167 │   for (const collection of ['features', 'inventory_charges'] as const) {
  > 168 │     Object.entries(character.economy_profile.resources[collection]).forEach(([key, rawResource]) => {
        │                                                                                                  ^^^
    169 │       const path = `economy_profile.resources.${collection}.${key}`
    170 │       if (!key) errors.push(`${path} has an empty key`)
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/editor/characterValidation.ts:34:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    32 │ ])
    33 │ 
  > 34 │ export function validationErrors(character: Character): string[] {
       │                 ^^^^^^^^^^^^^^^^
    35 │   const errors: string[] = []
    36 │   const required = (path: string, value: string, max?: number) => {
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/ReferenceBrowser.tsx:9:4 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 19 detected (max: 15).
  
     7 │   catalog,
     8 │   onClose,
   > 9 │ }) => {
       │    ^^^
    10 │   const { query, loading, error, entries, setQuery, reload } =
    11 │     useReferenceBrowser(catalog);
  
  i Please refactor this function to reduce its complexity score from 19 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/Composer.tsx:9:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 34 detected (max: 15).
  
     7 │ export type { ComposerProps } from "./types";
     8 │ 
   > 9 │ export function Composer({
       │                 ^^^^^^^^
    10 │   mode,
    11 │   draft,
  
  i Please refactor this function to reduce its complexity score from 34 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/NarrativeLog.tsx:97:37 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 27 detected (max: 15).
  
    95 │           </p>
    96 │         ) : (
  > 97 │           log.visible.map((message) => {
       │                                     ^^^
    98 │             if (isAdmin(message)) {
    99 │               if (message.role === "user") {
  
  i Please refactor this function to reduce its complexity score from 27 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/NarrativeLog.tsx:12:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 16 detected (max: 15).
  
    10 │ import { useNarrativeLog } from "./useNarrativeLog";
    11 │ 
  > 12 │ export function NarrativeLog({
       │                 ^^^^^^^^^^^^
    13 │   messages: all,
    14 │   entities,
  
  i Please refactor this function to reduce its complexity score from 16 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useComposer.ts:80:69 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    78 │   };
    79 │ 
  > 80 │   const handleKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
       │                                                                     ^^^
    81 │     if (mode !== "chat" || !open) return;
    82 │     if (event.key === "ArrowDown") {
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/components/NarrativeBubble.tsx:12:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 33 detected (max: 15).
  
    10 │ import type { NarrativeBubbleProps, PinStatus } from "../types";
    11 │ 
  > 12 │ export function NarrativeBubble({
       │                 ^^^^^^^^^^^^^^^
    13 │   message,
    14 │   entities,
  
  i Please refactor this function to reduce its complexity score from 33 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useNarrativeLog.ts:54:47 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 16 detected (max: 15).
  
    52 │   const replies = useMemo(() => replyIndex(messages), [messages]);
    53 │ 
  > 54 │   const { visible, hiddenCount } = useMemo(() => {
       │                                               ^^^
    55 │     if (activeView === "admin" || expanded || messages.length === 0) {
    56 │       return { visible: messages, hiddenCount: 0 };
  
  i Please refactor this function to reduce its complexity score from 16 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/components/PlanStepFields.tsx:7:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    5 │ import { ABILITIES, STEP_KINDS } from "../sessionLogic";
    6 │ 
  > 7 │ export function PlanStepFields({
      │                 ^^^^^^^^^^^^^^
    8 │   step,
    9 │   index,
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/turns/draftSync.ts:63:27 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 37 detected (max: 15).
  
    61 │     }
    62 │     const operationSession = sessionId;
  > 63 │     const run = (async () => {
       │                           ^^^
    64 │       while (true) {
    65 │         const server = turnDraftRef.current;
  
  i Please refactor this function to reduce its complexity score from 37 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useSessionSync.ts:73:22 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    72 │   const handleSocketEvent = useCallback(
  > 73 │     (event: WsEvent) => {
       │                      ^^^
    74 │       if (event.type === "entry" && event.entry.role === "user") {
    75 │         setActiveMessageId(event.entry.id);
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useSessionSync.ts:143:28 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 28 detected (max: 15).
  
    141 │   useEffect(() => {
    142 │     let mounted = true;
  > 143 │     const start = async () => {
        │                            ^^^
    144 │       try {
    145 │         const intel = await getIntelStatus();
  
  i Please refactor this function to reduce its complexity score from 28 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useSessionSocket.ts:247:35 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    245 │     };
    246 │ 
  > 247 │     socket.onmessage = (rawEvent) => {
        │                                   ^^^
    248 │       if (disposed) return;
    249 │ 
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/turns/turnsLogic.ts:57:7 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    55 │       action: (draftId: string, revision: number) => Promise<void>,
    56 │       options?: { requireDraft?: boolean; lockDuringSave?: boolean },
  > 57 │     ) => {
       │       ^^^
    58 │       if (!sessionId || actionInFlightRef.current) return;
    59 │       const current = sync.turnDraftRef.current;
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/shared/lib/manualWorldPin.ts:45:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    43 │ }
    44 │ 
  > 45 │ function boundedNotes(narration: string, selection: string): string {
       │          ^^^^^^^^^^^^
    46 │   const ranges = sentenceRanges(narration)
    47 │   const selectionIndex = narration.indexOf(selection)
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

Checked 147 files in 37ms. No fixes applied.
Found 21 warnings.
Classification: analyzer-complete
```

## Dependency-cruiser frontend graph

```text

✔ no dependency violations found (166 modules, 531 dependencies cruised)
Classification: analyzer-complete
```

## Wallace stylesheet metrics

```text
CSS ANALYZER COVERAGE
Expected files: 33
Analyzed files: 33
Failed files: 0
Coverage: 100.0%

AGGREGATE CSS METRICS
rules: 490
selectors: 561
declarations: 2105
important: 5
id_selectors: 0
empty_rules: 0
media_queries: 18
bytes: 102046
Classification: analyzer-complete
```

## Stylelint stylesheet diagnostics

```text

Classification: analyzer-complete
```

## JSCPD duplication

```text
Clone found (python):
 - [1m[32mtests/world/test_world_injection.py[39m[22m [86:5 - 96:7] (10 lines, 91 tokens)
   [1m[32mtests/world/test_world_injection.py[39m[22m [62:11 - 72:6]

Clone found (python):
 - [1m[32mtests/turn/test_turn_commit_workflow.py[39m[22m [364:12 - 375:15] (11 lines, 83 tokens)
   [1m[32mtests/turn/test_turn_commit_workflow.py[39m[22m [309:13 - 320:14]

Clone found (python):
 - [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [245:2 - 255:5] (10 lines, 97 tokens)
   [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [184:2 - 195:7]

Clone found (python):
 - [1m[32mtests/repos/test_store_migration.py[39m[22m [212:2 - 223:13] (11 lines, 95 tokens)
   [1m[32mtests/repos/test_store_migration.py[39m[22m [186:5 - 197:12]

Clone found (python):
 - [1m[32mtests/repos/test_repo_helpers.py[39m[22m [686:2 - 702:5] (16 lines, 119 tokens)
   [1m[32mtests/repos/test_repo_helpers.py[39m[22m [664:2 - 680:9]

Clone found (python):
 - [1m[32mtests/reference/test_rules_hybrid_search.py[39m[22m [104:9 - 120:7] (16 lines, 102 tokens)
   [1m[32mtests/reference/test_rules_hybrid_search.py[39m[22m [62:9 - 78:9]

Clone found (python):
 - [1m[32mtests/reference/test_reference_species_loader.py[39m[22m [126:12 - 138:68] (12 lines, 113 tokens)
   [1m[32mtests/reference/test_reference_species_loader.py[39m[22m [113:4 - 125:64]

Clone found (python):
 - [1m[32mtests/ingestion/test_ingest_rules.py[39m[22m [66:11 - 80:2] (14 lines, 121 tokens)
   [1m[32mtests/ingestion/test_open5e_attribution.py[39m[22m [47:53 - 62:4]

Clone found (python):
 - [1m[32mtests/ingestion/test_ingest_open5e.py[39m[22m [38:2 - 51:18] (13 lines, 115 tokens)
   [1m[32mtests/ingestion/test_open5e_attribution.py[39m[22m [49:4 - 81:15]

Clone found (python):
 - [1m[32mtests/inference/test_prompt_pipeline.py[39m[22m [333:5 - 343:7] (10 lines, 113 tokens)
   [1m[32mtests/inference/test_prompt_pipeline.py[39m[22m [311:5 - 321:7]

Clone found (python):
 - [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [83:6 - 93:15] (10 lines, 88 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [62:8 - 72:9]

Clone found (python):
 - [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [202:49 - 212:5] (10 lines, 79 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [163:59 - 174:20]

Clone found (python):
 - [1m[32mtests/inference/test_inference_reply.py[39m[22m [200:25 - 212:51] (12 lines, 128 tokens)
   [1m[32mtests/inference/test_inference_reply.py[39m[22m [83:7 - 95:35]

Clone found (python):
 - [1m[32mtests/character/test_character_dice_dispatch.py[39m[22m [41:7 - 53:4] (12 lines, 110 tokens)
   [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [515:2 - 526:11]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_validation.py[39m[22m [51:47 - 61:10] (10 lines, 80 tokens)
   [1m[32mtests/campaign/test_campaign_validation.py[39m[22m [41:44 - 50:2]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [98:56 - 108:17] (10 lines, 98 tokens)
   [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [19:63 - 31:12]

Clone found (python):
 - [1m[32mtests/architecture/test_req0079_ws_generation_fence.py[39m[22m [89:14 - 101:20] (12 lines, 114 tokens)
   [1m[32mtests/architecture/test_req0079_ws_generation_fence.py[39m[22m [62:14 - 74:13]

Clone found (python):
 - [1m[32mtests/architecture/test_code_habits_inventory.py[39m[22m [109:5 - 121:7] (12 lines, 86 tokens)
   [1m[32mtests/architecture/test_code_habits_inventory.py[39m[22m [86:5 - 99:5]

Clone found (python):
 - [1m[32mtests/api/test_ws_session.py[39m[22m [208:19 - 218:5] (10 lines, 80 tokens)
   [1m[32mtests/api/test_ws_session.py[39m[22m [192:4 - 202:90]

Clone found (python):
 - [1m[32mtests/api/test_ws_session.py[39m[22m [243:6 - 255:13] (12 lines, 130 tokens)
   [1m[32mtests/api/test_ws_session.py[39m[22m [221:2 - 233:12]

Clone found (python):
 - [1m[32mtests/api/test_session_character_api.py[39m[22m [17:6 - 29:15] (12 lines, 90 tokens)
   [1m[32mtests/character/test_character_section.py[39m[22m [18:2 - 30:2]

Clone found (python):
 - [1m[32mtests/adjudication/test_turn_commit_adjudication.py[39m[22m [109:2 - 120:7] (11 lines, 85 tokens)
   [1m[32mtests/adjudication/test_turn_commit_adjudication.py[39m[22m [72:2 - 83:9]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_resolutions.py[39m[22m [123:5 - 134:10] (11 lines, 88 tokens)
   [1m[32mtests/action_economy/test_action_economy_resolutions.py[39m[22m [97:5 - 108:5]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_legacy.py[39m[22m [118:2 - 138:2] (20 lines, 129 tokens)
   [1m[32mtests/api/test_session_character_api.py[39m[22m [28:2 - 49:2]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [72:3 - 102:67] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [38:2 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [106:9 - 128:10] (22 lines, 296 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 94:6]

Clone found (python):
 - [1m[32mscripts/ingestion/sections.py[39m[22m [57:52 - 68:15] (11 lines, 101 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [47:42 - 58:3]

Clone found (python):
 - [1m[32mscripts/ingestion/sections.py[39m[22m [70:12 - 80:73] (10 lines, 91 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [58:2 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/sections.py[39m[22m [90:11 - 121:35] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [77:2 - 93:8] (16 lines, 166 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [42:2 - 58:4]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [128:2 - 156:8] (28 lines, 340 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [74:2 - 136:8]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [165:2 - 183:8] (18 lines, 165 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [106:2 - 124:13]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [213:8 - 230:2] (17 lines, 177 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [177:2 - 162:2]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [41:12 - 71:72] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [38:2 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [75:13 - 106:61] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [108:5 - 131:75] (23 lines, 254 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 162:70]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [135:13 - 146:13] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [166:9 - 177:9]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [146:13 - 163:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [177:9 - 162:2]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [43:1 - 62:7] (19 lines, 202 tokens)
   [1m[32mscripts/ingestion/sections.py[39m[22m [49:1 - 58:3]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [65:10 - 75:66] (10 lines, 94 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [58:11 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [79:8 - 110:55] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [112:5 - 135:69] (23 lines, 228 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 128:71]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [139:8 - 150:8] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [166:9 - 177:9]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [150:8 - 167:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [177:9 - 162:2]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [151:2 - 181:77] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [38:2 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [185:12 - 216:75] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [218:5 - 236:16] (18 lines, 187 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 123:7]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [328:12 - 345:2] (17 lines, 189 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [145:10 - 162:2]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [12:27 - 25:6] (13 lines, 89 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [71:2 - 84:10]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [36:15 - 49:13] (13 lines, 142 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [29:11 - 42:9]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [46:5 - 71:2] (25 lines, 300 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [89:2 - 114:7]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [90:2 - 103:7] (13 lines, 159 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [128:2 - 141:12]

Clone found (python):
 - [1m[32mscripts/ingestion/config.py[39m[22m [36:2 - 69:2] (33 lines, 132 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [10:2 - 45:26]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [39:7 - 62:14] (23 lines, 211 tokens)
   [1m[32mscripts/ingestion/feats.py[39m[22m [39:9 - 58:3]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [61:13 - 73:72] (12 lines, 108 tokens)
   [1m[32mscripts/ingestion/feats.py[39m[22m [63:2 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [77:14 - 108:61] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [110:5 - 133:75] (23 lines, 228 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 128:71]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [137:14 - 148:14] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [166:9 - 177:9]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [148:14 - 165:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [177:9 - 162:2]

Clone found (python):
 - [1m[32mscripts/ingestion/armor.py[39m[22m [34:26 - 64:74] (30 lines, 271 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [38:16 - 68:75]

Clone found (python):
 - [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57]

Clone found (python):
 - [1m[32mscripts/ingestion/armor.py[39m[22m [101:5 - 124:70] (23 lines, 228 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 128:71]

Clone found (python):
 - [1m[32mscripts/ingestion/armor.py[39m[22m [128:8 - 139:8] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [166:9 - 177:9]

Clone found (python):
 - [1m[32mscripts/ingestion/armor.py[39m[22m [139:8 - 156:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/spells.py[39m[22m [177:9 - 162:2]

Clone found (css):
 - [1m[32mfrontend/src/styles/components/NarrativeLogComposer.css[39m[22m [19:2 - 31:2] (12 lines, 115 tokens)
   [1m[32mfrontend/src/styles/components/NarrativeLogCorrections.css[39m[22m [72:2 - 84:2]

Clone found (javascript):
 - [1m[32mfrontend/src/shared/ui/EntityCard.test.tsx[39m[22m [76:7 - 99:5] (23 lines, 209 tokens)
   [1m[32mfrontend/src/shared/ui/EntityCard.test.tsx[39m[22m [62:2 - 94:7]

Clone found (typescript):
 - [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [180:54 - 194:4] (14 lines, 148 tokens)
   [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [147:52 - 137:2]

Clone found (typescript):
 - [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [225:66 - 241:9] (16 lines, 185 tokens)
   [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [147:52 - 140:13]

Clone found (tsx):
 - [1m[32mfrontend/src/features/session/NarrationEntityCards.test.tsx[39m[22m [174:5 - 185:6] (11 lines, 88 tokens)
   [1m[32mfrontend/src/features/session/NarrationEntityCards.test.tsx[39m[22m [91:6 - 103:4]

Clone found (javascript):
 - [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [45:14 - 125:2] (80 lines, 923 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [26:14 - 45:5]

Clone found (javascript):
 - [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [45:2 - 165:6] (120 lines, 1314 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [45:8 - 45:5]

Clone found (tsx):
 - [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [98:13 - 111:2] (13 lines, 94 tokens)
   [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [47:15 - 60:10]

Clone found (tsx):
 - [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [130:8 - 149:6] (19 lines, 114 tokens)
   [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [60:10 - 79:6]

Clone found (typescript):
 - [1m[32mfrontend/src/features/character-builder/wizard/catalogAdapters.test.ts[39m[22m [87:2 - 115:7] (28 lines, 217 tokens)
   [1m[32mfrontend/src/shared/lib/api.test.ts[39m[22m [278:2 - 306:3]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceTile.test.tsx[39m[22m [7:18 - 19:10] (12 lines, 99 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 22:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceSelector.test.tsx[39m[22m [23:22 - 38:65] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 22:79]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceSelector.test.tsx[39m[22m [158:2 - 169:33] (11 lines, 76 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceSelector.test.tsx[39m[22m [126:2 - 138:37]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 22:79]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [377:2 - 387:7] (10 lines, 91 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [315:5 - 326:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.coverage.test.tsx[39m[22m [240:37 - 255:55] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 22:79]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [9:1 - 19:2] (10 lines, 97 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [9:1 - 20:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [19:2 - 56:3] (37 lines, 283 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [22:5 - 59:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [132:19 - 145:3] (13 lines, 106 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 20:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [277:10 - 292:71] (15 lines, 188 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [211:9 - 227:71]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [46:19 - 59:2] (13 lines, 114 tokens)
   [1m[32mfrontend/src/shared/shell/AboutModal.test.tsx[39m[22m [17:13 - 30:3]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [125:5 - 142:20] (17 lines, 124 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [86:2 - 103:30]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [191:5 - 222:16] (31 lines, 187 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [86:2 - 103:30]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [241:2 - 260:7] (19 lines, 130 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [123:2 - 103:9]

Clone found (tsx):
 - [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [154:2 - 166:6] (12 lines, 122 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [135:2 - 147:5]

Clone found (tsx):
 - [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [415:14 - 428:9] (13 lines, 170 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [385:12 - 200:18]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [32:2 - 50:48] (18 lines, 164 tokens)
   [1m[32mfrontend/src/App.newCampaign.test.tsx[39m[22m [25:2 - 43:34]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [135:6 - 161:3] (26 lines, 188 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterRosterModal.test.tsx[39m[22m [47:4 - 73:2]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [219:2 - 246:6] (27 lines, 162 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterRosterModal.test.tsx[39m[22m [173:7 - 200:9]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [175:10 - 189:2] (14 lines, 88 tokens)
   [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [134:9 - 148:2]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_resolutions.py[39m[22m [120:13 - 131:18] (11 lines, 172 tokens)
   [1m[32mapp/services/action_economy/action_economy_resolutions.py[39m[22m [80:14 - 91:19]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [97:8 - 108:16] (11 lines, 103 tokens)
   [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [213:8 - 224:2]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [418:5 - 429:77] (11 lines, 135 tokens)
   [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [101:2 - 112:79]

Clone found (python):
 - [1m[32mapp/services/game_mutation_service.py[39m[22m [287:9 - 297:11] (10 lines, 103 tokens)
   [1m[32mapp/services/game_mutation_service.py[39m[22m [255:9 - 265:8]

Clone found (python):
 - [1m[32mapp/repos/sessions.py[39m[22m [3:1 - 15:14] (12 lines, 95 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [4:1 - 16:27]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [80:9 - 90:7] (10 lines, 97 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [340:7 - 350:12]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [95:9 - 107:7] (12 lines, 115 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [367:7 - 379:3]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [134:5 - 146:7] (12 lines, 121 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [437:5 - 449:32]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [162:14 - 175:7] (13 lines, 176 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [688:9 - 701:4]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [182:12 - 199:4] (17 lines, 89 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [708:21 - 724:5]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [282:5 - 294:7] (12 lines, 109 tokens)
   [1m[32mapp/repos/messages.py[39m[22m [213:13 - 225:25]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [301:9 - 314:7] (13 lines, 127 tokens)
   [1m[32mapp/repos/world.py[39m[22m [45:2 - 58:10]

Clone found (python):
 - [1m[32mapp/reference/spells.py[39m[22m [11:6 - 21:6] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/reference/sections.py[39m[22m [11:8 - 21:7] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/reference/rules.py[39m[22m [11:5 - 21:12] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/reference/magicitems.py[39m[22m [11:10 - 21:5] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/reference/feats.py[39m[22m [21:5 - 32:13] (11 lines, 95 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:7]

Clone found (python):
 - [1m[32mapp/reference/creatures.py[39m[22m [32:9 - 42:5] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/reference/conditions.py[39m[22m [11:10 - 21:4] (10 lines, 88 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 21:4]

Clone found (python):
 - [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/intelligence/workflows/rules.py[39m[22m [36:27 - 48:28] (12 lines, 87 tokens)
   [1m[32mapp/intelligence/workflows/rules.py[39m[22m [20:25 - 32:26]

Clone found (python):
 - [1m[32mapp/intelligence/tools/monster.py[39m[22m [34:1 - 47:4] (13 lines, 92 tokens)
   [1m[32mapp/services/turn/turn_plan_guide.py[39m[22m [16:9 - 29:6]

Clone found (python):
 - [1m[32mapp/intelligence/encounter_schema.py[39m[22m [53:5 - 64:4] (11 lines, 127 tokens)
   [1m[32mapp/intelligence/intent_models.py[39m[22m [8:5 - 19:5]

Clone found (python):
 - [1m[32mapp/intelligence/encounter_mapper.py[39m[22m [7:1 - 31:4] (24 lines, 99 tokens)
   [1m[32mapp/intelligence/tools/encounter.py[39m[22m [42:1 - 64:17]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [55:5 - 65:2] (10 lines, 122 tokens)
   [1m[32mapp/repos/world.py[39m[22m [47:5 - 58:10]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [152:5 - 163:2] (11 lines, 185 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [690:5 - 175:20]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [176:5 - 187:2] (11 lines, 120 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [437:5 - 449:32]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [220:5 - 235:6] (15 lines, 133 tokens)
   [1m[32mapp/type_defs.py[39m[22m [175:2 - 188:4]

[90m┌────────────[39m[90m┬────────────────[39m[90m┬─────────────[39m[90m┬──────────────[39m[90m┬──────────────[39m[90m┬──────────────────[39m[90m┬───────────────────┐[39m
[90m│[39m[31m Format     [39m[90m│[39m[31m Files analyzed [39m[90m│[39m[31m Total lines [39m[90m│[39m[31m Total tokens [39m[90m│[39m[31m Clones found [39m[90m│[39m[31m Duplicated lines [39m[90m│[39m[31m Duplicated tokens [39m[90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m python     [90m│[39m 379            [90m│[39m 63881       [90m│[39m 566689       [90m│[39m 93           [90m│[39m 1461 (2.29%)     [90m│[39m 14098 (2.49%)     [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m css        [90m│[39m 33             [90m│[39m 4118        [90m│[39m 25144        [90m│[39m 1            [90m│[39m 12 (0.29%)       [90m│[39m 115 (0.46%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m typescript [90m│[39m 68             [90m│[39m 10136       [90m│[39m 93422        [90m│[39m 3            [90m│[39m 58 (0.57%)       [90m│[39m 550 (0.59%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m javascript [90m│[39m 70             [90m│[39m 5159        [90m│[39m 52988        [90m│[39m 3            [90m│[39m 223 (4.32%)      [90m│[39m 2446 (4.62%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m tsx        [90m│[39m 74             [90m│[39m 10817       [90m│[39m 106171       [90m│[39m 22           [90m│[39m 372 (3.44%)      [90m│[39m 2936 (2.77%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m [1mTotal:[22m     [90m│[39m 624            [90m│[39m 94111       [90m│[39m 844414       [90m│[39m 122          [90m│[39m 2126 (2.26%)     [90m│[39m 20145 (2.39%)     [90m│[39m
[90m└────────────[39m[90m┴────────────────[39m[90m┴─────────────[39m[90m┴──────────────[39m[90m┴──────────────[39m[90m┴──────────────────[39m[90m┴───────────────────┘[39m
[90mFound 122 clones.[39m
[3m[90mDetection time:[39m[23m: 7.056s
Classification: analyzer-complete
```
