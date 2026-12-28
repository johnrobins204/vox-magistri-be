# Deterministic Codebase Audit Report
- **Generated:** 2026-12-28 01:16:53 UTC
- **Root:** vox-magistri-be
- **Owned files:** 633
- **Scope contract:** docs/audit/audit-scope.json

Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.

## Scope inventory & largest files

| Extension | Files | Lines |
| :--- | ---: | ---: |
| `.css` | 34 | 5,410 |
| `.py` | 417 | 70,138 |
| `.ts` | 79 | 13,103 |
| `.tsx` | 103 | 15,415 |
| **Total** | **633** | **104,066** |

### Top 15 largest owned files

| Lines | File |
| ---: | :--- |
| 1,470 | `tests/architecture/test_patterns.py` |
| 1,259 | `frontend/src/styles/modules/Compendium.module.css` |
| 1,085 | `app/services/inference_service.py` |
| 965 | `frontend/src/types.ts` |
| 920 | `tests/inference/test_prompt_canonical_package.py` |
| 886 | `tests/architecture/test_domain_boundaries.py` |
| 823 | `tests/api/test_ws_session.py` |
| 820 | `frontend/src/shared/lib/api.ts` |
| 788 | `tests/inference/test_inference_streaming.py` |
| 763 | `tests/api/test_turn_api.py` |
| 760 | `frontend/src/features/compendium-browser/navigatorModel.test.ts` |
| 746 | `tests/tools/test_tool_calling.py` |
| 742 | `tests/repos/test_store_migration.py` |
| 735 | `tests/repos/test_repo_helpers.py` |
| 692 | `frontend/src/shared/lib/api.test.ts` |

## Ruff structural diagnostics (app)

```text
app/intelligence/client/ollama.py:50:9: PLR0913 Too many arguments in function definition (7 > 5)
app/intelligence/client/ollama.py:209:15: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/client/options.py:45:64: PLR2004 Magic value used in comparison, consider replacing `-2` with a constant variable
app/intelligence/voice_config.py:42:9: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/voice_config.py:111:5: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/voices.py:53:9: PLR0913 Too many arguments in function definition (6 > 5)
app/reference/catalogs.py:395:9: C901 `_read_page_locked` is too complex (13 > 10)
app/reference/catalogs.py:395:9: PLR0915 Too many statements (54 > 50)
scripts/backlog.py:265:5: C901 `main` is too complex (11 > 10)
scripts/detect_replay.py:66:5: C901 `_scan` is too complex (11 > 10)
scripts/ingestion/open5e.py:61:5: C901 `_load_sources` is too complex (11 > 10)
scripts/ingestion/open5e.py:389:5: C901 `_reconcile_dataset` is too complex (11 > 10)
Found 12 errors.
Classification: analyzer-complete
```

## Radon cyclomatic complexity (app)

