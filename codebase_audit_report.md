# Deterministic Codebase Audit Report
- **Generated:** 2026-12-16 22:13:20 UTC
- **Root:** vox-magistri-be
- **Owned files:** 559
- **Scope contract:** docs/audit/audit-scope.json

Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.

## Scope inventory & largest files

| Extension | Files | Lines |
| :--- | ---: | ---: |
| `.css` | 33 | 4,151 |
| `.py` | 378 | 66,974 |
| `.ts` | 73 | 10,247 |
| `.tsx` | 75 | 10,892 |
| **Total** | **559** | **92,264** |

### Top 15 largest owned files

| Lines | File |
| ---: | :--- |
| 1,463 | `tests/architecture/test_patterns.py` |
| 1,155 | `app/services/inference_service.py` |
| 924 | `tests/inference/test_prompt_canonical_package.py` |
| 886 | `tests/architecture/test_req0079_domain_boundaries.py` |
| 847 | `tests/api/test_ws_session.py` |
| 759 | `tests/tools/test_tool_calling.py` |
| 756 | `tests/repos/test_store_migration.py` |
| 747 | `tests/api/test_turn_api.py` |
| 740 | `app/repos/turns.py` |
| 735 | `tests/repos/test_repo_helpers.py` |
| 735 | `frontend/src/types.ts` |
| 730 | `tests/tools/test_slash_dispatch.py` |
| 690 | `tests/inference/test_inference_streaming.py` |
| 677 | `frontend/src/shared/lib/api.ts` |
| 583 | `tests/action_economy/test_action_economy_package.py` |

## Ruff structural diagnostics (app)

```text
app/api/v1/campaign.py:53:36: PLR2004 Magic value used in comparison, consider replacing `8000` with a constant variable
app/api/v1/turn.py:96:11: C901 `_open_session_locked` is too complex (13 > 10)
app/api/v1/turn.py:96:11: PLR0912 Too many branches (14 > 12)
app/api/v1/ws.py:75:11: PLR0911 Too many return statements (7 > 6)
app/api/v1/ws.py:171:11: C901 `_await_reply` is too complex (25 > 10)
app/api/v1/ws.py:171:11: PLR0912 Too many branches (22 > 12)
app/api/v1/ws.py:171:11: PLR0915 Too many statements (64 > 50)
app/api/v1/ws.py:296:11: C901 `ws_session` is too complex (20 > 10)
app/api/v1/ws.py:296:11: PLR0912 Too many branches (22 > 12)
app/api/v1/ws.py:296:11: PLR0915 Too many statements (56 > 50)
app/intelligence/adjudication.py:68:5: C901 `assemble_adjudication_state` is too complex (13 > 10)
app/intelligence/adjudication.py:68:5: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/adjudication.py:68:5: PLR0912 Too many branches (15 > 12)
app/intelligence/adjudication.py:118:29: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/client.py:206:44: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
app/intelligence/encounter_mapper.py:70:26: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/monster_blocks.py:33:5: C901 `render_stat_block` is too complex (13 > 10)
app/intelligence/prompts/chat.py:85:5: C901 `build_bounded_canon_narrative_context` is too complex (12 > 10)
app/intelligence/prompts/chat.py:267:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
app/intelligence/prompts/chat.py:338:5: PLR0913 Too many arguments in function definition (7 > 5)
app/intelligence/prompts/chat.py:364:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/prompts/chat.py:432:5: PLR0913 Too many arguments in function definition (15 > 5)
app/intelligence/prompts/formats.py:21:5: PLR0913 Too many arguments in function definition (6 > 5)
app/intelligence/prompts/one_shot.py:30:9: PLR0911 Too many return statements (9 > 6)
app/intelligence/prompts/workflow.py:17:91: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/tools/attack.py:61:23: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/tools/attack.py:165:23: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
app/intelligence/tools/attack.py:215:5: C901 `_preflight_combat` is too complex (13 > 10)
app/intelligence/tools/attack.py:268:15: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/tools/encounter.py:123:5: C901 `_parse_args` is too complex (19 > 10)
app/intelligence/tools/encounter.py:123:5: PLR0912 Too many branches (20 > 12)
app/intelligence/tools/encounter.py:253:26: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/tools/narrate.py:118:5: C901 `_run_last_turn` is too complex (19 > 10)
app/intelligence/tools/narrate.py:118:5: PLR0912 Too many branches (16 > 12)
app/intelligence/tools/narrate.py:118:5: PLR0915 Too many statements (74 > 50)
app/intelligence/tools/narrate.py:340:33: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
app/intelligence/tools/rules.py:68:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/tools/rules.py:70:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/tools/rules.py:77:59: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
app/intelligence/tools/rules.py:84:5: C901 `select_rules` is too complex (15 > 10)
app/intelligence/tools/rules.py:84:5: PLR0912 Too many branches (14 > 12)
app/intelligence/tools/rules.py:157:28: PLR2004 Magic value used in comparison, consider replacing `0.3` with a constant variable
app/intelligence/tools/rules.py:203:5: C901 `run` is too complex (14 > 10)
app/intelligence/tools/rules.py:203:5: PLR0912 Too many branches (14 > 12)
app/intelligence/turn_plan.py:38:24: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
app/intelligence/world_mentions.py:219:5: C901 `detect_mentions` is too complex (14 > 10)
app/intelligence/world_mentions.py:219:5: PLR0912 Too many branches (13 > 12)
app/models/character/progression.py:71:21: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/models/conditions.py:16:24: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
app/models/inventory/equipment.py:52:99: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
app/repos/__init__.py:97:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/__init__.py:134:9: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/__init__.py:164:9: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/__init__.py:284:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/__init__.py:303:9: PLR0913 Too many arguments in function definition (7 > 5)
app/repos/db.py:201:31: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
app/repos/messages.py:215:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/repo_helpers.py:175:33: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:231:5: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/repo_helpers.py:272:5: PLR0913 Too many arguments in function definition (9 > 5)
app/repos/repo_helpers.py:336:5: C901 `prepare_commit_message_bundle` is too complex (18 > 10)
app/repos/repo_helpers.py:336:5: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/repo_helpers.py:336:5: PLR0912 Too many branches (19 > 12)
app/repos/repo_helpers.py:336:5: PLR0915 Too many statements (51 > 50)
app/repos/repo_helpers.py:367:70: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:381:97: PLR2004 Magic value used in comparison, consider replacing `128` with a constant variable
app/repos/repo_helpers.py:433:28: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:441:31: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:482:86: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:485:68: PLR2004 Magic value used in comparison, consider replacing `2000` with a constant variable
app/repos/sessions.py:45:79: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/repos/sessions.py:331:87: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
app/repos/turns.py:132:79: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/repos/turns.py:134:73: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/repos/turns.py:149:77: PLR2004 Magic value used in comparison, consider replacing `128` with a constant variable
app/repos/turns.py:158:5: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/turns.py:368:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/turns.py:436:9: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/turns.py:500:9: PLR0913 Too many arguments in function definition (7 > 5)
app/repos/turns.py:632:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/turns.py:689:9: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/world.py:47:9: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_effects.py:139:86: PLR2004 Magic value used in comparison, consider replacing `999` with a constant variable
app/services/action_economy/action_economy_effects.py:199:5: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_executor.py:97:9: PLR0913 Too many arguments in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:158:9: PLR0913 Too many arguments in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:264:9: PLR0913 Too many arguments in function definition (6 > 5)
app/services/action_economy/action_economy_executor.py:280:9: PLR0913 Too many arguments in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:414:5: PLR0913 Too many arguments in function definition (12 > 5)
app/services/action_economy/action_economy_resolutions.py:79:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/action_economy/action_economy_resolutions.py:89:74: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
app/services/action_economy/action_economy_resolutions.py:119:5: PLR0913 Too many arguments in function definition (6 > 5)
app/services/action_economy/action_economy_resolutions.py:129:74: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
app/services/action_economy/action_economy_resolutions.py:169:47: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
app/services/action_economy/action_economy_resolutions.py:247:5: PLR0913 Too many arguments in function definition (9 > 5)
app/services/action_economy/action_economy_service.py:73:9: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_service.py:158:9: PLR0913 Too many arguments in function definition (7 > 5)
app/services/action_economy/action_economy_service.py:213:9: PLR0913 Too many arguments in function definition (8 > 5)
app/services/action_economy/action_economy_service.py:239:9: PLR0913 Too many arguments in function definition (6 > 5)
app/services/adjudication_pipeline.py:87:5: C901 `_fallback_outcome` is too complex (11 > 10)
app/services/adjudication_pipeline.py:96:32: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/services/adjudication_pipeline.py:98:28: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/services/campaign_setup.py:10:19: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
app/services/character_mutations.py:47:26: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
app/services/character_mutations.py:65:16: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/services/character_mutations.py:89:22: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/services/encounter_transitions.py:168:41: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
app/services/game_mutation_service.py:102:9: C901 `prepare` is too complex (22 > 10)
app/services/game_mutation_service.py:102:9: PLR0912 Too many branches (24 > 12)
app/services/game_mutation_service.py:102:9: PLR0915 Too many statements (68 > 50)
app/services/game_mutation_workflow.py:50:9: C901 `execute_attack` is too complex (17 > 10)
app/services/game_mutation_workflow.py:50:9: PLR0912 Too many branches (16 > 12)
app/services/game_mutation_workflow.py:56:90: PLR2004 Magic value used in comparison, consider replacing `999` with a constant variable
app/services/game_mutation_workflow.py:58:83: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/services/game_mutation_workflow.py:60:80: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/services/game_mutation_workflow.py:109:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
app/services/game_mutation_workflow.py:114:35: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
app/services/game_mutation_workflow.py:116:35: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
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
scripts/ingestion/classes.py:141:5: C901 `build_class_catalog` is too complex (24 > 10)
scripts/ingestion/classes.py:141:5: PLR0912 Too many branches (23 > 12)
scripts/ingestion/classes.py:141:5: PLR0915 Too many statements (68 > 50)
scripts/ingestion/classes.py:242:41: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
scripts/ingestion/core.py:53:48: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
scripts/ingestion/creatures.py:96:48: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
scripts/ingestion/open5e.py:90:29: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
scripts/ingestion/rules_conditions.py:97:5: C901 `build_records` is too complex (11 > 10)
scripts/sync_open5e.py:65:32: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
scripts/sync_open5e.py:65:59: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
scripts/sync_open5e.py:70:34: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
Found 150 errors.
Classification: analyzer-complete
```

## Radon cyclomatic complexity (app)

```text
/home/johnro/vox-magistri-be/app/services/tool_service.py
    M 169:4 ToolService.invoke - C (17)
/home/johnro/vox-magistri-be/app/services/inference_service.py
    M 1027:4 OllamaInferenceService.embed - C (11)
/home/johnro/vox-magistri-be/app/services/encounter_transitions.py
    F 92:0 remove_participant - C (18)
    F 148:0 apply_combat_outcome - C (13)
    F 43:0 advance_turn - C (12)
/home/johnro/vox-magistri-be/app/services/game_mutation_service.py
    M 102:4 GameMutationService.prepare - D (30)
    C 64:0 GameMutationService - C (12)
/home/johnro/vox-magistri-be/app/services/adjudication_pipeline.py
    F 87:0 _fallback_outcome - C (18)
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py
    M 50:4 GameMutationWorkflow.execute_attack - D (30)
    C 19:0 GameMutationWorkflow - C (13)
/home/johnro/vox-magistri-be/app/reference/classes.py
    C 34:0 ClassCatalogEntry - C (11)
/home/johnro/vox-magistri-be/app/models/encounter.py
    C 45:0 EncounterState - C (15)
    M 57:4 EncounterState._validate_participants - C (14)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py
    F 336:0 prepare_commit_message_bundle - E (34)
    F 272:0 validate_audit_target - C (11)
/home/johnro/vox-magistri-be/app/repos/db.py
    M 179:4 SqliteDatabase._migrate - C (11)
/home/johnro/vox-magistri-be/app/intelligence/embeddings.py
    F 4:0 cosine_similarity - C (11)
/home/johnro/vox-magistri-be/app/intelligence/world_mentions.py
    F 219:0 detect_mentions - E (38)
    F 139:0 _runs - C (11)
/home/johnro/vox-magistri-be/app/intelligence/client.py
    M 232:4 OllamaClient.embed - C (15)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py
    F 68:0 assemble_adjudication_state - C (17)
    F 46:0 _reject_non_json - C (12)
/home/johnro/vox-magistri-be/app/intelligence/monster_blocks.py
    F 33:0 render_stat_block - D (25)
    F 135:0 find_creature - C (14)
/home/johnro/vox-magistri-be/app/intelligence/tools/encounter.py
    F 123:0 _parse_args - C (20)
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py
    F 215:0 _preflight_combat - D (21)
    F 45:0 run - C (15)
    F 179:0 _lookup - C (12)
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py
    F 84:0 select_rules - E (39)
    F 203:0 run - E (35)
/home/johnro/vox-magistri-be/app/intelligence/tools/narrate.py
    F 118:0 _run_last_turn - E (31)
    F 52:0 run - C (20)
    F 374:0 _build_adjudication_state - C (11)
/home/johnro/vox-magistri-be/app/intelligence/prompts/workflow.py
    F 22:0 build_opening_narration_prompt - C (18)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py
    F 85:0 build_bounded_canon_narrative_context - C (17)
    F 224:0 select_recap_turns - C (17)
    F 290:0 build_encounter_section - C (17)
    F 157:0 build_character_section - C (15)
    F 255:0 pack_recap_turns - C (11)
    F 383:0 select_world_entities - C (11)
/home/johnro/vox-magistri-be/app/models/character/character.py
    M 166:4 Character.from_portable_document - C (12)
/home/johnro/vox-magistri-be/app/api/v1/turn.py
    F 96:0 _open_session_locked - D (22)
    F 212:0 turn_workflow - C (12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py
    F 171:0 _await_reply - D (22)
    F 296:0 ws_session - D (22)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_display.py
    F 7:0 build_commit_payload - C (11)
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py
    M 67:4 TurnDraftService.start_turn - C (19)
    M 518:4 TurnDraftService._preview_whole_plan - C (14)
    M 349:4 TurnDraftService._record_interview - C (12)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_projection.py
    F 49:0 committed_display_result - C (15)
    F 102:0 replay_committed_result - C (12)
/home/johnro/vox-magistri-be/app/services/turn/turn_plan_guide.py
    M 40:4 TurnPlanGuide.plan - C (12)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_effects.py
    F 128:0 validate_pending_damage - C (11)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py
    F 79:0 resolve_check - C (13)
    F 119:0 resolve_save - C (12)
    F 156:0 resolve_spell - C (12)
    F 201:0 resolve_resource - C (12)
    F 247:0 dispatch_step_resolution - C (12)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py
    M 97:4 ActionEconomyExecutor.execute - C (16)
/home/johnro/vox-magistri-be/scripts/detect_replay.py
    F 66:0 _scan - C (20)
/home/johnro/vox-magistri-be/scripts/audit_test_evidence.py
    F 199:0 main - C (14)
/home/johnro/vox-magistri-be/scripts/backlog.py
    F 265:0 main - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/sections.py
    F 74:0 build_records - C (19)
/home/johnro/vox-magistri-be/scripts/ingestion/spells.py
    F 96:0 build_records - C (16)
    F 41:0 _transform - C (13)
/home/johnro/vox-magistri-be/scripts/ingestion/weapons.py
    F 62:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/magicitems.py
    F 65:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/rules_conditions.py
    F 97:0 build_records - D (23)
    F 58:0 _transform - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/backgrounds.py
    F 67:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/core.py
    F 211:0 build_records - C (16)
    F 189:0 _assign_ids - C (15)
    F 88:0 _creature_fields - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/classes.py
    F 141:0 build_class_catalog - F (42)
    F 119:0 _validate_class_document - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/creatures.py
    F 174:0 build_records - C (16)
    F 244:0 measure - C (15)
    F 126:0 _transform - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/feats.py
    F 69:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/armor.py
    F 58:0 build_records - C (16)

80 blocks (classes, functions, methods) analyzed.
Average complexity: C (16.75)
Classification: analyzer-complete
```