```text
/home/johnro/vox-magistri-be/app/api/v1/turn.py
    F 231:0 turn_workflow - C (12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py
    F 226:0 _dispatch_reply_event - C (11)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py
    F 47:0 _reject_non_json - C (12)
/home/johnro/vox-magistri-be/app/intelligence/client/ollama.py
    M 209:4 OllamaClient._stream_chat - C (11)
/home/johnro/vox-magistri-be/app/intelligence/client/options.py
    M 34:4 ModelOptions.__post_init__ - C (15)
/home/johnro/vox-magistri-be/app/intelligence/client/payloads.py
    F 105:0 extract_embedding - C (12)
/home/johnro/vox-magistri-be/app/intelligence/embeddings.py
    F 4:0 cosine_similarity - C (11)
/home/johnro/vox-magistri-be/app/intelligence/monster_blocks.py
    F 39:0 _header_lines - C (11)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py
    F 225:0 build_encounter_section - C (17)
    F 180:0 build_character_section - C (15)
    F 99:0 _eligible_canon_narrative_row - C (13)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat_recap.py
    F 29:0 select_recap_turns - C (17)
    F 60:0 pack_recap_turns - C (11)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat_world.py
    F 57:0 select_world_entities - C (11)
/home/johnro/vox-magistri-be/app/intelligence/prompts/workflow.py
    F 26:0 build_opening_narration_prompt - C (18)
/home/johnro/vox-magistri-be/app/intelligence/streaming.py
    F 20:0 _decode_payload - C (12)
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py
    F 46:0 run - C (17)
    F 199:0 _lookup - C (12)
    F 284:0 _preflight_combat - C (11)
/home/johnro/vox-magistri-be/app/intelligence/tools/encounter.py
    F 184:0 _catalog - C (11)
/home/johnro/vox-magistri-be/app/intelligence/tools/monster.py
    F 38:0 run - C (11)
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py
    F 323:0 run - D (22)
    F 225:0 _embed_question - C (13)
/home/johnro/vox-magistri-be/app/intelligence/voice_config.py
    M 42:4 VoiceService.compose - C (11)
/home/johnro/vox-magistri-be/app/intelligence/voices.py
    M 53:4 VoiceService.get - C (13)
/home/johnro/vox-magistri-be/app/intelligence/world_mentions.py
    F 230:0 _tally_runs - C (15)
    F 140:0 _runs - C (11)
    F 261:0 _filter_and_build_candidates - C (11)
/home/johnro/vox-magistri-be/app/models/character/character.py
    M 166:4 Character.from_portable_document - C (12)
/home/johnro/vox-magistri-be/app/models/encounter.py
    C 45:0 EncounterState - C (15)
    M 57:4 EncounterState._validate_participants - C (14)
/home/johnro/vox-magistri-be/app/reference/catalogs.py
    M 395:4 CatalogRuntime._read_page_locked - C (14)
/home/johnro/vox-magistri-be/app/reference/classes.py
    C 34:0 ClassCatalogEntry - C (12)
    M 58:4 ClassCatalogEntry._check_mandatory_facts - C (11)
/home/johnro/vox-magistri-be/app/reference/creature_lookup.py
    F 24:0 find_creature - C (14)
/home/johnro/vox-magistri-be/app/repos/db.py
    M 179:4 SqliteDatabase._migrate - C (11)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py
    F 286:0 validate_audit_target - C (11)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_effects.py
    F 130:0 validate_pending_damage - C (11)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py
    M 114:4 ActionEconomyExecutor.execute - C (12)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py
    F 81:0 resolve_check - C (13)
    F 121:0 resolve_save - C (12)
    F 158:0 resolve_spell - C (12)
    F 203:0 resolve_resource - C (12)
    F 283:0 _dispatch_step_with_request - C (12)
/home/johnro/vox-magistri-be/app/services/encounter_transitions.py
    F 93:0 remove_participant - C (18)
    F 149:0 apply_combat_outcome - C (13)
    F 44:0 advance_turn - C (12)
/home/johnro/vox-magistri-be/app/services/inference_service.py
    M 879:4 OllamaInferenceService.resolve_profile - C (15)
    M 946:4 OllamaInferenceService.embed - C (11)
/home/johnro/vox-magistri-be/app/services/narration_service.py
    F 175:0 _load_latest_committed_turn - C (17)
/home/johnro/vox-magistri-be/app/services/tool_sdk_adapters.py
    M 60:4 _InferenceAdapter.embed - C (13)
/home/johnro/vox-magistri-be/app/services/tool_service.py
    M 170:4 ToolService.invoke - C (17)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_display.py
    F 52:0 build_commit_payload - C (15)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_projection.py
    F 49:0 committed_display_result - C (15)
    F 102:0 replay_committed_result - C (12)
/home/johnro/vox-magistri-be/scripts/audit_test_evidence.py
    F 199:0 main - C (14)
/home/johnro/vox-magistri-be/scripts/backlog.py
    F 265:0 main - C (11)
/home/johnro/vox-magistri-be/scripts/build_creature_narratives.py
    F 171:0 _render - C (16)
/home/johnro/vox-magistri-be/scripts/detect_replay.py
    F 66:0 _scan - C (20)
/home/johnro/vox-magistri-be/scripts/ingestion/creatures.py
    F 123:0 _transform - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/open5e.py
    F 61:0 _load_sources - C (19)
    F 389:0 _reconcile_dataset - C (17)
    F 255:0 _build_stage - C (15)
/home/johnro/vox-magistri-be/scripts/ingestion/rules_conditions.py
    F 22:0 _transform - C (11)

64 blocks (classes, functions, methods) analyzed.
Average complexity: C (13.390625)
Classification: analyzer-complete
```

## Radon maintainability index (app)

```text
/home/johnro/vox-magistri-be/app/reference/catalogs.py - B (12.66)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py - B (14.19)
/home/johnro/vox-magistri-be/app/repos/turn_commit_helpers.py - B (16.70)
/home/johnro/vox-magistri-be/app/services/inference_service.py - B (12.92)
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py - B (11.95)
/home/johnro/vox-magistri-be/scripts/ingestion/open5e.py - C (7.53)
Classification: analyzer-complete
```

## Vulture dead code (app)

```text

Classification: analyzer-complete
```

## Python architecture boundaries (app)