## Radon maintainability index (app)

```text
/home/johnro/vox-magistri-be/app/services/inference_service.py - C (6.53)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py - B (11.54)
/home/johnro/vox-magistri-be/app/repos/turns.py - B (9.77)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py - C (8.64)
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py - B (12.64)
/home/johnro/vox-magistri-be/scripts/ingestion/core.py - B (18.68)
Classification: analyzer-complete
```

## Vulture dead code (app)

```text
Classification: analyzer-complete
```

## Python architecture boundaries (app)

```text
Checked 151 app modules: 0 circular dependencies, 0 layer boundary violations.
Classification: analyzer-complete
```

## Ruff test hygiene

```text
tests/inference/test_playboard_zones.py:27:5: PT018 Assertion should be broken down into multiple parts
tests/inference/test_playboard_zones.py:40:5: PT018 Assertion should be broken down into multiple parts
tests/world/test_manual_world_pin_frontend.py:31:5: PT018 Assertion should be broken down into multiple parts
tests/world/test_manual_world_pin_frontend.py:54:5: PT018 Assertion should be broken down into multiple parts
Found 4 errors.
No fixes available (4 hidden fixes can be enabled with the `--unsafe-fixes` option).
Classification: analyzer-complete
```

## Python test protection evidence

```text
TOOL-ERROR: Python test protection evidence exited with unexpected status2.
TOOL-ERROR: Missing mutation evidence: /home/johnro/vox-magistri-be/mutmut.txt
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
  

/home/johnro/vox-magistri-be/frontend/src/features/session/components/PlanStepFields.tsx:7:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    5 │ import { ABILITIES, STEP_KINDS } from "../sessionLogic";
    6 │ 
  > 7 │ export function PlanStepFields({
      │                 ^^^^^^^^^^^^^^
    8 │   step,
    9 │   index,
  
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
  

/home/johnro/vox-magistri-be/frontend/src/features/turns/draftSync.ts:63:27 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 37 detected (max: 15).
  
    61 │     }
    62 │     const operationSession = sessionId;
  > 63 │     const run = (async () => {
       │                           ^^^
    64 │       while (true) {
    65 │         const server = turnDraftRef.current;
  
  i Please refactor this function to reduce its complexity score from 37 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/turns/turnsLogic.ts:57:7 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    55 │       action: (draftId: string, revision: number) => Promise<void>,
    56 │       options?: { requireDraft?: boolean; lockDuringSave?: boolean },
  > 57 │     ) => {
       │       ^^^
    58 │       if (!sessionId || actionInFlightRef.current) return;
    59 │       const current = sync.turnDraftRef.current;
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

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

  ! Excessive complexity of 19 detected (max: 15).
  
    245 │     };
    246 │ 
  > 247 │     socket.onmessage = (rawEvent) => {
        │                                   ^^^
    248 │       if (disposed) return;
    249 │ 
  
  i Please refactor this function to reduce its complexity score from 19 to the max allowed complexity 15.
  

/home/johnro/vox-magistri-be/frontend/src/features/session/useSessionSocket.ts:221:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook does not specify all of its dependencies: streamingByMessageId[event.message_id]
  
    219 │   );
    220 │ 
  > 221 │   useEffect(() => {
        │   ^^^^^^^^^
    222 │     if (!sessionId) {
    223 │       setConnectionState("closed");
  
  i This dependency is not specified in the hook dependency list.
  
    284 │         case "token": {
    285 │           const nextContent =
  > 286 │             (streamingByMessageId[event.message_id] ?? "") + event.content;
        │              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    287 │           setStreamingByMessageId((prev) => ({
    288 │             ...prev,
  

/home/johnro/vox-magistri-be/frontend/src/shared/lib/manualWorldPin.ts:45:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    43 │ }
    44 │ 
  > 45 │ function boundedNotes(narration: string, selection: string): string {
       │          ^^^^^^^^^^^^
    46 │   const ranges = sentenceRanges(narration)
    47 │   const selectionIndex = narration.indexOf(selection)
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

Checked 148 files in 26ms. No fixes applied.
Found 22 warnings.
Classification: analyzer-complete
```

## Dependency-cruiser frontend graph

```text

  warn no-orphans: src/shared/lib/streaming.ts
    -

  error shared-no-feature-imports: src/shared/lib/character.audit.test.ts → src/features/session/sessionCharacter.ts
    -


x 2 dependency violations (1 errors, 1 warnings). 167 modules, 531 dependencies cruised.

Classification: analyzer-complete
```