```text
Checked 172 app modules: 0 circular dependencies, 0 layer boundary violations.
Classification: analyzer-complete
```

## Ruff test hygiene

```text
tests/inference/test_ollama_client_hardening.py:39:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_hardening.py:54:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_hardening.py:56:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_hardening.py:188:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_hardening.py:190:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_hardening.py:192:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_hardening.py:194:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_client_options.py:52:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_settings_options.py:29:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/inference/test_ollama_settings_options.py:85:24: PT011 `pytest.raises(ValueError)` is too broad, set the `match` parameter or use a more specific exception
tests/test_patterns.py:81:5: PT018 Assertion should be broken down into multiple parts
tests/test_patterns.py:89:5: PT018 Assertion should be broken down into multiple parts
tests/test_patterns.py:90:5: PT018 Assertion should be broken down into multiple parts
tests/test_patterns.py:94:5: PT018 Assertion should be broken down into multiple parts
tests/test_patterns.py:239:5: PT018 Assertion should be broken down into multiple parts
tests/test_patterns.py:240:5: PT018 Assertion should be broken down into multiple parts
Found 16 errors.
No fixes available (6 hidden fixes can be enabled with the `--unsafe-fixes` option).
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
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/CharacterRosterModal.tsx:90:52 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 16 detected (max: 15).
  
    88 │                   <div hidden={selected !== undefined}>
    89 │                     <ul className="roster-list">
  > 90 │                       {characters?.map((candidate) => (
       │                                                    ^^^
    91 │                         <li
    92 │                           key={candidate.id}
  
  i Please refactor this function to reduce its complexity score from 16 to the max allowed complexity 15.
  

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
  

/home/johnro/vox-magistri-be/frontend/src/features/character-builder/wizard/catalogAdapters.ts:20:34 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    18 │   )
    19 │ 
  > 20 │   return entries.flatMap((entry) => {
       │                                  ^^^
    21 │     const consequences: string[] = []
    22 │     if (entry.hit_dice) {
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/ReferenceBrowser.tsx:9:4 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 19 detected (max: 15).
  
     7 │   catalog,
     8 │   onClose,
   > 9 │ }) => {
       │    ^^^
    10 │   const { query, loading, error, entries, setQuery, reload } =
    11 │     useReferenceBrowser(catalog);
  
  i Please refactor this function to reduce its complexity score from 19 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/Compendium.tsx:25:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    23 │ }
    24 │ 
  > 25 │ export function Compendium({
       │                 ^^^^^^^^^^
    26 │   initialDomain = "species",
    27 │   onClose,
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/Compendium.tsx:76:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: domain
  
    74 │   const classes = styles as unknown as CompendiumModuleClasses;
    75 │ 
  > 76 │   useEffect(() => {
       │   ^^^^^^^^^
    77 │     setSelectedKey(null);
    78 │     setSelectedVariantId(null);
  
  i This dependency can be removed from the list.
  
    80 │     setSourceFilter("all");
    81 │     setPane("list");
  > 82 │   }, [domain]);
       │       ^^^^^^
    83 │ 
    84 │   useEffect(() => {
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/components/CompendiumDetail.tsx:36:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: selectionKey, domain
  
    34 │   const narrativeCreatureId = variants[0]?.id ?? entry?.id ?? "";
    35 │ 
  > 36 │   useEffect(() => {
       │   ^^^^^^^^^
    37 │     setDetailTab("canon");
    38 │   }, [selectionKey, domain]);
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    36 │   useEffect(() => {
    37 │     setDetailTab("canon");
  > 38 │   }, [selectionKey, domain]);
       │       ^^^^^^^^^^^^
    39 │ 
    40 │   const isCreature = domain === "creatures" && entry !== null;
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    36 │   useEffect(() => {
    37 │     setDetailTab("canon");
  > 38 │   }, [selectionKey, domain]);
       │                     ^^^^^^
    39 │ 
    40 │   const isCreature = domain === "creatures" && entry !== null;
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/components/CompendiumNavigator.tsx:63:34 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 19 detected (max: 15).
  
    61 │     return (
    62 │       <ul id={listId} className={classes.compendiumEntryList}>
  > 63 │         {group.items.map((entry) => {
       │                                  ^^^
    64 │           const summary = summarizeEntry(domain, entry, all);
    65 │           const sourceTag = domain === "creatures" ? shortSourceTag(entry) : null;
  
  i Please refactor this function to reduce its complexity score from 19 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/Compendium.test.tsx:414:89 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 16 detected (max: 15).
  
    413 │ describe("NAV-DOM-01 domain and request behavior", () => {
  > 414 │   it("keeps all six semantic presenters behind the existing domain navigator", async () => {
        │                                                                                         ^^^
    415 │     api.getRules.mockResolvedValue([rule]);
    416 │     api.getCreatures.mockResolvedValue([creature]);
  
  i Please refactor this function to reduce its complexity score from 16 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/components/CreatureNarrativePane.tsx:84:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 23 detected (max: 15).
  
    82 │ }
    83 │ 
  > 84 │ export function CreatureNarrativePane({
       │                 ^^^^^^^^^^^^^^^^^^^^^
    85 │   creatureId,
    86 │   classes,
  
  i Please refactor this function to reduce its complexity score from 23 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/components/CreatureNarrativePane.tsx:107:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: reload
  
    105 │   }, []);
    106 │ 
  > 107 │   useEffect(() => {
        │   ^^^^^^^^^
    108 │     let current = true;
    109 │     setLoad({ creatureId, status: "loading", data: null, error: "" });
  
  i This dependency can be removed from the list.
  
    132 │       current = false;
    133 │     };
  > 134 │   }, [creatureId, reload]);
        │                   ^^^^^^
    135 │ 
    136 │   if (load.status === "loading" || load.creatureId !== creatureId) {
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/components/SpellDetail.tsx:10:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
     8 │ }
     9 │ 
  > 10 │ export function SpellDetail({ entry, classes = {} }: SpellDetailProps) {
       │                 ^^^^^^^^^^^
    11 │   const range =
    12 │     entry.range_text?.trim() ||
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/components/CreatureDetail.tsx:262:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 24 detected (max: 15).
  
    260 │ }
    261 │ 
  > 262 │ export function CreatureDetail({
        │                 ^^^^^^^^^^^^^^
    263 │   entry,
    264 │   classes = {},
  
  i Please refactor this function to reduce its complexity score from 24 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/Composer.tsx:9:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 34 detected (max: 15).
  
     7 │ export type { ComposerProps } from "./types";
     8 │ 
   > 9 │ export function Composer({
       │                 ^^^^^^^^
    10 │   mode,
    11 │   draft,
  
  i Please refactor this function to reduce its complexity score from 34 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/navigatorModel.ts:141:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    139 │ }
    140 │ 
  > 141 │ function logicalItems(
        │          ^^^^^^^^^^^^
    142 │   domain: CompendiumDomain,
    143 │   visible: CompendiumEntry[],
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/compendium-browser/navigatorModel.ts:252:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 21 detected (max: 15).
  
    250 │ }
    251 │ 
  > 252 │ function classGroups(
        │          ^^^^^^^^^^^
    253 │   visible: NavigatorItem[],
    254 │   all: ClassCatalogEntry[],
  
  i Please refactor this function to reduce its complexity score from 21 to the max allowed complexity 15.
  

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
  

/home/johnro/vox-magistri-be/frontend/src/features/session/components/PlanStepFields.tsx:7:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    5 │ import { ABILITIES, STEP_KINDS } from "../sessionLogic";
    6 │ 
  > 7 │ export function PlanStepFields({
      │                 ^^^^^^^^^^^^^^
    8 │   step,
    9 │   index,
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/components/NarrativeBubble.tsx:19:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 21 detected (max: 15).
  
    17 │ };
    18 │ 
  > 19 │ export function NarrativeBubble({
       │                 ^^^^^^^^^^^^^^^
    20 │   message,
    21 │   entities,
  
  i Please refactor this function to reduce its complexity score from 21 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useComposer.ts:80:69 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    78 │   };
    79 │ 
  > 80 │   const handleKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
       │                                                                     ^^^
    81 │     if (mode !== "chat" || !open) return;
    82 │     if (event.key === "ArrowDown") {
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useNarrativeLog.ts:54:47 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 16 detected (max: 15).
  
    52 │   const replies = useMemo(() => replyIndex(messages), [messages]);
    53 │ 
  > 54 │   const { visible, hiddenCount } = useMemo(() => {
       │                                               ^^^
    55 │     if (activeView === "admin" || expanded || messages.length === 0) {
    56 │       return { visible: messages, hiddenCount: 0 };
  
  i Please refactor this function to reduce its complexity score from 16 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useSessionSocket.ts:247:35 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    245 │     };
    246 │ 
  > 247 │     socket.onmessage = (rawEvent) => {
        │                                   ^^^
    248 │       if (disposed) return;
    249 │ 
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useSessionSync.ts:167:28 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    165 │   useEffect(() => {
    166 │     let mounted = true;
  > 167 │     const start = async () => {
        │                            ^^^
    168 │       try {
    169 │         const intel = await getIntelStatus();
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/turns/turnsLogic.ts:250:26 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: setTurnPlan
  
    248 │   );
    249 │ 
  > 250 │   const changeTurnPlan = useCallback(
        │                          ^^^^^^^^^^^
    251 │     (next: TurnDraftPlan) => {
    252 │       sync.clientPlanEditedRef.current = true;
  
  i This dependency can be removed from the list.
  
    255 │       scheduleActiveDraftSave();
    256 │     },
  > 257 │     [scheduleActiveDraftSave, setTurnPlan, sync],
        │                               ^^^^^^^^^^^
    258 │   );
    259 │ 
  

/home/johnro/vox-magistri-be/frontend/src/shared/lib/manualWorldPin.ts:45:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    43 │ }
    44 │ 
  > 45 │ function boundedNotes(narration: string, selection: string): string {
       │          ^^^^^^^^^^^^
    46 │   const ranges = sentenceRanges(narration)
    47 │   const selectionIndex = narration.indexOf(selection)
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

Checked 182 files in 39ms. No fixes applied.
Found 30 warnings.
Classification: analyzer-complete
```