## Wallace stylesheet metrics

```text
TOOL-ERROR: Wallace stylesheet metrics exited with unexpected status2.
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/index.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/index.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/CharacterWizardModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/CharacterWizardModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/CharacterCreatorModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/CharacterCreatorModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/ReceiptDiagnostic.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/ReceiptDiagnostic.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/NewCampaignModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/NewCampaignModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/SpeciesBrowserModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/SpeciesBrowserModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/ConsequenceTiles.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/ConsequenceTiles.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/WorldBuilderModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/WorldBuilderModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/AboutModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/AboutModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/modules/DiaryModal.module.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/modules/DiaryModal.module.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/base/layout.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/base/layout.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/base/controls.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/base/controls.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/base/primitive.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/base/primitive.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/base/base.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/base/base.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/base/semantic.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/base/semantic.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/base/modals.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/base/modals.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/SceneBar.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/SceneBar.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/AdminCard.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/AdminCard.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/SlashPicker.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/SlashPicker.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/Roster.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/Roster.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogCorrections.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogCorrections.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogComposer.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogComposer.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/CharacterRail.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/CharacterRail.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/CampaignExplorer.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/CampaignExplorer.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogEntityMark.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogEntityMark.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLog.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLog.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/Menu.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/Menu.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/CampaignNoteEditor.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/CampaignNoteEditor.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/ReferenceBrowser.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/ReferenceBrowser.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogBubble.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogBubble.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/Combat.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/Combat.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/RollCards.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/RollCards.css
Error: ENOENT: no such file or directory, open '/home/johnro/vox-magistri-be/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogEntityCard.css'
    at async open (node:internal/fs/promises:637:25)
    at async readFile (node:internal/fs/promises:1249:14)
    at async Xh (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:521)
    at async Ka (/home/johnro/.npm/_npx/69394da83b82915a/node_modules/wallace-cli/dist/cli.cjs:36:230)
FAILED: /home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogEntityCard.css
CSS ANALYZER COVERAGE
Expected files: 33
Analyzed files: 0
Failed files: 33
Coverage: 0.0%

AGGREGATE CSS METRICS
rules: 0
selectors: 0
declarations: 0
important: 0
id_selectors: 0
empty_rules: 0
media_queries: 0
bytes: 0

TOP 10 SELECTOR COMPLEXITY HOTSPOTS

TOP 10 LARGEST STYLESHEETS

SPECIFICITY HOTSPOTS

ANALYSIS FAILURES
/home/johnro/vox-magistri-be/frontend/src/index.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/CharacterWizardModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/CharacterCreatorModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/ReceiptDiagnostic.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/NewCampaignModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/SpeciesBrowserModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/ConsequenceTiles.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/WorldBuilderModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/AboutModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/modules/DiaryModal.module.css
/home/johnro/vox-magistri-be/frontend/src/styles/base/layout.css
/home/johnro/vox-magistri-be/frontend/src/styles/base/controls.css
/home/johnro/vox-magistri-be/frontend/src/styles/base/primitive.css
/home/johnro/vox-magistri-be/frontend/src/styles/base/base.css
/home/johnro/vox-magistri-be/frontend/src/styles/base/semantic.css
/home/johnro/vox-magistri-be/frontend/src/styles/base/modals.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/SceneBar.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/AdminCard.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/SlashPicker.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/Roster.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogCorrections.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogComposer.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/CharacterRail.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/CampaignExplorer.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogEntityMark.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLog.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/Menu.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/CampaignNoteEditor.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/ReferenceBrowser.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogBubble.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/Combat.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/RollCards.css
/home/johnro/vox-magistri-be/frontend/src/styles/components/NarrativeLogEntityCard.css
Classification: tool-error
```

## Stylelint stylesheet diagnostics

```text
Classification: analyzer-complete
```

## JSCPD duplication

```text
Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [377:2 - 387:7] (10 lines, 91 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [315:5 - 326:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.coverage.test.tsx[39m[22m [240:37 - 255:55] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceSelector.test.tsx[39m[22m [23:22 - 38:65] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceSelector.test.tsx[39m[22m [158:2 - 169:33] (11 lines, 76 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceSelector.test.tsx[39m[22m [126:2 - 138:37]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/wizard/ConsequenceTile.test.tsx[39m[22m [7:18 - 22:79] (15 lines, 113 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/features/session/NarrationEntityCards.test.tsx[39m[22m [174:5 - 185:6] (11 lines, 88 tokens)
   [1m[32mfrontend/src/features/session/NarrationEntityCards.test.tsx[39m[22m [91:6 - 103:4]

Clone found (javascript):
 - [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [45:14 - 125:2] (80 lines, 923 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [26:14 - 45:5]

Clone found (javascript):
 - [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [45:2 - 165:6] (120 lines, 1314 tokens)
   [1m[32mfrontend/src/features/session/Composer.test.tsx[39m[22m [45:8 - 45:5]

Clone found (typescript):
 - [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [180:54 - 194:4] (14 lines, 148 tokens)
   [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [147:52 - 137:2]

Clone found (typescript):
 - [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [225:66 - 241:9] (16 lines, 185 tokens)
   [1m[32mfrontend/src/features/session/useSessionSync.test.ts[39m[22m [147:52 - 140:13]

Clone found (tsx):
 - [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [98:13 - 111:2] (13 lines, 94 tokens)
   [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [47:15 - 60:10]

Clone found (tsx):
 - [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [130:8 - 149:6] (19 lines, 114 tokens)
   [1m[32mfrontend/src/features/combat/CombatTracker.test.tsx[39m[22m [60:10 - 79:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [9:1 - 19:2] (10 lines, 97 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [9:1 - 20:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [19:2 - 56:3] (37 lines, 283 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [22:5 - 59:6]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [132:19 - 145:3] (13 lines, 106 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 136:2]

Clone found (tsx):
 - [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [277:10 - 292:71] (15 lines, 188 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterCreator.test.tsx[39m[22m [211:9 - 227:71]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [125:5 - 142:20] (17 lines, 124 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [86:2 - 103:30]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [191:5 - 222:16] (31 lines, 187 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [86:2 - 103:30]

Clone found (tsx):
 - [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [241:2 - 260:7] (19 lines, 130 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [123:2 - 103:9]

Clone found (css):
 - [1m[32mfrontend/src/styles/components/NarrativeLogCorrections.css[39m[22m [72:2 - 84:2] (12 lines, 115 tokens)
   [1m[32mfrontend/src/styles/components/NarrativeLogComposer.css[39m[22m [19:2 - 31:2]

Clone found (tsx):
 - [1m[32mfrontend/src/shared/shell/AboutModal.test.tsx[39m[22m [17:13 - 30:16] (13 lines, 116 tokens)
   [1m[32mfrontend/src/features/campaign-browser/NewCampaignModal.test.tsx[39m[22m [46:19 - 62:14]

Clone found (typescript):
 - [1m[32mfrontend/src/shared/lib/api.test.ts[39m[22m [278:2 - 306:3] (28 lines, 217 tokens)
   [1m[32mfrontend/src/features/character-builder/wizard/catalogAdapters.test.ts[39m[22m [87:2 - 115:7]

Clone found (javascript):
 - [1m[32mfrontend/src/shared/ui/EntityCard.test.tsx[39m[22m [76:7 - 99:5] (23 lines, 209 tokens)
   [1m[32mfrontend/src/shared/ui/EntityCard.test.tsx[39m[22m [62:2 - 94:7]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [135:6 - 161:3] (26 lines, 188 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterRosterModal.test.tsx[39m[22m [47:4 - 73:2]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [219:2 - 246:6] (27 lines, 162 tokens)
   [1m[32mfrontend/src/features/character-builder/CharacterRosterModal.test.tsx[39m[22m [173:7 - 200:9]

Clone found (tsx):
 - [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [154:2 - 166:6] (12 lines, 122 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [135:2 - 147:5]

Clone found (tsx):
 - [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [415:14 - 428:9] (13 lines, 170 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [385:12 - 200:18]

Clone found (tsx):
 - [1m[32mfrontend/src/App.newCampaign.test.tsx[39m[22m [25:2 - 43:34] (18 lines, 164 tokens)
   [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [32:2 - 50:48]

Clone found (python):
 - [1m[32mtests/inference/test_inference_reply.py[39m[22m [200:25 - 212:51] (12 lines, 128 tokens)
   [1m[32mtests/inference/test_inference_reply.py[39m[22m [83:7 - 95:35]

Clone found (python):
 - [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [84:6 - 94:15] (10 lines, 88 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [63:8 - 73:9]

Clone found (python):
 - [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [210:49 - 220:5] (10 lines, 79 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [171:59 - 182:20]

Clone found (python):
 - [1m[32mtests/inference/test_canon_prompt.py[39m[22m [16:1 - 34:7] (18 lines, 135 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [124:1 - 142:4]

Clone found (python):
 - [1m[32mtests/inference/test_prompt_pipeline.py[39m[22m [34:5 - 44:15] (10 lines, 75 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [132:5 - 142:32]

Clone found (python):
 - [1m[32mtests/inference/test_prompt_pipeline.py[39m[22m [361:5 - 371:7] (10 lines, 113 tokens)
   [1m[32mtests/inference/test_prompt_pipeline.py[39m[22m [339:5 - 349:7]

Clone found (python):
 - [1m[32mtests/architecture/test_code_habits_inventory.py[39m[22m [109:5 - 121:7] (12 lines, 86 tokens)
   [1m[32mtests/architecture/test_code_habits_inventory.py[39m[22m [86:5 - 99:5]

Clone found (python):
 - [1m[32mtests/architecture/test_req0079_ws_generation_fence.py[39m[22m [89:14 - 101:20] (12 lines, 114 tokens)
   [1m[32mtests/architecture/test_req0079_ws_generation_fence.py[39m[22m [62:14 - 74:13]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_store.py[39m[22m [16:9 - 37:2] (21 lines, 146 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [86:2 - 108:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_store.py[39m[22m [178:10 - 192:2] (14 lines, 95 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [94:7 - 38:13]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_store.py[39m[22m [299:2 - 332:2] (33 lines, 223 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [86:2 - 48:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [150:7 - 165:2] (15 lines, 104 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [94:7 - 39:3]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [263:2 - 288:12] (25 lines, 145 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [210:2 - 233:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [318:9 - 333:15] (15 lines, 96 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [195:2 - 210:18]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [333:13 - 347:7] (14 lines, 92 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [211:17 - 224:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [406:69 - 430:12] (24 lines, 165 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [140:67 - 38:13]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [428:3 - 482:14] (54 lines, 360 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [171:2 - 224:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [497:17 - 557:9] (60 lines, 406 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [288:2 - 226:9]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_resolutions.py[39m[22m [132:5 - 143:10] (11 lines, 88 tokens)
   [1m[32mtests/action_economy/test_action_economy_resolutions.py[39m[22m [106:5 - 117:5]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [5:1 - 15:10] (10 lines, 99 tokens)
   [1m[32mtests/action_economy/test_action_economy_store.py[39m[22m [4:1 - 14:6]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [14:11 - 48:6] (34 lines, 223 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [85:5 - 48:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [187:12 - 220:18] (33 lines, 228 tokens)
   [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [13:2 - 47:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [218:17 - 235:2] (17 lines, 114 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [208:15 - 226:9]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_resources.py[39m[22m [20:1 - 30:8] (10 lines, 84 tokens)
   [1m[32mtests/action_economy/test_action_economy_resolutions.py[39m[22m [9:1 - 19:4]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [1:1 - 11:6] (10 lines, 86 tokens)
   [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [3:1 - 12:4]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [8:2 - 21:19] (13 lines, 92 tokens)
   [1m[32mtests/action_economy/test_action_economy_resources.py[39m[22m [17:2 - 19:68]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [45:3 - 69:12] (24 lines, 168 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [298:3 - 322:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [70:2 - 88:12] (18 lines, 117 tokens)
   [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [236:17 - 254:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [127:2 - 151:3] (24 lines, 165 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [86:2 - 432:3]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [159:3 - 173:11] (14 lines, 90 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [212:3 - 226:9]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [179:2 - 199:3] (20 lines, 143 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [302:3 - 69:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_service.py[39m[22m [61:12 - 77:12] (16 lines, 98 tokens)
   [1m[32mtests/action_economy/test_action_economy_service.py[39m[22m [20:2 - 36:15]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_executor.py[39m[22m [9:1 - 22:10] (13 lines, 102 tokens)
   [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [8:1 - 19:68]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_executor.py[39m[22m [22:10 - 46:3] (24 lines, 163 tokens)
   [1m[32mtests/action_economy/test_action_economy_actor_resolution.py[39m[22m [126:2 - 39:3]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_executor.py[39m[22m [56:3 - 86:2] (30 lines, 203 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [175:3 - 204:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_executor.py[39m[22m [99:17 - 118:5] (19 lines, 120 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [206:2 - 224:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_executor.py[39m[22m [154:2 - 208:2] (54 lines, 367 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [295:2 - 174:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_reset.py[39m[22m [15:5 - 37:14] (22 lines, 147 tokens)
   [1m[32mtests/action_economy/test_action_economy_cleanup.py[39m[22m [94:7 - 438:16]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_reset.py[39m[22m [29:9 - 66:2] (37 lines, 255 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [296:13 - 210:18]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_reset.py[39m[22m [70:2 - 127:4] (57 lines, 368 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [295:2 - 237:2]

Clone found (python):
 - [1m[32mtests/action_economy/test_action_economy_reset.py[39m[22m [198:5 - 212:2] (14 lines, 87 tokens)
   [1m[32mtests/action_economy/test_action_economy_attack.py[39m[22m [52:5 - 66:3]

Clone found (python):
 - [1m[32mtests/repos/test_store_migration.py[39m[22m [76:14 - 93:4] (17 lines, 141 tokens)
   [1m[32mtests/repos/test_session_character_store.py[39m[22m [13:9 - 29:7]

Clone found (python):
 - [1m[32mtests/repos/test_store_migration.py[39m[22m [226:2 - 237:13] (11 lines, 95 tokens)
   [1m[32mtests/repos/test_store_migration.py[39m[22m [200:5 - 211:12]

Clone found (python):
 - [1m[32mtests/repos/test_repos_sessions_messages.py[39m[22m [24:2 - 49:7] (25 lines, 142 tokens)
   [1m[32mtests/repos/test_repos_turns_world.py[39m[22m [32:9 - 57:7]

Clone found (python):
 - [1m[32mtests/repos/test_repo_helpers.py[39m[22m [686:2 - 702:5] (16 lines, 119 tokens)
   [1m[32mtests/repos/test_repo_helpers.py[39m[22m [664:2 - 680:9]

Clone found (python):
 - [1m[32mtests/adjudication/test_turn_commit_adjudication.py[39m[22m [109:2 - 120:7] (11 lines, 85 tokens)
   [1m[32mtests/adjudication/test_turn_commit_adjudication.py[39m[22m [72:2 - 83:9]

Clone found (python):
 - [1m[32mtests/encounter/test_encounter_tool_service.py[39m[22m [8:1 - 18:70] (10 lines, 97 tokens)
   [1m[32mtests/encounter/test_encounter_tool.py[39m[22m [38:1 - 48:20]

Clone found (python):
 - [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [38:5 - 48:8] (10 lines, 87 tokens)
   [1m[32mtests/tools/test_roll.py[39m[22m [19:5 - 29:4]

Clone found (python):
 - [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [202:14 - 221:14] (19 lines, 152 tokens)
   [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [131:4 - 150:8]

Clone found (python):
 - [1m[32mtests/tools/test_attack_tool.py[39m[22m [26:1 - 42:6] (16 lines, 97 tokens)
   [1m[32mtests/tools/test_roll.py[39m[22m [13:1 - 29:4]

Clone found (python):
 - [1m[32mtests/tools/test_tool_calling.py[39m[22m [457:5 - 469:6] (12 lines, 94 tokens)
   [1m[32mtests/adjudication/test_adjudication_pipeline.py[39m[22m [36:5 - 48:4]

Clone found (python):
 - [1m[32mtests/tools/test_roll_character.py[39m[22m [28:1 - 42:84] (14 lines, 103 tokens)
   [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [35:1 - 43:66]

Clone found (python):
 - [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [54:1 - 67:10] (13 lines, 102 tokens)
   [1m[32mtests/tools/test_tool_calling.py[39m[22m [456:1 - 469:14]

Clone found (python):
 - [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [258:2 - 268:5] (10 lines, 97 tokens)
   [1m[32mtests/tools/test_narrate_last_turn.py[39m[22m [197:2 - 208:7]

Clone found (python):
 - [1m[32mtests/api/test_session_character_api.py[39m[22m [27:2 - 48:2] (21 lines, 131 tokens)
   [1m[32mtests/action_economy/test_action_economy_legacy.py[39m[22m [118:2 - 138:2]

Clone found (python):
 - [1m[32mtests/api/test_session_character_api.py[39m[22m [63:1 - 73:52] (10 lines, 99 tokens)
   [1m[32mtests/action_economy/test_action_economy_package.py[39m[22m [34:1 - 44:62]

Clone found (python):
 - [1m[32mtests/api/test_ws_session.py[39m[22m [207:19 - 217:5] (10 lines, 80 tokens)
   [1m[32mtests/api/test_ws_session.py[39m[22m [191:4 - 201:90]

Clone found (python):
 - [1m[32mtests/api/test_ws_session.py[39m[22m [242:6 - 254:13] (12 lines, 130 tokens)
   [1m[32mtests/api/test_ws_session.py[39m[22m [220:2 - 232:12]

Clone found (python):
 - [1m[32mtests/api/test_ws_session.py[39m[22m [755:1 - 780:61] (25 lines, 197 tokens)
   [1m[32mtests/api/test_message_corrections_api.py[39m[22m [204:1 - 229:58]

Clone found (python):
 - [1m[32mtests/ingestion/test_open5e_attribution.py[39m[22m [49:4 - 62:4] (13 lines, 108 tokens)
   [1m[32mtests/ingestion/test_ingest_open5e.py[39m[22m [38:2 - 50:2]

Clone found (python):
 - [1m[32mtests/ingestion/test_ingest_rules.py[39m[22m [66:11 - 81:15] (15 lines, 129 tokens)
   [1m[32mtests/ingestion/test_open5e_attribution.py[39m[22m [47:53 - 51:18]

Clone found (python):
 - [1m[32mtests/reference/test_reference_classes_loader.py[39m[22m [16:1 - 44:6] (28 lines, 108 tokens)
   [1m[32mtests/api/test_reference_classes_route.py[39m[22m [6:1 - 34:75]

Clone found (python):
 - [1m[32mtests/reference/test_rules_hybrid_search.py[39m[22m [104:9 - 120:7] (16 lines, 102 tokens)
   [1m[32mtests/reference/test_rules_hybrid_search.py[39m[22m [62:9 - 78:9]

Clone found (python):
 - [1m[32mtests/reference/test_reference_species_loader.py[39m[22m [126:12 - 138:68] (12 lines, 113 tokens)
   [1m[32mtests/reference/test_reference_species_loader.py[39m[22m [113:4 - 125:64]

Clone found (python):
 - [1m[32mtests/turn/test_turn_commit_workflow.py[39m[22m [405:12 - 416:15] (11 lines, 83 tokens)
   [1m[32mtests/turn/test_turn_commit_workflow.py[39m[22m [350:13 - 361:14]

Clone found (python):
 - [1m[32mtests/turn/test_turn_audit_characterization.py[39m[22m [37:14 - 72:2] (35 lines, 234 tokens)
   [1m[32mtests/turn/test_turn_commit_workflow.py[39m[22m [128:6 - 165:2]

Clone found (python):
 - [1m[32mtests/turn/test_turn_store.py[39m[22m [240:9 - 254:30] (14 lines, 108 tokens)
   [1m[32mtests/repos/test_session_character_store.py[39m[22m [216:5 - 230:33]

Clone found (python):
 - [1m[32mtests/turn/test_turn_store.py[39m[22m [384:25 - 396:33] (12 lines, 93 tokens)
   [1m[32mtests/repos/test_session_character_store.py[39m[22m [218:18 - 230:33]

Clone found (python):
 - [1m[32mtests/turn/test_message_kind.py[39m[22m [26:3 - 44:6] (18 lines, 186 tokens)
   [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [52:2 - 70:4]

Clone found (python):
 - [1m[32mtests/turn/test_turn_draft_service.py[39m[22m [191:8 - 209:9] (18 lines, 96 tokens)
   [1m[32mtests/turn/test_turn_draft_service.py[39m[22m [150:2 - 168:7]

Clone found (python):
 - [1m[32mtests/turn/test_mutation_store.py[39m[22m [157:13 - 173:29] (16 lines, 112 tokens)
   [1m[32mtests/repos/test_session_character_store.py[39m[22m [215:11 - 230:33]

Clone found (python):
 - [1m[32mtests/character/test_character_section.py[39m[22m [18:2 - 30:2] (12 lines, 89 tokens)
   [1m[32mtests/api/test_session_character_api.py[39m[22m [16:6 - 28:15]

Clone found (python):
 - [1m[32mtests/character/test_character_wiring.py[39m[22m [25:5 - 41:2] (16 lines, 147 tokens)
   [1m[32mtests/repos/test_session_character_store.py[39m[22m [12:2 - 29:7]

Clone found (python):
 - [1m[32mtests/character/test_character_wiring.py[39m[22m [52:1 - 63:8] (11 lines, 96 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [131:1 - 142:4]

Clone found (python):
 - [1m[32mtests/character/test_character_dice_dispatch.py[39m[22m [29:7 - 45:16] (16 lines, 101 tokens)
   [1m[32mtests/tools/test_roll_character.py[39m[22m [25:1 - 29:4]

Clone found (python):
 - [1m[32mtests/character/test_character_dice_dispatch.py[39m[22m [52:7 - 64:4] (12 lines, 110 tokens)
   [1m[32mtests/tools/test_slash_dispatch.py[39m[22m [586:2 - 597:11]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_validation.py[39m[22m [51:47 - 61:10] (10 lines, 80 tokens)
   [1m[32mtests/campaign/test_campaign_validation.py[39m[22m [41:44 - 50:2]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [22:5 - 40:4] (18 lines, 106 tokens)
   [1m[32mtests/character/test_character_wiring.py[39m[22m [59:5 - 77:7]

Clone found (python):
 - [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [117:56 - 127:17] (10 lines, 98 tokens)
   [1m[32mtests/campaign/test_campaign_setup_narrator.py[39m[22m [40:63 - 50:12]

Clone found (python):
 - [1m[32mtests/world/test_world_injection.py[39m[22m [24:1 - 42:17] (18 lines, 154 tokens)
   [1m[32mtests/repos/test_session_character_store.py[39m[22m [12:1 - 93:13]

Clone found (python):
 - [1m[32mtests/world/test_world_injection.py[39m[22m [55:1 - 66:6] (11 lines, 96 tokens)
   [1m[32mtests/inference/test_narrative_only_prompt.py[39m[22m [131:1 - 142:4]

Clone found (python):
 - [1m[32mtests/world/test_world_injection.py[39m[22m [81:1 - 95:7] (14 lines, 84 tokens)
   [1m[32mtests/character/test_character_wiring.py[39m[22m [63:1 - 77:7]

Clone found (python):
 - [1m[32mtests/world/test_world_detection_worker.py[39m[22m [95:1 - 105:12] (10 lines, 89 tokens)
   [1m[32mtests/inference/test_regenerate_worker.py[39m[22m [43:1 - 53:7]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [51:52 - 62:7] (11 lines, 101 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [43:42 - 54:3]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [65:10 - 75:66] (10 lines, 94 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [54:11 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [79:8 - 110:55] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [112:5 - 135:69] (23 lines, 228 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [101:5 - 124:70]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [139:8 - 150:8] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [128:8 - 139:8]

Clone found (python):
 - [1m[32mscripts/ingestion/feats.py[39m[22m [150:8 - 167:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [139:8 - 156:2]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [150:2 - 180:77] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [34:2 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [184:12 - 206:6] (22 lines, 296 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 90:10]

Clone found (python):
 - [1m[32mscripts/ingestion/creatures.py[39m[22m [217:5 - 235:16] (18 lines, 187 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [101:5 - 119:7]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [11:27 - 24:6] (13 lines, 89 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [70:2 - 83:10]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [45:5 - 70:2] (25 lines, 298 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [88:2 - 113:7]

Clone found (python):
 - [1m[32mscripts/ingestion/core.py[39m[22m [89:2 - 102:7] (13 lines, 159 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [127:2 - 140:12]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [39:7 - 62:14] (23 lines, 211 tokens)
   [1m[32mscripts/ingestion/feats.py[39m[22m [39:9 - 54:3]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [61:13 - 73:72] (12 lines, 108 tokens)
   [1m[32mscripts/ingestion/feats.py[39m[22m [63:2 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [77:14 - 108:61] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [110:5 - 133:75] (23 lines, 228 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [101:5 - 124:70]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [137:14 - 148:14] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [128:8 - 139:8]

Clone found (python):
 - [1m[32mscripts/ingestion/backgrounds.py[39m[22m [148:14 - 165:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [139:8 - 156:2]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [77:2 - 93:8] (16 lines, 166 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [38:2 - 54:4]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [128:2 - 156:8] (28 lines, 340 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [70:2 - 98:8]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [165:2 - 183:8] (18 lines, 165 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [102:2 - 120:13]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [213:8 - 230:2] (17 lines, 177 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [139:2 - 156:2]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [41:12 - 71:72] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [34:2 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [75:13 - 106:61] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [135:13 - 146:13] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [128:8 - 139:8]

Clone found (python):
 - [1m[32mscripts/ingestion/magicitems.py[39m[22m [146:13 - 163:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [139:8 - 156:2]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [29:11 - 42:9] (13 lines, 142 tokens)
   [1m[32mscripts/ingestion/core.py[39m[22m [35:15 - 48:13]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [38:16 - 68:75] (30 lines, 271 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [34:26 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 128:71] (23 lines, 228 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [101:5 - 124:70]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [145:10 - 162:2] (17 lines, 189 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [327:12 - 156:2]

Clone found (python):
 - [1m[32mscripts/ingestion/config.py[39m[22m [36:2 - 69:2] (33 lines, 132 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [9:2 - 44:26]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [72:3 - 102:67] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [34:2 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [106:9 - 137:56] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [139:5 - 162:70] (23 lines, 254 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [101:5 - 131:75]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [166:9 - 177:9] (11 lines, 85 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [128:8 - 139:8]

Clone found (python):
 - [1m[32mscripts/ingestion/spells.py[39m[22m [177:9 - 194:2] (17 lines, 181 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [139:8 - 156:2]

Clone found (python):
 - [1m[32mscripts/ingestion/sections.py[39m[22m [49:1 - 68:15] (19 lines, 202 tokens)
   [1m[32mscripts/ingestion/feats.py[39m[22m [43:1 - 54:3]

Clone found (python):
 - [1m[32mscripts/ingestion/sections.py[39m[22m [70:12 - 80:73] (10 lines, 91 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [54:2 - 64:74]

Clone found (python):
 - [1m[32mscripts/ingestion/sections.py[39m[22m [90:11 - 121:35] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/armor.py[39m[22m [68:8 - 99:56]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [418:5 - 429:77] (11 lines, 135 tokens)
   [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [101:2 - 112:79]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_resolutions.py[39m[22m [119:13 - 130:18] (11 lines, 170 tokens)
   [1m[32mapp/services/action_economy/action_economy_resolutions.py[39m[22m [79:14 - 90:19]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [175:10 - 189:2] (14 lines, 88 tokens)
   [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [134:9 - 148:2]

Clone found (python):
 - [1m[32mapp/services/action_economy/action_economy_service.py[39m[22m [213:8 - 224:2] (11 lines, 103 tokens)
   [1m[32mapp/services/action_economy/action_economy_executor.py[39m[22m [97:8 - 108:16]

Clone found (python):
 - [1m[32mapp/intelligence/tools/monster.py[39m[22m [34:1 - 47:4] (13 lines, 92 tokens)
   [1m[32mapp/services/turn/turn_plan_guide.py[39m[22m [16:9 - 29:6]

Clone found (python):
 - [1m[32mapp/intelligence/workflows/rules.py[39m[22m [36:27 - 48:28] (12 lines, 87 tokens)
   [1m[32mapp/intelligence/workflows/rules.py[39m[22m [20:25 - 32:26]

Clone found (python):
 - [1m[32mapp/intelligence/encounter_mapper.py[39m[22m [6:1 - 30:4] (24 lines, 99 tokens)
   [1m[32mapp/intelligence/tools/encounter.py[39m[22m [41:1 - 63:17]

Clone found (python):
 - [1m[32mapp/intelligence/intent_models.py[39m[22m [8:5 - 19:5] (11 lines, 128 tokens)
   [1m[32mapp/intelligence/encounter_schema.py[39m[22m [53:5 - 64:4]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [80:9 - 90:7] (10 lines, 97 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [339:7 - 349:12]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [95:9 - 107:7] (12 lines, 115 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [366:7 - 378:3]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [134:5 - 146:7] (12 lines, 121 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [436:5 - 448:32]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [162:14 - 175:7] (13 lines, 176 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [687:9 - 700:4]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [182:12 - 199:4] (17 lines, 89 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [707:21 - 723:5]

Clone found (python):
 - [1m[32mapp/repos/messages.py[39m[22m [213:13 - 225:25] (12 lines, 109 tokens)
   [1m[32mapp/repos/__init__.py[39m[22m [282:5 - 294:7]

Clone found (python):
 - [1m[32mapp/repos/world.py[39m[22m [45:2 - 58:10] (13 lines, 127 tokens)
   [1m[32mapp/repos/__init__.py[39m[22m [301:9 - 314:7]

Clone found (python):
 - [1m[32mapp/reference/feats.py[39m[22m [21:5 - 31:5] (10 lines, 85 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9]

Clone found (python):
 - [1m[32mapp/reference/creatures.py[39m[22m [32:9 - 42:5] (10 lines, 85 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9]

Clone found (python):
 - [1m[32mapp/reference/rules.py[39m[22m [11:5 - 21:12] (10 lines, 85 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9]

Clone found (python):
 - [1m[32mapp/reference/magicitems.py[39m[22m [11:10 - 22:7] (11 lines, 95 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 32:13]

Clone found (python):
 - [1m[32mapp/reference/conditions.py[39m[22m [11:10 - 21:4] (10 lines, 88 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:4]

Clone found (python):
 - [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12] (10 lines, 85 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9]

Clone found (python):
 - [1m[32mapp/reference/spells.py[39m[22m [11:6 - 21:6] (10 lines, 85 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9]

Clone found (python):
 - [1m[32mapp/reference/sections.py[39m[22m [11:8 - 21:7] (10 lines, 85 tokens)
   [1m[32mapp/reference/armor.py[39m[22m [11:6 - 21:9]

Clone found (python):
 - [1m[32mapp/services/game_mutation_service.py[39m[22m [256:9 - 266:11] (10 lines, 103 tokens)
   [1m[32mapp/services/game_mutation_service.py[39m[22m [92:9 - 102:8]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [55:5 - 65:2] (10 lines, 122 tokens)
   [1m[32mapp/repos/__init__.py[39m[22m [303:5 - 314:7]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [152:5 - 163:2] (11 lines, 185 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [689:5 - 175:20]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [176:5 - 187:2] (11 lines, 120 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [436:5 - 448:32]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [220:5 - 235:6] (15 lines, 133 tokens)
   [1m[32mapp/type_defs.py[39m[22m [175:2 - 188:4]

[90m┌────────────[39m[90m┬────────────────[39m[90m┬─────────────[39m[90m┬──────────────[39m[90m┬──────────────[39m[90m┬──────────────────[39m[90m┬───────────────────┐[39m
[90m│[39m[31m Format     [39m[90m│[39m[31m Files analyzed [39m[90m│[39m[31m Total lines [39m[90m│[39m[31m Total tokens [39m[90m│[39m[31m Clones found [39m[90m│[39m[31m Duplicated lines [39m[90m│[39m[31m Duplicated tokens [39m[90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m javascript [90m│[39m 70             [90m│[39m 5159        [90m│[39m 52988        [90m│[39m 3            [90m│[39m 223 (4.32%)      [90m│[39m 2446 (4.62%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m tsx        [90m│[39m 74             [90m│[39m 10817       [90m│[39m 106171       [90m│[39m 21           [90m│[39m 360 (3.33%)      [90m│[39m 2839 (2.67%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m typescript [90m│[39m 69             [90m│[39m 10158       [90m│[39m 93596        [90m│[39m 3            [90m│[39m 58 (0.57%)       [90m│[39m 550 (0.59%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m css        [90m│[39m 33             [90m│[39m 4118        [90m│[39m 25144        [90m│[39m 1            [90m│[39m 12 (0.29%)       [90m│[39m 115 (0.46%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m python     [90m│[39m 368            [90m│[39m 63966       [90m│[39m 563995       [90m│[39m 151          [90m│[39m 2683 (4.19%)     [90m│[39m 22593 (4.01%)     [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m [1mTotal:[22m     [90m│[39m 614            [90m│[39m 94218       [90m│[39m 841894       [90m│[39m 179          [90m│[39m 3336 (3.54%)     [90m│[39m 28543 (3.39%)     [90m│[39m
[90m└────────────[39m[90m┴────────────────[39m[90m┴─────────────[39m[90m┴──────────────[39m[90m┴──────────────[39m[90m┴──────────────────[39m[90m┴───────────────────┘[39m
[90mFound 179 clones.[39m
[3m[90mDetection time:[39m[23m: 9.807s
Classification: analyzer-complete
```