## Dependency-cruiser frontend graph

```text

✔ no dependency violations found (203 modules, 666 dependencies cruised)
Classification: analyzer-complete
```

## Wallace stylesheet metrics

```text
CSS ANALYZER COVERAGE
Expected files: 34
Analyzed files: 34
Failed files: 0
Coverage: 100.0%

AGGREGATE CSS METRICS
rules: 634
selectors: 726
declarations: 2872
important: 5
id_selectors: 0
empty_rules: 0
media_queries: 20
bytes: 133274
Classification: analyzer-complete
```

## Stylelint stylesheet diagnostics

```text

src/styles/modules/Compendium.module.css
   129:3  ✖  Expected selector ".compendiumSearch" to come before selector ".compendiumSearch:focus-visible"                                                no-descending-specificity
   184:3  ✖  Expected selector ".compendiumGroupToggle" to come before selector ".compendiumGroupToggle:focus-visible"                                      no-descending-specificity
   228:3  ✖  Expected selector ".compendiumEntry" to come before selector ".compendiumEntry:focus-visible"                                                  no-descending-specificity
   325:3  ✖  Expected ".compendiumDetail fieldset[aria-label="Edition"] label:hover" to have a specificity no more than "0,3,0"                             selector-max-specificity
   337:3  ✖  Expected ".compendiumDetail     fieldset[aria-label="Edition"]     label:has(input:checked)" to have a specificity no more than "0,3,0"        selector-max-specificity
   347:3  ✖  Expected ".compendiumDetail     fieldset[aria-label="Edition"]     label:has(input:focus-visible)" to have a specificity no more than "0,3,0"  selector-max-specificity
   356:3  ✖  Expected ".compendiumDetail     fieldset[aria-label="Edition"]     input:focus-visible" to have a specificity no more than "0,3,0"             selector-max-specificity
   389:3  ✖  Expected ".compendiumDetail article.entryCard[data-edition="5.5e"]" to have a specificity no more than "0,3,0"                                 selector-max-specificity
   393:3  ✖  Expected ".compendiumDetail article.entryCard[data-edition="5e"]" to have a specificity no more than "0,3,0"                                   selector-max-specificity
   425:3  ✖  Expected selector ".entryCardTitle" to come before selector ".entryCardTitle:focus-visible"                                                    no-descending-specificity
   802:3  ✖  Expected selector ".narrativePrompt" to come before selector ".narrativePrompt:focus-visible"                                                  no-descending-specificity
   944:3  ✖  Expected selector ".entryCardProse td" to come before selector ".entryCardProse tr:last-child td"                                              no-descending-specificity
  1055:3  ✖  Expected selector ".traitDetail" to come before selector ".traitItem > .traitDetail"                                                           no-descending-specificity
  1137:3  ✖  Expected selector ".compendiumDetailBack" to come before selector ".compendiumDetailBack:focus-visible"                                        no-descending-specificity

✖ 14 problems (14 errors, 0 warnings)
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
 - [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [246:2 - 256:5] (10 lines, 123 tokens)
   [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [185:2 - 196:7]

Clone found (python):
 - [1m[32mtests/repos/test_store_migration.py[39m[22m [212:2 - 223:13] (11 lines, 95 tokens)
   [1m[32mtests/repos/test_store_migration.py[39m[22m [186:5 - 197:12]

Clone found (python):
 - [1m[32mtests/repos/test_repo_helpers.py[39m[22m [686:2 - 702:5] (16 lines, 119 tokens)
   [1m[32mtests/repos/test_repo_helpers.py[39m[22m [664:2 - 680:9]

Clone found (python):
 - [1m[32mtests/reference/test_rules_hybrid_search.py[39m[22m [104:9 - 118:7] (14 lines, 126 tokens)
   [1m[32mtests/reference/test_rules_hybrid_search.py[39m[22m [64:9 - 78:9]

Clone found (python):
 - [1m[32mtests/reference/test_reference_species_loader.py[39m[22m [126:12 - 138:64] (12 lines, 113 tokens)
   [1m[32mtests/reference/test_reference_species_loader.py[39m[22m [113:4 - 125:60]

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
 - [1m[32mtests/inference/test_inference_streaming.py[39m[22m [63:5 - 82:4] (19 lines, 134 tokens)
   [1m[32mtests/inference/test_llm_profiles.py[39m[22m [25:4 - 46:8]

Clone found (python):
 - [1m[32mtests/inference/test_inference_reply.py[39m[22m [200:25 - 212:51] (12 lines, 128 tokens)
   [1m[32mtests/inference/test_inference_reply.py[39m[22m [83:7 - 95:35]

Clone found (python):
 - [1m[32mtests/character/test_character_dice_dispatch.py[39m[22m [41:7 - 53:4] (12 lines, 110 tokens)
   [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [542:2 - 553:11]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_validation.py[39m[22m [51:47 - 61:10] (10 lines, 80 tokens)
   [1m[32mtests/campaign/test_campaign_validation.py[39m[22m [41:44 - 50:2]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [98:56 - 108:17] (10 lines, 98 tokens)
   [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [19:63 - 31:12]

Clone found (python):
 - [1m[32mtests/architecture/test_ws_generation_fence.py[39m[22m [89:14 - 101:20] (12 lines, 114 tokens)
   [1m[32mtests/architecture/test_ws_generation_fence.py[39m[22m [62:14 - 74:13]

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
 - [1m[32mtests/api/test_creature_narrative_api.py[39m[22m [121:6 - 136:8] (15 lines, 113 tokens)
   [1m[32mtests/ingestion/test_creature_narratives.py[39m[22m [97:2 - 112:11]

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
 - [1m[32mtests/test_patterns.py[39m[22m [10:2 - 32:6] (22 lines, 219 tokens)
   [1m[32mtests/architecture/test_compendium_navigator_governance.py[39m[22m [11:2 - 33:8]

Clone found (python):
 - [1m[32mtests/test_patterns.py[39m[22m [205:2 - 219:4] (14 lines, 143 tokens)
   [1m[32mtests/test_patterns.py[39m[22m [56:14 - 70:20]

Clone found (python):
 - [1m[32mtests/test_patterns.py[39m[22m [319:2 - 330:2] (11 lines, 88 tokens)
   [1m[32mtests/test_patterns.py[39m[22m [178:7 - 189:2]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [66:3 - 83:2] (17 lines, 157 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [32:2 - 49:2]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [49:42 - 60:8] (11 lines, 104 tokens)
   [1m[32mscripts/ingestion/sections.py[39m[22m [31:52 - 48:4]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [32:7 - 49:2] (17 lines, 158 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [32:16 - 49:2]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [25:1 - 38:7] (13 lines, 143 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [35:1 - 48:3]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [150:2 - 167:2] (17 lines, 171 tokens)
   [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [44:2 - 49:2]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [19:2 - 36:14] (17 lines, 172 tokens)
   [1m[32mscripts/ingestion/feats.py[39m[22m [21:2 - 48:3]

Clone found (python):
 - [1m[32mscripts/ingestion/armor.py[39m[22m [28:26 - 45:2] (17 lines, 158 tokens)
   [1m[32mscripts/ingestion/weapons.py[39m[22m [32:16 - 49:2]

Clone found (css):
 - [1m[32mfrontend/src/styles/components/NarrativeLogComposer.css[39m[22m [19:2 - 31:2] (12 lines, 115 tokens)
   [1m[32mfrontend/src/styles/components/NarrativeLogCorrections.css[39m[22m [72:2 - 84:2]

Clone found (javascript):
 - [1m[32mfrontend/src/shared/ui/EntityCard.test.tsx[39m[22m [76:7 - 99:5] (23 lines, 209 tokens)
   [1m[32mfrontend/src/shared/ui/EntityCard.test.tsx[39m[22m [62:2 - 94:7]

Clone found (typescript):
 - [1m[32mfrontend/src/shared/lib/api.test.ts[39m[22m [191:2 - 201:7] (10 lines, 90 tokens)
   [1m[32mfrontend/src/shared/lib/api.test.ts[39m[22m [79:2 - 89:8]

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
 - [1m[32mfrontend/src/features/compendium-browser/components/SpellDetail.tsx[39m[22m [46:12 - 56:6] (10 lines, 98 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/WeaponDetail.tsx[39m[22m [79:13 - 89:11]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/ReferenceEntryCard.core.test.tsx[39m[22m [6:2 - 21:35] (15 lines, 95 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/ReferenceEntryCard.extended.test.tsx[39m[22m [6:2 - 21:31]

Clone found (javascript):
 - [1m[32mfrontend/src/features/compendium-browser/components/MagicItemDetail.tsx[39m[22m [24:10 - 41:2] (17 lines, 182 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/SpellDetail.tsx[39m[22m [44:10 - 61:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/MagicItemDetail.tsx[39m[22m [26:17 - 45:2] (19 lines, 183 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/WeaponDetail.tsx[39m[22m [79:13 - 66:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/MagicItemDetail.tsx[39m[22m [36:7 - 47:2] (11 lines, 94 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/SectionDetail.tsx[39m[22m [28:7 - 39:2]

Clone found (javascript):
 - [1m[32mfrontend/src/features/compendium-browser/components/FeatDetail.tsx[39m[22m [27:10 - 50:8] (23 lines, 259 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/SpellDetail.tsx[39m[22m [44:10 - 70:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/FeatDetail.tsx[39m[22m [27:2 - 37:12] (10 lines, 104 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/WeaponDetail.tsx[39m[22m [80:7 - 53:6]

Clone found (javascript):
 - [1m[32mfrontend/src/features/compendium-browser/components/ClassDetail.tsx[39m[22m [88:2 - 115:8] (27 lines, 227 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/SpeciesDetail.tsx[39m[22m [32:2 - 60:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/ClassDetail.tsx[39m[22m [84:2 - 98:12] (14 lines, 111 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/SpeciesDetail.tsx[39m[22m [28:2 - 42:14]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/ClassDetail.tsx[39m[22m [98:12 - 109:20] (11 lines, 106 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/SpeciesDetail.tsx[39m[22m [42:14 - 53:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/components/BackgroundDetail.tsx[39m[22m [89:2 - 103:7] (14 lines, 102 tokens)
   [1m[32mfrontend/src/features/compendium-browser/components/ClassDetail.tsx[39m[22m [80:5 - 94:6]

Clone found (typescript):
 - [1m[32mfrontend/src/features/compendium-browser/navigatorModel.test.ts[39m[22m [706:17 - 727:2] (21 lines, 147 tokens)
   [1m[32mfrontend/src/features/compendium-browser/navigatorModel.test.ts[39m[22m [229:8 - 250:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/Compendium.test.tsx[39m[22m [528:2 - 542:7] (14 lines, 96 tokens)
   [1m[32mfrontend/src/features/compendium-browser/Compendium.test.tsx[39m[22m [156:2 - 170:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/compendium-browser/Compendium.armor-conditions-feats.test.tsx[39m[22m [10:9 - 27:6] (17 lines, 108 tokens)
   [1m[32mfrontend/src/features/compendium-browser/Compendium.magicitems-sections-spells.test.tsx[39m[22m [10:10 - 27:10]

Clone found (tsx):
 - [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [98:13 - 111:2] (13 lines, 94 tokens)
   [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [47:15 - 60:10]

Clone found (tsx):
 - [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [130:8 - 149:6] (19 lines, 114 tokens)
   [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [60:10 - 79:6]

Clone found (typescript):
 - [1m[32mfrontend/src/features/character-builder/wizard/catalogAdapters.test.ts[39m[22m [100:2 - 155:7] (55 lines, 382 tokens)
   [1m[32mfrontend/src/shared/lib/api.test.ts[39m[22m [516:2 - 571:3]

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
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [186:18 - 201:86] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 22:79]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [440:2 - 450:7] (10 lines, 91 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [378:5 - 389:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.coverage.test.tsx[39m[22m [240:37 - 255:55] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 22:79]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [17:20 - 30:2] (13 lines, 105 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [19:5 - 33:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [39:19 - 56:12] (17 lines, 111 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [45:5 - 62:13]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [55:21 - 68:2] (13 lines, 118 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [63:5 - 77:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [77:19 - 90:2] (13 lines, 118 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [89:5 - 103:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [170:19 - 183:3] (13 lines, 106 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [14:30 - 20:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [315:10 - 330:71] (15 lines, 188 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [249:9 - 265:71]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [46:19 - 59:2] (13 lines, 114 tokens)
   [1m[32mfrontend/src/shared/shell/AboutModal.test.tsx[39m[22m [18:13 - 31:3]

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
 - [1m[32mapp/services/turn/turn_draft_service.py[39m[22m [327:23 - 340:4] (13 lines, 79 tokens)
   [1m[32mapp/services/turn/turn_draft_service.py[39m[22m [304:24 - 316:5]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_resolutions.py[39m[22m [121:13 - 132:18] (11 lines, 174 tokens)
   [1m[32mapp/services/action_economy/action_economy_resolutions.py[39m[22m [81:14 - 92:19]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [114:8 - 125:16] (11 lines, 105 tokens)
   [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [222:8 - 233:2]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [428:5 - 439:77] (11 lines, 135 tokens)
   [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [118:2 - 129:79]

Clone found (python):
 - [1m[32mapp/services/game_mutation_service.py[39m[22m [293:9 - 303:11] (10 lines, 103 tokens)
   [1m[32mapp/services/game_mutation_service.py[39m[22m [261:9 - 271:8]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [86:9 - 96:7] (10 lines, 97 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [102:7 - 112:12]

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
 - [1m[32mapp/reference/conditions.py[39m[22m [11:10 - 21:2] (10 lines, 90 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 23:64]

Clone found (python):
 - [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9] (10 lines, 85 tokens)
   [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12]

Clone found (python):
 - [1m[32mapp/intelligence/workflows/rules.py[39m[22m [37:27 - 49:28] (12 lines, 87 tokens)
   [1m[32mapp/intelligence/workflows/rules.py[39m[22m [21:25 - 33:26]

Clone found (python):
 - [1m[32mapp/intelligence/encounter_schema.py[39m[22m [53:5 - 64:4] (11 lines, 127 tokens)
   [1m[32mapp/intelligence/intent_models.py[39m[22m [8:5 - 19:5]

Clone found (python):
 - [1m[32mapp/intelligence/encounter_mapper.py[39m[22m [7:1 - 31:4] (24 lines, 99 tokens)
   [1m[32mapp/intelligence/tools/encounter.py[39m[22m [42:1 - 64:17]

Clone found (python):
 - [1m[32mapp/api/v1/campaign.py[39m[22m [46:5 - 57:7] (11 lines, 96 tokens)
   [1m[32mapp/api/v1/turn.py[39m[22m [165:5 - 175:10]

[90m┌────────────[39m[90m┬────────────────[39m[90m┬─────────────[39m[90m┬──────────────[39m[90m┬──────────────[39m[90m┬──────────────────[39m[90m┬───────────────────┐[39m
[90m│[39m[31m Format     [39m[90m│[39m[31m Files analyzed [39m[90m│[39m[31m Total lines [39m[90m│[39m[31m Total tokens [39m[90m│[39m[31m Clones found [39m[90m│[39m[31m Duplicated lines [39m[90m│[39m[31m Duplicated tokens [39m[90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m python     [90m│[39m 407            [90m│[39m 67137       [90m│[39m 593980       [90m│[39m 52           [90m│[39m 653 (0.97%)      [90m│[39m 5805 (0.98%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m css        [90m│[39m 33             [90m│[39m 4118        [90m│[39m 25144        [90m│[39m 1            [90m│[39m 12 (0.29%)       [90m│[39m 115 (0.46%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m typescript [90m│[39m 75             [90m│[39m 13008       [90m│[39m 119759       [90m│[39m 5            [90m│[39m 116 (0.89%)      [90m│[39m 952 (0.79%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m javascript [90m│[39m 98             [90m│[39m 6860        [90m│[39m 69540        [90m│[39m 6            [90m│[39m 290 (4.23%)      [90m│[39m 3114 (4.48%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m tsx        [90m│[39m 102            [90m│[39m 15312       [90m│[39m 149782       [90m│[39m 34           [90m│[39m 516 (3.37%)      [90m│[39m 4105 (2.74%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m [1mTotal:[22m     [90m│[39m 715            [90m│[39m 106435      [90m│[39m 958205       [90m│[39m 98           [90m│[39m 1587 (1.49%)     [90m│[39m 14091 (1.47%)     [90m│[39m
[90m└────────────[39m[90m┴────────────────[39m[90m┴─────────────[39m[90m┴──────────────[39m[90m┴──────────────[39m[90m┴──────────────────[39m[90m┴───────────────────┘[39m
[90mFound 98 clones.[39m
[3m[90mDetection time:[39m[23m: 7.258s
Classification: analyzer-complete
```
