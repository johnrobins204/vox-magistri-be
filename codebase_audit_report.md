# Deterministic Codebase Audit Report
- **Generated:** 2026-12-14 23:42:08 UTC
- **Root:** vox-magistri-be
- **Owned files:** 489
- **Scope contract:** docs/audit/audit-scope.json

Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.

## Ruff structural diagnostics

```text
/home/johnro/vox-magistri-be/app/api/v1/campaign.py:53:36: PLR2004 Magic value used in comparison, consider replacing `8000` with a constant variable
/home/johnro/vox-magistri-be/app/api/v1/session.py:239:11: C901 `stream_message` is too complex (16 > 10)
/home/johnro/vox-magistri-be/app/api/v1/session.py:251:15: C901 `events` is too complex (13 > 10)
/home/johnro/vox-magistri-be/app/api/v1/session.py:251:15: PLR0912 Too many branches (14 > 12)
/home/johnro/vox-magistri-be/app/api/v1/turn.py:96:11: C901 `_open_session_locked` is too complex (13 > 10)
/home/johnro/vox-magistri-be/app/api/v1/turn.py:96:11: PLR0912 Too many branches (14 > 12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:59:11: PLR0911 Too many return statements (7 > 6)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:155:11: C901 `_await_reply` is too complex (25 > 10)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:155:11: PLR0912 Too many branches (22 > 12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:155:11: PLR0915 Too many statements (62 > 50)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:268:11: C901 `ws_session` is too complex (20 > 10)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:268:11: PLR0912 Too many branches (22 > 12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py:268:11: PLR0915 Too many statements (56 > 50)
/home/johnro/vox-magistri-be/app/factory.py:29:5: C901 `create_app` is too complex (17 > 10)
/home/johnro/vox-magistri-be/app/factory.py:29:5: PLR0915 Too many statements (65 > 50)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py:68:5: C901 `assemble_adjudication_state` is too complex (13 > 10)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py:68:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py:68:5: PLR0912 Too many branches (15 > 12)
/home/johnro/vox-magistri-be/app/intelligence/adjudication.py:118:29: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/client.py:206:44: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/encounter_mapper.py:70:26: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/monster_blocks.py:33:5: C901 `render_stat_block` is too complex (13 > 10)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py:85:5: C901 `build_bounded_canon_narrative_context` is too complex (12 > 10)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py:267:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py:338:5: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py:364:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/prompts/chat.py:432:5: PLR0913 Too many arguments in function definition (15 > 5)
/home/johnro/vox-magistri-be/app/intelligence/prompts/formats.py:21:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/intelligence/prompts/one_shot.py:30:9: PLR0911 Too many return statements (9 > 6)
/home/johnro/vox-magistri-be/app/intelligence/prompts/workflow.py:17:91: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py:61:23: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py:165:23: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py:215:5: C901 `_preflight_combat` is too complex (13 > 10)
/home/johnro/vox-magistri-be/app/intelligence/tools/attack.py:268:15: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/encounter.py:123:5: C901 `_parse_args` is too complex (19 > 10)
/home/johnro/vox-magistri-be/app/intelligence/tools/encounter.py:123:5: PLR0912 Too many branches (20 > 12)
/home/johnro/vox-magistri-be/app/intelligence/tools/encounter.py:253:26: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/narrate.py:118:5: C901 `_run_last_turn` is too complex (19 > 10)
/home/johnro/vox-magistri-be/app/intelligence/tools/narrate.py:118:5: PLR0912 Too many branches (16 > 12)
/home/johnro/vox-magistri-be/app/intelligence/tools/narrate.py:118:5: PLR0915 Too many statements (74 > 50)
/home/johnro/vox-magistri-be/app/intelligence/tools/narrate.py:340:33: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:68:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:70:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:77:59: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:84:5: C901 `select_rules` is too complex (15 > 10)
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:84:5: PLR0912 Too many branches (14 > 12)
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:157:28: PLR2004 Magic value used in comparison, consider replacing `0.3` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:203:5: C901 `run` is too complex (14 > 10)
/home/johnro/vox-magistri-be/app/intelligence/tools/rules.py:203:5: PLR0912 Too many branches (14 > 12)
/home/johnro/vox-magistri-be/app/intelligence/turn_plan.py:38:24: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/app/intelligence/world_mentions.py:219:5: C901 `detect_mentions` is too complex (14 > 10)
/home/johnro/vox-magistri-be/app/intelligence/world_mentions.py:219:5: PLR0912 Too many branches (13 > 12)
/home/johnro/vox-magistri-be/app/models/character/character.py:53:9: PLR1730 [*] Replace `if` statement with `min` call
/home/johnro/vox-magistri-be/app/models/character/progression.py:71:21: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/models/conditions.py:16:24: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/app/models/inventory/equipment.py:52:99: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/app/repos/__init__.py:84:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/repos/__init__.py:121:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/repos/__init__.py:151:9: PLR0913 Too many arguments in function definition (14 > 5)
/home/johnro/vox-magistri-be/app/repos/__init__.py:271:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/repos/__init__.py:290:9: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/repos/db.py:201:31: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/app/repos/messages.py:215:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:175:33: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:231:5: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:272:5: PLR0913 Too many arguments in function definition (9 > 5)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:336:5: C901 `prepare_commit_message_bundle` is too complex (18 > 10)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:336:5: PLR0913 Too many arguments in function definition (14 > 5)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:336:5: PLR0912 Too many branches (19 > 12)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:336:5: PLR0915 Too many statements (51 > 50)
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:367:70: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:381:97: PLR2004 Magic value used in comparison, consider replacing `128` with a constant variable
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:433:28: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:441:31: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:482:86: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
/home/johnro/vox-magistri-be/app/repos/repo_helpers.py:485:68: PLR2004 Magic value used in comparison, consider replacing `2000` with a constant variable
/home/johnro/vox-magistri-be/app/repos/sessions.py:45:79: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/app/repos/sessions.py:331:87: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
/home/johnro/vox-magistri-be/app/repos/turns.py:132:79: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/app/repos/turns.py:134:73: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/app/repos/turns.py:149:77: PLR2004 Magic value used in comparison, consider replacing `128` with a constant variable
/home/johnro/vox-magistri-be/app/repos/turns.py:158:5: PLR0913 Too many arguments in function definition (14 > 5)
/home/johnro/vox-magistri-be/app/repos/turns.py:368:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/repos/turns.py:436:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/repos/turns.py:500:9: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/repos/turns.py:632:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/repos/turns.py:689:9: PLR0913 Too many arguments in function definition (14 > 5)
/home/johnro/vox-magistri-be/app/repos/world.py:47:9: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_effects.py:139:86: PLR2004 Magic value used in comparison, consider replacing `999` with a constant variable
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_effects.py:199:5: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py:97:9: PLR0913 Too many arguments in function definition (11 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py:158:9: PLR0913 Too many arguments in function definition (11 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py:264:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py:280:9: PLR0913 Too many arguments in function definition (11 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_executor.py:414:5: PLR0913 Too many arguments in function definition (12 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py:79:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py:89:74: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py:119:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py:129:74: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py:169:47: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_resolutions.py:247:5: PLR0913 Too many arguments in function definition (9 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_service.py:73:9: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_service.py:158:9: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_service.py:213:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/services/action_economy/action_economy_service.py:239:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/adjudication_pipeline.py:86:5: C901 `_fallback_outcome` is too complex (11 > 10)
/home/johnro/vox-magistri-be/app/services/adjudication_pipeline.py:95:32: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/services/adjudication_pipeline.py:97:28: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/services/campaign_setup.py:10:19: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/app/services/character_mutations.py:47:26: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/app/services/character_mutations.py:65:16: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/services/character_mutations.py:89:22: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/app/services/encounter_transitions.py:168:41: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/app/services/game_mutation_service.py:102:9: C901 `prepare` is too complex (22 > 10)
/home/johnro/vox-magistri-be/app/services/game_mutation_service.py:102:9: PLR0912 Too many branches (24 > 12)
/home/johnro/vox-magistri-be/app/services/game_mutation_service.py:102:9: PLR0915 Too many statements (68 > 50)
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:50:9: C901 `execute_attack` is too complex (17 > 10)
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:50:9: PLR0912 Too many branches (16 > 12)
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:56:90: PLR2004 Magic value used in comparison, consider replacing `999` with a constant variable
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:58:83: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:60:80: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:109:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:114:35: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/app/services/game_mutation_workflow.py:116:35: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
/home/johnro/vox-magistri-be/app/services/inference_service.py:739:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/services/inference_service.py:874:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/inference_service.py:1006:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py:349:9: PLR0913 Too many arguments in function definition (9 > 5)
/home/johnro/vox-magistri-be/app/services/turn/turn_plan_guide.py:40:9: PLR0911 Too many return statements (9 > 6)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_commit.py:189:5: PLR0913 Too many arguments in function definition (9 > 5)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_commit.py:229:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_display.py:7:5: PLR0913 Too many arguments in function definition (12 > 5)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_display.py:103:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/turn/turn_workflow_projection.py:49:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/services/world_mining.py:24:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:55:9: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:129:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:145:9: PLR0913 Too many arguments in function definition (14 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:169:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:199:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:214:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:352:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/app/type_defs.py:364:9: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/scripts/backlog.py:265:5: C901 `main` is too complex (11 > 10)
/home/johnro/vox-magistri-be/scripts/detect_replay.py:66:5: C901 `_scan` is too complex (11 > 10)
/home/johnro/vox-magistri-be/scripts/ingestion/classes.py:141:5: C901 `build_class_catalog` is too complex (24 > 10)
/home/johnro/vox-magistri-be/scripts/ingestion/classes.py:141:5: PLR0912 Too many branches (23 > 12)
/home/johnro/vox-magistri-be/scripts/ingestion/classes.py:141:5: PLR0915 Too many statements (68 > 50)
/home/johnro/vox-magistri-be/scripts/ingestion/classes.py:242:41: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/scripts/ingestion/core.py:53:48: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/scripts/ingestion/creatures.py:96:48: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/scripts/ingestion/open5e.py:67:29: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/scripts/sync_open5e.py:65:32: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
/home/johnro/vox-magistri-be/scripts/sync_open5e.py:65:59: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
/home/johnro/vox-magistri-be/scripts/sync_open5e.py:70:34: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_about_api.py:12:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_about_api.py:41:12: PLR0402 [*] Use `from app import metadata` in lieu of alias
/home/johnro/vox-magistri-be/tests/test_action_economy_actor_resolution.py:292:86: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_actor_resolution.py:295:64: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_actor_resolution.py:341:68: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_actor_resolution.py:344:84: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_attack.py:103:72: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_attack.py:302:64: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_attack.py:303:72: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_audit_characterization.py:109:63: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_compat_cutover.py:145:5: C901 `test_wp5_fixtures_use_explicit_canonical_nested_json` is too complex (12 > 10)
/home/johnro/vox-magistri-be/tests/test_action_economy_contract.py:23:31: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_contract.py:52:91: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_executor.py:263:80: PLR2004 Magic value used in comparison, consider replacing `25` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_executor.py:383:59: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_models.py:33:39: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_models.py:35:40: PLR2004 Magic value used in comparison, consider replacing `45` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_models.py:74:55: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_models.py:119:52: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_models.py:120:53: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_package.py:12:8: PLR0402 [*] Use `from app.models import action_economy` in lieu of alias
/home/johnro/vox-magistri-be/tests/test_action_economy_reset.py:181:46: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_reset.py:256:74: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:38:28: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:40:47: PLR2004 Magic value used in comparison, consider replacing `22` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:41:34: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:50:32: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:94:41: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:95:38: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resolutions.py:158:90: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resources.py:62:61: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resources.py:150:52: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_resources.py:228:34: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_store.py:78:96: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_store.py:143:86: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_transitions.py:78:80: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_transitions.py:83:73: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
/home/johnro/vox-magistri-be/tests/test_action_economy_transitions.py:201:80: PLR2004 Magic value used in comparison, consider replacing `25` with a constant variable
/home/johnro/vox-magistri-be/tests/test_adjudication_pipeline.py:72:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_adjudication_pipeline.py:109:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_adjudication_pipeline.py:126:38: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_adjudication_workflow.py:57:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_adjudication_workflow.py:98:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_adjudication_workflow.py:153:78: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_agent_configuration.py:213:12: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/tests/test_agent_configuration.py:213:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_app_factory.py:10:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:123:26: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:124:35: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:125:36: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:128:30: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:146:46: PLR2004 Magic value used in comparison, consider replacing `11` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:148:40: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:158:36: PLR2004 Magic value used in comparison, consider replacing `11` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:170:30: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:171:36: PLR2004 Magic value used in comparison, consider replacing `21` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:182:40: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:190:40: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:197:46: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:242:42: PLR2004 Magic value used in comparison, consider replacing `-5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_attack_tool.py:251:36: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_audit_dependency_remediation.py:84:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_backlog_cli.py:185:35: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_backlog_schema.py:96:26: PLR2004 Magic value used in comparison, consider replacing `77` with a constant variable
/home/johnro/vox-magistri-be/tests/test_backlog_schema.py:117:34: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_model.py:15:29: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_model.py:16:36: PLR2004 Magic value used in comparison, consider replacing `120` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_model.py:73:65: PLR2004 Magic value used in comparison, consider replacing `27` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:11:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:17:59: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:28:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:34:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:37:81: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:38:86: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:39:60: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:40:57: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:49:80: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:56:12: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py:76:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_npc_model.py:33:34: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_npc_model.py:159:34: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_prompt_api.py:66:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_prompt_api.py:101:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_prompt_api.py:115:12: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_prompt_api.py:126:40: PLR2004 Magic value used in comparison, consider replacing `502` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_prompt_api.py:136:36: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_reference_api.py:37:64: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_reference_api.py:40:65: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_reference_api.py:46:64: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_reference_api.py:47:68: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_setup_api.py:21:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_setup_api.py:46:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_setup_api.py:98:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_validation.py:21:60: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_campaign_validation.py:22:69: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_canon_prompt.py:58:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_dice_dispatch.py:72:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_mutators.py:39:41: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_mutators.py:46:77: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_mutators.py:56:83: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_mutators.py:57:83: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_mutators.py:101:46: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_mutators.py:102:56: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:59:39: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:67:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:68:72: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:83:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:85:56: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:86:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:93:79: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:99:100: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:117:62: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:123:75: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py:134:56: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_read_api.py:20:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_read_api.py:29:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_read_api.py:41:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_read_api.py:47:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_read_api.py:55:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_read_api.py:66:40: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:146:26: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:159:26: PLR2004 Magic value used in comparison, consider replacing `50` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:168:26: PLR2004 Magic value used in comparison, consider replacing `50` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:188:25: PLR2004 Magic value used in comparison, consider replacing `60` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:189:43: PLR2004 Magic value used in comparison, consider replacing `60` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:190:31: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:191:27: PLR2004 Magic value used in comparison, consider replacing `1024` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:218:28: PLR2004 Magic value used in comparison, consider replacing `1024` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_section.py:219:28: PLR2004 Magic value used in comparison, consider replacing `968` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_wiring.py:83:90: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
/home/johnro/vox-magistri-be/tests/test_character_wiring.py:217:30: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_cleanup_surfaces.py:414:39: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_code_habits_inventory.py:223:5: C901 `test_t02_t04_consultant_candidate_counts` is too complex (12 > 10)
/home/johnro/vox-magistri-be/tests/test_code_habits_inventory.py:295:43: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:51:60: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:52:68: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:65:60: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:66:68: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:67:94: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:79:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:88:35: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:89:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:90:75: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py:100:35: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_creature_model.py:91:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_creature_model.py:110:48: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_creatures_wiring.py:51:57: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
/home/johnro/vox-magistri-be/tests/test_detect_replay.py:132:66: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_detect_replay.py:142:58: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_embeddings.py:3:8: PLR0402 [*] Use `from app.intelligence import embeddings` in lieu of alias
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:26:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:64:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:70:71: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:71:60: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:97:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:98:57: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:109:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:111:41: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:112:37: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:124:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:133:46: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:143:42: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:145:67: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_api.py:151:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_order.py:47:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_order.py:79:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_prompt.py:39:28: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:62:32: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:74:68: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:78:73: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:79:93: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:88:39: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:93:39: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:103:39: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:113:74: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:121:39: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:206:39: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:217:56: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:218:52: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:239:36: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:240:32: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_service.py:264:39: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
/home/johnro/vox-magistri-be/tests/test_encounter_store.py:42:74: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_factory_lifespan.py:6:8: PLR0402 [*] Use `from app import factory` in lieu of alias
/home/johnro/vox-magistri-be/tests/test_factory_lifespan.py:129:39: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_factory_lifespan.py:132:38: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_factory_lifespan.py:134:44: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:30:82: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:37:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:48:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:67:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:69:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:77:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:78:69: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:92:12: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:95:84: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:97:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:132:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:133:69: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_api.py:134:77: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_service.py:81:49: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_service.py:87:51: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_service.py:113:62: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_service.py:114:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_game_mutation_service.py:118:60: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_architecture.py:109:57: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_architecture.py:120:30: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_audit_characterization.py:116:46: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_health.py:15:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_health.py:29:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_health.py:45:40: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:50:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:122:43: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:128:41: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:130:30: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:214:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:284:40: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:300:5: PLR0915 Too many statements (54 > 50)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:337:41: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:546:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_streaming.py:490:45: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_workflows.py:97:27: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_workflows.py:115:30: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_inference_workflows.py:151:48: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_classes.py:150:56: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_classes.py:154:56: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_classes.py:193:68: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_classes.py:261:30: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_creatures.py:133:28: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_creatures.py:170:28: PLR2004 Magic value used in comparison, consider replacing `0.25` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_creatures.py:329:41: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_creatures.py:377:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ingest_rules.py:243:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:10:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:19:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:24:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:27:36: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:56:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:63:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py:65:94: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:26:37: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:124:44: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:132:39: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:135:79: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:141:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:143:80: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:148:40: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py:176:30: PLR2004 Magic value used in comparison, consider replacing `1008` with a constant variable
/home/johnro/vox-magistri-be/tests/test_logging_consistency.py:81:34: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
/home/johnro/vox-magistri-be/tests/test_main_wiring.py:90:29: PLR2004 Magic value used in comparison, consider replacing `6100` with a constant variable
/home/johnro/vox-magistri-be/tests/test_main_wiring.py:92:29: PLR2004 Magic value used in comparison, consider replacing `6300` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:47:76: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:48:63: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:57:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:69:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:84:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:93:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:102:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:110:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:118:32: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:126:32: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:134:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:144:32: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:153:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:167:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:176:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:187:32: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:198:32: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:237:36: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:242:36: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_message_kind.py:192:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:32:35: PLR2004 Magic value used in comparison, consider replacing `-5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:33:36: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:35:43: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:97:23: PLR2004 Magic value used in comparison, consider replacing `16` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:114:37: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:115:37: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:116:41: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:120:27: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:121:39: PLR2004 Magic value used in comparison, consider replacing `21` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:124:22: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:125:39: PLR2004 Magic value used in comparison, consider replacing `28` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:130:30: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:135:30: PLR2004 Magic value used in comparison, consider replacing `175` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:154:38: PLR2004 Magic value used in comparison, consider replacing `55` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:176:47: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:177:42: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:181:56: PLR2004 Magic value used in comparison, consider replacing `22` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:182:70: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:186:43: PLR2004 Magic value used in comparison, consider replacing `22` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:187:48: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:188:42: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py:195:48: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase3_inventory.py:19:69: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase3_inventory.py:38:69: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase3_inventory.py:71:54: PLR2004 Magic value used in comparison, consider replacing `15.0` with a constant variable
/home/johnro/vox-magistri-be/tests/test_models_phase3_inventory.py:75:32: PLR2004 Magic value used in comparison, consider replacing `17` with a constant variable
/home/johnro/vox-magistri-be/tests/test_monster_lookup.py:69:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_monster_render.py:241:25: PLR2004 Magic value used in comparison, consider replacing `5000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:82:64: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:84:71: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:99:71: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:184:71: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:213:74: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:274:71: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_workflow.py:117:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_workflow.py:137:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_workflow.py:161:67: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_mutation_workflow.py:229:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_narrate_last_turn.py:205:36: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_narrate_last_turn.py:265:36: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_narrative_only_prompt.py:19:5: PLR0913 Too many arguments in function definition (6 > 5)
/home/johnro/vox-magistri-be/tests/test_narrative_only_prompt.py:230:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ollama_embeddings.py:16:12: PLR2004 Magic value used in comparison, consider replacing `768` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ollama_streaming.py:30:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_open5e_attribution.py:88:35: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_open5e_attribution.py:97:47: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_open5e_attribution.py:248:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_open5e_attribution.py:268:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_openapi_snapshot.py:68:40: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_patterns.py:173:5: C901 `test_pat_arch_028_prompt_assembly_ratchet_covers_all_production_python` is too complex (13 > 10)
/home/johnro/vox-magistri-be/tests/test_patterns.py:173:5: PLR0912 Too many branches (13 > 12)
/home/johnro/vox-magistri-be/tests/test_patterns.py:530:5: C901 `test_spec_0052_ollama_transport_has_one_async_pool` is too complex (11 > 10)
/home/johnro/vox-magistri-be/tests/test_patterns.py:795:31: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_patterns.py:953:67: PLR2004 Magic value used in comparison, consider replacing `1400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_patterns.py:955:78: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_patterns.py:956:83: PLR2004 Magic value used in comparison, consider replacing `800` with a constant variable
/home/johnro/vox-magistri-be/tests/test_patterns.py:958:87: PLR2004 Magic value used in comparison, consider replacing `350` with a constant variable
/home/johnro/vox-magistri-be/tests/test_patterns.py:960:90: PLR2004 Magic value used in comparison, consider replacing `250` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_builders.py:147:27: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_builders.py:203:43: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_builders.py:413:28: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_canonical_package.py:501:44: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py:265:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py:274:27: PLR1704 Redefining argument with the local name `content`
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py:336:36: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py:489:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_recap_builder.py:4:5: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/tests/test_recap_playtest.py:31:27: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_recap_playtest.py:36:55: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_recap_settings.py:13:48: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_recap_settings.py:22:49: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_recap_settings.py:23:55: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_budget.py:153:34: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_budget.py:217:21: PLR1714 Consider merging multiple comparisons: `LEGACY_INGEST_NAME in (alias.name, alias.asname)`. Use a `set` if the elements are hashable.
/home/johnro/vox-magistri-be/tests/test_reference_budget.py:399:45: PLR2004 Magic value used in comparison, consider replacing `768` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_loader.py:84:43: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py:37:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py:57:76: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py:65:36: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py:74:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py:98:36: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py:121:36: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:33:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:36:36: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:47:61: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:48:60: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:52:75: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:60:32: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_route.py:69:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_species_ingest.py:56:28: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_species_ingest.py:83:30: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_species_ingest.py:84:28: PLR2004 Magic value used in comparison, consider replacing `49` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_species_ingest.py:85:28: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_species_loader.py:49:28: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_weapons_route.py:63:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_weapons_route.py:73:61: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_weapons_route.py:74:60: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_weapons_route.py:82:32: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_wiring.py:20:57: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
/home/johnro/vox-magistri-be/tests/test_reference_wiring.py:29:57: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:76:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:133:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:152:42: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:156:58: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:160:44: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:187:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repo_helpers.py:258:32: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repo_helpers.py:259:33: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repo_helpers.py:269:33: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repo_helpers.py:324:43: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repo_helpers.py:621:44: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_db.py:130:68: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:204:68: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:216:65: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:217:68: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:218:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:226:68: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:227:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:246:68: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:247:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py:296:48: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_turns_world.py:190:70: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_turns_world.py:191:54: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_turns_world.py:204:64: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_turns_world.py:205:48: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_repos_turns_world.py:293:70: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_domain_boundaries.py:57:44: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_domain_boundaries.py:136:46: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_domain_boundaries.py:318:33: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_domain_boundaries.py:886:54: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_sqlite_turn_characterization.py:343:32: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_sqlite_turn_characterization.py:360:64: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_sqlite_turn_characterization.py:371:40: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_sqlite_turn_characterization.py:547:42: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_req0079_sqlite_turn_characterization.py:552:64: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rest_streaming.py:51:43: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rest_streaming.py:56:44: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rest_streaming.py:99:44: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:34:43: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:40:39: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:44:39: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:48:39: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:68:28: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:69:29: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:76:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:77:29: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:85:39: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:92:56: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:128:51: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:131:51: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:134:44: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:135:39: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:138:39: PLR2004 Magic value used in comparison, consider replacing `1020` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:141:25: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:143:39: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:152:12: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:152:44: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:164:29: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:168:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:176:29: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:186:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll.py:197:39: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:78:39: PLR2004 Magic value used in comparison, consider replacing `17` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:85:39: PLR2004 Magic value used in comparison, consider replacing `16` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:89:39: PLR2004 Magic value used in comparison, consider replacing `17` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:96:39: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:100:39: PLR2004 Magic value used in comparison, consider replacing `11` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:107:39: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:116:39: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:140:39: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_roll_character.py:192:68: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_dataset.py:33:41: PLR2004 Magic value used in comparison, consider replacing `768` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_playtest.py:14:38: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_playtest.py:15:38: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_proficiencies.py:29:65: PLR2004 Magic value used in comparison, consider replacing `2.0` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_selection.py:98:27: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_settings.py:15:21: PLR2004 Magic value used in comparison, consider replacing `6000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_settings.py:29:53: PLR2004 Magic value used in comparison, consider replacing `6000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_settings.py:30:59: PLR2004 Magic value used in comparison, consider replacing `6000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_skills.py:41:53: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_skills.py:43:50: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_tool.py:141:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_tool.py:180:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_tool.py:220:29: PLR2004 Magic value used in comparison, consider replacing `120` with a constant variable
/home/johnro/vox-magistri-be/tests/test_rules_tool.py:394:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_api.py:78:40: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_api.py:87:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_api.py:126:36: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_api.py:156:67: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_api.py:160:85: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_api.py:168:65: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:65:51: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:66:64: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:89:65: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:133:93: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:154:51: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:194:69: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:277:76: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_messages.py:33:36: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_messages.py:95:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:15:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:26:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:41:33: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:42:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:48:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:62:31: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:64:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:65:34: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:78:36: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:82:39: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:96:40: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:107:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_session_rest.py:114:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:72:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:268:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:292:38: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:537:38: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
/home/johnro/vox-magistri-be/tests/test_spellcasting_model.py:16:30: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_spellcasting_model.py:59:38: PLR2004 Magic value used in comparison, consider replacing `16` with a constant variable
/home/johnro/vox-magistri-be/tests/test_spellcasting_model.py:60:43: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sqlite_store.py:203:59: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sqlite_store.py:205:83: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sqlite_store.py:370:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sqlite_store.py:414:25: PLR2004 Magic value used in comparison, consider replacing `80` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sqlite_store.py:415:36: PLR2004 Magic value used in comparison, consider replacing `80` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:169:16: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:169:32: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:213:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:219:29: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:235:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:261:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:294:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:310:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:372:34: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:398:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:408:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:412:29: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:421:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:433:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:438:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:450:34: PLR2004 Magic value used in comparison, consider replacing `99` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:471:28: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:472:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:485:28: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:487:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:503:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:517:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:532:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:572:57: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:575:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:580:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:602:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:621:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:635:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:654:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:655:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:677:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:710:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:746:38: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_store_migration.py:754:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sync_open5e.py:145:51: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sync_open5e.py:168:67: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sync_open5e.py:181:37: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_sync_open5e.py:261:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:205:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:267:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:271:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:317:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:326:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:344:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:359:32: PLR2004 Magic value used in comparison, consider replacing `502` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:374:32: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:412:32: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:432:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:599:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:649:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_calling.py:674:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_descriptions.py:33:36: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_descriptions.py:89:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_tool_descriptions.py:101:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:46:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:50:33: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:54:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:81:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:93:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:114:41: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:117:42: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:130:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:139:34: PLR2004 Magic value used in comparison, consider replacing `502` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:148:33: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:149:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:187:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:200:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:317:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:362:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:371:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:381:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:389:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:500:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:515:33: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:516:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:533:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:541:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:582:33: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:594:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:602:35: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:627:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:639:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:696:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_api.py:728:36: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_commit_workflow.py:90:9: PLR0913 Too many arguments in function definition (8 > 5)
/home/johnro/vox-magistri-be/tests/test_turn_draft_contract.py:166:35: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_draft_service.py:53:32: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_draft_service.py:61:42: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_draft_service.py:122:51: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_interview.py:15:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_plan_guide.py:168:38: PLR2004 Magic value used in comparison, consider replacing `4000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_plan_guide.py:169:44: PLR2004 Magic value used in comparison, consider replacing `2000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_store.py:60:39: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_store.py:200:71: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_store.py:281:71: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
/home/johnro/vox-magistri-be/tests/test_turn_workflow.py:197:21: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_websocket.py:6:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:22:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:28:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:43:36: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:92:36: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:95:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:111:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:112:44: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:124:81: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:132:31: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:136:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:140:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:151:37: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:154:88: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:155:86: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:156:80: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:157:95: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:160:35: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:161:57: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:170:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:217:98: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:219:81: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:231:36: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_api.py:235:36: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:65:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:71:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:87:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:116:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:128:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:138:32: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_detection_worker.py:250:46: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_injection.py:240:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mentions.py:60:34: PLR2004 Magic value used in comparison, consider replacing `160` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mentions.py:71:40: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mentions.py:129:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mentions.py:175:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mentions.py:199:28: PLR2004 Magic value used in comparison, consider replacing `160` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mentions.py:238:38: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mining.py:51:37: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_mining.py:174:32: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_prompt.py:14:5: PLR0913 Too many arguments in function definition (7 > 5)
/home/johnro/vox-magistri-be/tests/test_world_vocab.py:24:51: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_vocab.py:37:49: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_vocab.py:43:57: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_vocab.py:49:52: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_world_vocab.py:50:58: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ws_session.py:24:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ws_session.py:73:27: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ws_session.py:97:36: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ws_session.py:127:53: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ws_session.py:168:30: PLR2004 Magic value used in comparison, consider replacing `1008` with a constant variable
/home/johnro/vox-magistri-be/tests/test_ws_session.py:520:9: PLR1711 [*] Useless `return` statement at end of function
/home/johnro/vox-magistri-be/tests/test_ws_session.py:746:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
Found 801 errors.
[*] 6 fixable with the `--fix` option (1 hidden fix can be enabled with the `--unsafe-fixes` option).
Classification: analyzer-complete
```

## Radon complexity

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
    F 86:0 _fallback_outcome - C (18)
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
    M 167:4 Character.from_portable_document - C (12)
/home/johnro/vox-magistri-be/app/api/v1/turn.py
    F 96:0 _open_session_locked - D (22)
    F 212:0 turn_workflow - C (12)
/home/johnro/vox-magistri-be/app/api/v1/ws.py
    F 155:0 _await_reply - D (24)
    F 268:0 ws_session - D (22)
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
/home/johnro/vox-magistri-be/scripts/backlog.py
    F 265:0 main - C (11)
/home/johnro/vox-magistri-be/scripts/ingestion/weapons.py
    F 62:0 build_records - C (16)
/home/johnro/vox-magistri-be/scripts/ingestion/rules_conditions.py
    F 78:0 build_records - C (17)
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
/home/johnro/vox-magistri-be/tests/test_message_snapshot.py
    F 5:0 test_commit_receipt_and_final_intent_share_one_message_snapshot - C (11)
/home/johnro/vox-magistri-be/tests/test_encounter_api.py
    F 116:0 test_delete_existing_and_final_encounter_participants - C (14)
/home/johnro/vox-magistri-be/tests/test_adjudication_pipeline.py
    F 197:0 test_adjudication_prompt_caps_both_state_views_and_never_serializes_non_finite - C (11)
/home/johnro/vox-magistri-be/tests/test_recap_playtest.py
    F 10:0 test_recap_playtest_record_has_required_measurements - C (11)
/home/johnro/vox-magistri-be/tests/test_campaign_prompt_api.py
    F 31:0 test_prompt_suggestion_returns_output_and_performs_no_writes - C (11)
/home/johnro/vox-magistri-be/tests/test_action_economy_audit_characterization.py
    F 73:0 test_action_economy_complexity_characterization - C (17)
/home/johnro/vox-magistri-be/tests/test_inference_workflows.py
    F 83:0 test_every_attempt_uses_common_redacted_trace_shape - C (14)
    F 112:0 test_single_active_fifo_and_only_three_waiting - C (13)
/home/johnro/vox-magistri-be/tests/test_mutation_store.py
    F 73:0 test_mutation_state_and_audit_commit_one_transaction_and_return_copies - C (13)
/home/johnro/vox-magistri-be/tests/test_world_mentions.py
    F 125:0 test_single_word_rules - C (12)
    F 164:0 test_cap_rank_and_kind - C (11)
    F 184:0 test_snippet_and_purity - C (11)
/home/johnro/vox-magistri-be/tests/test_encounter_tool.py
    F 119:0 test_encounter_declaration_has_exact_nine_field_structural_parity - C (13)
    F 317:0 test_catalog_consumer_has_no_generic_recursive_fallback - C (12)
/home/johnro/vox-magistri-be/tests/test_campaign_explorer.py
    F 140:0 test_wp4_accessibility_and_status_contract - C (16)
    F 58:0 test_campaign_explorer_notes_and_reference_contract - C (11)
/home/johnro/vox-magistri-be/tests/test_inference_architecture.py
    F 66:0 test_public_submission_boundary_and_closed_registry_are_structural - D (27)
    F 254:0 test_model_and_workflow_ownership_is_exclusive_across_production_modules - C (18)
    F 131:0 test_reply_insert_or_revision_and_source_completion_share_one_transaction - C (17)
    F 229:0 test_app_has_no_inference_workflow_checkpoint_resume_or_persistence_surfaces - C (11)
/home/johnro/vox-magistri-be/tests/test_action_economy_models.py
    F 22:0 test_participant_economy_covers_modes_and_never_goes_negative - C (16)
/home/johnro/vox-magistri-be/tests/test_ingest_rules.py
    F 129:0 test_build_records_rules_projection_verbatim_text_and_mappings - C (16)
/home/johnro/vox-magistri-be/tests/test_campaign_notes_api.py
    F 15:0 test_campaign_note_api_crud_and_openapi - C (13)
/home/johnro/vox-magistri-be/tests/test_turn_api.py
    F 321:0 test_opening_lock_map_has_single_race_aware_owner - C (16)
    F 121:0 test_opening_model_failure_is_502_and_retry_creates_one - C (13)
    F 16:0 test_opening_is_grounded_persisted_and_idempotent - C (12)
    F 64:0 test_opening_uses_exact_fresh_setup_entities_in_order - C (12)
/home/johnro/vox-magistri-be/tests/test_factory_lifespan.py
    F 57:0 test_factory_has_one_fastapi_lifespan_and_no_event_hooks - C (11)
/home/johnro/vox-magistri-be/tests/test_prompt_canonical_package.py
    F 333:0 test_adjudication_serialization_is_cycle_depth_finite_and_address_safe - D (23)
/home/johnro/vox-magistri-be/tests/test_local_auth_boundaries.py
    F 107:0 test_named_http_routes_reject_before_collaborator_use_and_keep_valid_behavior - C (15)
/home/johnro/vox-magistri-be/tests/test_reference_budget.py
    F 204:0 test_bnd_02_no_legacy_alias_or_runtime_coupling_remains - D (24)
    F 319:0 test_dom_04_creature_domain_is_owned_by_creatures_module - C (19)
    F 266:0 test_dom_02_open5e_defines_only_cli_and_dispatch_helpers - C (13)
    F 405:0 test_bytes_01_support_file_regeneration_matches_checked_in_bytes - C (12)
/home/johnro/vox-magistri-be/tests/test_backlog_schema.py
    F 93:0 test_backlog_items_match_schema - C (16)
/home/johnro/vox-magistri-be/tests/test_action_economy_compat_cutover.py
    F 145:0 test_wp5_fixtures_use_explicit_canonical_nested_json - E (33)
/home/johnro/vox-magistri-be/tests/test_sync_open5e.py
    F 122:0 test_t03_manifest_has_one_record_per_file - C (11)
    F 200:0 test_t07_writes_stay_under_output_dir - C (11)
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py
    F 198:0 test_narrate_includes_only_older_recap_with_counts_only_log - C (12)
/home/johnro/vox-magistri-be/tests/test_repos_db.py
    F 35:0 test_database_recovery_is_count_only_and_idempotent - C (12)
    F 62:0 test_database_uses_one_connection_and_lock_across_repositories_and_facade - C (11)
/home/johnro/vox-magistri-be/tests/test_message_kind.py
    F 81:0 test_slash_and_chat_rows_and_replies_carry_kind - C (15)
/home/johnro/vox-magistri-be/tests/test_intel_snapshot.py
    F 14:0 test_snapshot_reflects_rest_messages - C (14)
/home/johnro/vox-magistri-be/tests/test_adjudication_cleanup.py
    F 20:0 test_placeholder_system_models_directory_is_absent - C (12)
/home/johnro/vox-magistri-be/tests/test_messages_helper.py
    F 26:0 test_submit_creates_user_message_and_enqueues - C (12)
/home/johnro/vox-magistri-be/tests/test_encounter_service.py
    F 209:0 test_start_and_add_share_linked_and_default_npc_normalization - C (18)
    F 183:0 test_service_removal_persists_remaining_and_clears_final - C (12)
/home/johnro/vox-magistri-be/tests/test_narrate_last_turn.py
    F 162:0 test_last_turn_success_preserves_authoritative_state_without_mutation - C (13)
/home/johnro/vox-magistri-be/tests/test_world_store.py
    F 35:0 test_create_get_roundtrip - C (14)
    F 70:0 test_update_partial - C (11)
    F 134:0 test_entity_evidence_round_trip - C (11)
/home/johnro/vox-magistri-be/tests/test_rules_tool.py
    F 276:0 test_logs_counts_only - C (19)
    F 339:0 test_rules_registered_steps_retry_once_and_share_redacted_trace - C (19)
/home/johnro/vox-magistri-be/tests/test_cleanup_surfaces.py
    F 202:0 test_workflow_and_draft_have_separate_direct_registry_owners - D (25)
    F 313:0 test_store_delegation_inventory_keeps_only_proven_compatibility_surface - D (24)
    F 168:0 test_removed_aliases_are_not_reexported_and_canonical_names_remain - C (18)
    F 242:0 test_turn_workflow_is_commit_only_with_atomic_collaborators - C (16)
    F 275:0 test_turn_route_resolves_draft_and_commit_owners_without_capability_probe - C (16)
    F 356:0 test_proven_aliases_are_removed_without_removing_typing_constructs - C (15)
    F 448:0 test_mutation_workflow_keeps_one_failure_protocol - C (13)
    F 152:0 test_proven_local_runtime_aliases_have_no_internal_identifier_uses - C (12)
    F 432:0 test_s110_surface_has_no_silent_exception_swallow - C (12)
/home/johnro/vox-magistri-be/tests/test_models_phase1_foundation.py
    F 39:0 test_canonical_character_model_ownership_surfaces_are_structurally_stable - C (15)
    F 162:0 test_character_and_party_storage_roundtrip - C (13)
/home/johnro/vox-magistri-be/tests/test_sqlite_store.py
    F 421:0 test_restart_marks_interrupted_messages_as_error - C (14)
    F 318:0 test_restart_round_trip_file - C (13)
    F 131:0 test_create_message_and_reads - C (12)
    F 379:0 test_store_is_usable_across_threads - C (11)
/home/johnro/vox-magistri-be/tests/test_code_habits_inventory.py
    F 223:0 test_t02_t04_consultant_candidate_counts - D (29)
    F 298:0 test_t04_alias_candidates_are_not_registries_or_typing_assignments - D (21)
    F 155:0 test_t13_candidate_rules_are_not_enabled_or_suppressed_without_approval - C (16)
/home/johnro/vox-magistri-be/tests/test_playboard_zones.py
    F 117:0 test_game_tools_retains_unique_combat_tracker_behavior - C (17)
    F 7:0 test_playboard_persistent_zone_contract - C (16)
    F 153:0 test_wp4_independent_rail_overflow_and_short_viewports - C (12)
/home/johnro/vox-magistri-be/tests/test_creature_model.py
    F 96:0 test_t7_required_keys_only_validates_with_defaults - C (18)
/home/johnro/vox-magistri-be/tests/test_action_economy_actor_resolution.py
    F 349:0 test_every_mechanics_path_resolves_the_participant_owner - C (16)
    F 430:0 test_unlinked_npc_commit_changes_only_exact_participant_profile - C (11)
/home/johnro/vox-magistri-be/tests/test_inference_audit_characterization.py
    F 119:0 test_inference_extraction_boundaries_keep_transport_and_helpers_pure - C (16)
    F 71:0 test_inference_queue_stream_completion_and_error_contract_is_stable - C (14)
/home/johnro/vox-magistri-be/tests/test_tool_calling.py
    F 139:0 test_client_context_cannot_override_server_keys - C (15)
/home/johnro/vox-magistri-be/tests/test_ws_session.py
    F 49:0 test_ws_user_message_is_stored_with_reply_semantics - C (17)
    F 102:0 test_ws_client_message_id_is_idempotent - C (11)
    F 594:0 test_ws_regenerate - C (11)
/home/johnro/vox-magistri-be/tests/test_campaign_npc_model.py
    F 29:0 test_campaign_npc_defaults_are_bounded_typed_and_independent - C (11)
/home/johnro/vox-magistri-be/tests/test_patterns.py
    F 1027:0 test_only_sqlite_database_owns_connection_lock_and_lifecycle - F (45)
    F 732:0 test_cleanup_collaborator_contract_is_explicit - E (39)
    F 173:0 test_pat_arch_028_prompt_assembly_ratchet_covers_all_production_python - E (34)
    F 276:0 test_pat_arch_028_prompt_facade_owns_final_chat_assembly - D (28)
    F 1109:0 test_pat_spec_001_action_economy_cutover_uses_exact_named_surfaces - D (27)
    F 802:0 test_cleanup_draft_service_is_not_a_workflow_dependency - D (26)
    F 116:0 test_pat_arch_028_prompt_builder_inventory_is_bounded - D (23)
    F 530:0 test_spec_0052_ollama_transport_has_one_async_pool - D (23)
    F 859:0 test_cleanup_plan_guide_contract_has_one_protocol_and_no_probes_or_aliases - D (23)
    F 692:0 test_cleanup_flexible_annotations_are_named_only - C (20)
    F 504:0 test_pat_arch_003_004_model_transport_is_service_owned - C (19)
    F 377:0 test_spec_0058_action_economy_package_owns_one_copy_of_each_surface - C (17)
    F 64:0 test_pat_code_001_no_stdlib_logging_or_print_in_app - C (15)
    F 891:0 test_cleanup_dead_and_inert_candidate_inventory_is_explicit - C (15)
    F 1218:0 test_spec_0060_wp4_uses_domain_owned_strict_boundary_models - C (14)
    F 488:0 test_pat_arch_004_tools_use_the_inference_service_boundary - C (12)
    F 583:0 test_pat_arch_008_migration_ladder_is_contiguous_and_additive - C (12)
    F 1011:0 test_repo_helpers_have_no_store_or_transaction_ownership - C (11)
/home/johnro/vox-magistri-be/tests/test_world_mining.py
    F 37:0 test_creates_pending_rows - D (22)
/home/johnro/vox-magistri-be/tests/test_attack_tool.py
    F 114:0 test_longsword_hit_rolls_attack_then_damage - C (15)
/home/johnro/vox-magistri-be/tests/test_world_api.py
    F 127:0 test_get_patch_delete - C (19)
    F 46:0 test_create - C (15)
    F 180:0 test_openapi_world_routes - C (13)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py
    F 428:0 test_worker_passes_server_context_to_tool - C (13)
    F 370:0 test_non_slash_messages_use_chat_path - C (12)
    F 525:0 test_ws_slash_roll_creates_tool_reply - C (11)
/home/johnro/vox-magistri-be/tests/test_repo_helpers.py
    F 515:0 test_committed_turn_bundle_defaults_explicit_values_and_isolated_effects - C (17)
    F 487:0 test_sql_query_construction_matches_optional_filters_and_parameter_order - C (13)
    F 234:0 test_validated_draft_identity_and_draft_update_boundaries - C (12)
    F 433:0 test_update_preparation_merges_metadata_and_preserves_supplied_fields - C (12)
    F 311:0 test_character_encounter_and_economy_preparation_and_rejections - C (11)
/home/johnro/vox-magistri-be/tests/test_combat_mutation.py
    F 71:0 test_missing_inactive_stale_and_wrong_link_fail_without_writes - C (13)
/home/johnro/vox-magistri-be/tests/test_character_persistence_integration.py
    F 50:0 test_canonical_character_survives_api_mutation_and_file_reopen - C (16)
    F 165:0 test_runtime_sql_never_uses_legacy_session_character_as_authority - C (16)
/home/johnro/vox-magistri-be/tests/test_open5e_attribution.py
    F 77:0 test_t21_attribution_has_one_section_per_used_document - C (12)
/home/johnro/vox-magistri-be/tests/test_rules_prompt.py
    F 68:0 test_pure_verbatim_and_normalized_inputs - C (11)
/home/johnro/vox-magistri-be/tests/test_repos_sessions_messages.py
    F 77:0 test_direct_session_and_message_crud_match_store_contract - D (30)
    F 187:0 test_direct_session_state_mutation_and_audit_are_atomic_and_isolated - C (13)
/home/johnro/vox-magistri-be/tests/test_monster_tool.py
    F 144:0 test_logs_counts_and_ids_only - C (20)
/home/johnro/vox-magistri-be/tests/test_store_migration.py
    F 557:0 test_v1_to_v4_files_upgrade - C (11)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py
    F 300:0 test_plain_chat_rest_sse_proves_trace_then_committed_terminal - D (21)
    F 171:0 test_error_status_and_meta_written_in_one_call - C (14)
    F 135:0 test_worker_commit_writes_reply_and_source_completed_once - C (12)
    F 210:0 test_append_reply_adds_completed_assistant_message - C (12)
    F 259:0 test_plain_chat_rest_path_uses_workflow_once_and_publishes_live_traces - C (11)
/home/johnro/vox-magistri-be/tests/test_turn_store.py
    F 79:0 test_commit_turn_is_atomic_idempotent_and_returns_copies - D (30)
/home/johnro/vox-magistri-be/tests/test_turn_audit_characterization.py
    F 122:0 test_turn_draft_start_record_preview_commit_replay_and_persistence_are_stable - C (13)
/home/johnro/vox-magistri-be/tests/test_backlog_cli.py
    F 130:0 test_existing_read_task_and_followup_commands_remain_compatible - C (17)
    F 32:0 test_add_creates_item_and_log_row - C (13)
    F 216:0 test_sync_writes_full_log_and_check_never_writes - C (11)
/home/johnro/vox-magistri-be/tests/test_pydantic_v2_surfaces.py
    F 23:0 test_t31_target_files_use_only_pydantic_v2_syntax - C (11)
/home/johnro/vox-magistri-be/tests/test_adjudication_contracts.py
    F 73:0 test_state_assembly_is_complete_copied_and_deterministic - C (14)
/home/johnro/vox-magistri-be/tests/test_reference_classes_route.py
    F 34:0 test_classes_route_returns_typed_catalog_facts_provenance_and_parent_links - C (15)
/home/johnro/vox-magistri-be/tests/test_roll.py
    F 155:0 test_run_returns_structured_text_and_meta - C (20)
/home/johnro/vox-magistri-be/tests/test_turn_draft_contract.py
    F 68:0 test_shared_steps_keep_workflow_metadata_but_economy_serialization_is_mechanics_only - C (13)
/home/johnro/vox-magistri-be/tests/test_repos_turns_world.py
    F 122:0 test_direct_turn_lifecycle_commit_replay_and_display_are_isolated - C (19)
    F 305:0 test_direct_world_entity_and_note_scope_roundtrip_and_copy_isolation - C (14)
/home/johnro/vox-magistri-be/tests/test_turn_commit_workflow.py
    F 215:0 test_commit_draft_prepares_then_submits_one_store_commit - C (11)
/home/johnro/vox-magistri-be/tests/test_world_detection_worker.py
    F 124:0 test_narrate_reply_creates_pending_candidates - C (18)
    F 179:0 test_skipped_cases - C (12)
/home/johnro/vox-magistri-be/tests/test_ingest_classes.py
    F 121:0 test_class_ingest_is_deterministic_allowlisted_and_fact_only - C (11)
/home/johnro/vox-magistri-be/tests/test_req0079_sqlite_turn_characterization.py
    F 309:0 test_file_backed_commit_persists_exact_current_rows_and_receipt_resolution - D (28)
/home/johnro/vox-magistri-be/tests/test_campaign_model.py
    F 10:0 test_campaign_defaults_are_typed_bounded_and_independent - C (15)
/home/johnro/vox-magistri-be/tests/test_world_injection.py
    F 222:0 test_log_counts_only - C (14)

219 blocks (classes, functions, methods) analyzed.
Average complexity: C (16.17808219178082)
Classification: analyzer-complete
```

## Vulture dead code

```text
/home/johnro/vox-magistri-be/app/services/turn/turn_draft_service.py:200: unused variable 'collaborator' (100% confidence)
/home/johnro/vox-magistri-be/tests/conftest.py:29: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_canon_prompt.py:26: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_character_dice_dispatch.py:56: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_character_wiring.py:55: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:45: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:59: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:70: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:81: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:97: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:113: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:136: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:155: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:172: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:197: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_inference_reply.py:240: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_message_corrections_api.py:221: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_message_kind.py:30: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_mutation_store.py:165: unused variable 'traceback' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_narrative_only_prompt.py:134: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py:36: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_prompt_pipeline.py:461: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:31: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:121: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_regenerate_worker.py:135: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_session_character_store.py:223: unused variable 'traceback' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:56: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:94: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:111: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:138: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:179: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:209: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:253: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:401: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_slash_dispatch.py:590: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_sync_open5e.py:217: unused variable 'block_sockets' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_turn_store.py:246: unused variable 'traceback' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_turn_store.py:388: unused variable 'traceback' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_world_detection_api.py:45: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_world_detection_worker.py:78: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_world_detection_worker.py:267: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_world_injection.py:58: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_ws_session.py:105: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_ws_session.py:133: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_ws_session.py:259: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_ws_session.py:598: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_ws_session.py:679: unused variable 'kw' (100% confidence)
/home/johnro/vox-magistri-be/tests/test_ws_session.py:720: unused variable 'kw' (100% confidence)
Classification: analyzer-complete
```

## Biome frontend diagnostics

```text
src/components/shared/lib/manualWorldPin.ts:45:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    43 │ }
    44 │ 
  > 45 │ function boundedNotes(narration: string, selection: string): string {
       │          ^^^^^^^^^^^^
    46 │   const ranges = sentenceRanges(narration)
    47 │   const selectionIndex = narration.indexOf(selection)
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

src/components/shared/lib/character.ts:272:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 28 detected (max: 15).
  
    270 │   isObject(value) && hasString(value, 'updated_at')
    271 │ 
  > 272 │ export function isCharacter(value: unknown): value is Character {
        │                 ^^^^^^^^^^^
    273 │   if (!isObject(value) || !hasString(value, 'updated_at') || !hasString(value, 'id')) return false
    274 │   if (
  
  i Please refactor this function to reduce its complexity score from 28 to the max allowed complexity 15.
  

src/features/admin-card/AdminCard.tsx:80:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 67 detected (max: 15).
  
    79 │ /** One collapsible card per admin command: header = command, body = reply (ADR-0015). */
  > 80 │ export function AdminCard({ command, reply, onToggleCanon, commitResult = null }: AdminCardProps) {
       │                 ^^^^^^^^^
    81 │   const [collapsed, setCollapsed] = useState(false)
    82 │   const primary = command ?? reply
  
  i Please refactor this function to reduce its complexity score from 67 to the max allowed complexity 15.
  

src/features/campaign-browser/CampaignExplorer.tsx:28:4 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 23 detected (max: 15).
  
    26 │   onEntitySelect,
    27 │   onCombatOpen,
  > 28 │ }) => {
       │    ^^^
    29 │   const [searchQuery, setSearchQuery] = useState("");
    30 │   const [includeRejected, setIncludeRejected] = useState(false);
  
  i Please refactor this function to reduce its complexity score from 23 to the max allowed complexity 15.
  

src/features/campaign-browser/CampaignExplorer.tsx:79:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook does not specify all of its dependencies: reloadNotes
  
    77 │   };
    78 │ 
  > 79 │   useEffect(() => {
       │   ^^^^^^^^^
    80 │     setNotes([]);
    81 │     setSelectedNoteId(null);
  
  i This dependency is not specified in the hook dependency list.
  
    82 │     setCreatingNote(false);
    83 │     setReferenceCatalog(null);
  > 84 │     reloadNotes();
       │     ^^^^^^^^^^^
    85 │   }, [sessionId]);
    86 │ 
  

src/features/campaign-browser/CampaignExplorer.tsx:79:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: sessionId
  
    77 │   };
    78 │ 
  > 79 │   useEffect(() => {
       │   ^^^^^^^^^
    80 │     setNotes([]);
    81 │     setSelectedNoteId(null);
  
  i This dependency can be removed from the list.
  
    83 │     setReferenceCatalog(null);
    84 │     reloadNotes();
  > 85 │   }, [sessionId]);
       │       ^^^^^^^^^
    86 │ 
    87 │   const nodes = useMemo(
  

src/features/campaign-browser/NewCampaignModal.tsx:90:35 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    88 │   }
    89 │ 
  > 90 │   const handleGenerate = async () => {
       │                                   ^^^
    91 │     if (generating || starting || locked) return
    92 │     const brief = prompt
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

src/features/campaign-browser/NewCampaignModal.tsx:114:48 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    112 │   }
    113 │ 
  > 114 │   const handleStart = async (event: FormEvent) => {
        │                                                ^^^
    115 │     event.preventDefault()
    116 │     if (starting || generating || !prompt.trim()) {
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

src/features/campaign-browser/NewCampaignModal.tsx:19:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    17 │ const SELECTION_MAX = 12
    18 │ 
  > 19 │ export function NewCampaignModal({
       │                 ^^^^^^^^^^^^^^^^
    20 │   open,
    21 │   character,
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

src/features/campaign-browser/NewCampaignModal.tsx:59:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: onClose
  
    57 │   }, [open])
    58 │ 
  > 59 │   useEffect(() => {
       │   ^^^^^^^^^
    60 │     if (!open) return
    61 │     const handleKeyDown = (event: KeyboardEvent) => {
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    64 │     document.addEventListener('keydown', handleKeyDown)
    65 │     return () => document.removeEventListener('keydown', handleKeyDown)
  > 66 │   }, [open, onClose])
       │             ^^^^^^^
    67 │ 
    68 │   if (!open) return null
  

src/styles/modules/SpeciesBrowserModal.module.css:7:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    5 │    ========================================================================== */
    6 │ 
  > 7 │ :global(.species-toolbar) {
      │  ^^^^^^
    8 │   display: grid;
    9 │   gap: var(--gap-control);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:12:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    10 │ }
    11 │ 
  > 12 │ :global(.species-filters) {
       │  ^^^^^^
    13 │   display: flex;
    14 │   flex-wrap: wrap;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:18:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    16 │ }
    17 │ 
  > 18 │ :global(.species-filter-count) {
       │  ^^^^^^
    19 │   margin-left: var(--gap-tight);
    20 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:22:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    20 │ }
    21 │ 
  > 22 │ :global(.species-scroll) {
       │  ^^^^^^
    23 │   display: grid;
    24 │   align-content: start;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:28:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    26 │ }
    27 │ 
  > 28 │ :global(.species-group) {
       │  ^^^^^^
    29 │   display: grid;
    30 │   gap: var(--gap-control);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:33:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    31 │ }
    32 │ 
  > 33 │ :global(.species-cards) {
       │  ^^^^^^
    34 │   list-style: none;
    35 │   margin: 0;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:42:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    40 │ }
    41 │ 
  > 42 │ :global(.species-card) {
       │  ^^^^^^
    43 │   height: 100%;
    44 │   display: grid;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:53:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    51 │ }
    52 │ 
  > 53 │ :global(.species-card-head) {
       │  ^^^^^^
    54 │   display: flex;
    55 │   flex-wrap: wrap;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:60:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    58 │ }
    59 │ 
  > 60 │ :global(.species-card-name) {
       │  ^^^^^^
    61 │   margin: 0 auto 0 0;
    62 │   font-family: var(--font-heading);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:70:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    68 │ }
    69 │ 
  > 70 │ :global(.third-party) {
       │  ^^^^^^
    71 │   color: var(--accent-arcane);
    72 │   border-color: var(--arcane-border);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:75:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    73 │ }
    74 │ 
  > 75 │ :global(.species-meta) {
       │  ^^^^^^
    76 │   margin: 0;
    77 │   font-family: var(--font-data);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:83:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    81 │ }
    82 │ 
  > 83 │ :global(.species-card-desc) {
       │  ^^^^^^
    84 │   margin: 0;
    85 │   font-family: var(--font-narrative);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:91:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    89 │ }
    90 │ 
  > 91 │ :global(.species-card-impl) {
       │  ^^^^^^
    92 │   margin: 0;
    93 │   font-family: var(--font-ui);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:99:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
     97 │ }
     98 │ 
   > 99 │ :global(.species-card-impl) > span {
        │  ^^^^^^
    100 │   margin-right: var(--gap-tight);
    101 │   font-family: var(--font-heading);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:108:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    106 │ }
    107 │ 
  > 108 │ :global(.species-card-actions) {
        │  ^^^^^^
    109 │   display: flex;
    110 │   justify-content: flex-end;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:115:4 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    114 │ @media (max-width: 640px) {
  > 115 │   :global(.species-cards) {
        │    ^^^^^^
    116 │     grid-template-columns: minmax(0, 1fr);
    117 │   }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:119:4 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    117 │   }
    118 │ 
  > 119 │   :global(.species-card-actions) :is(button, :global(.button)) {
        │    ^^^^^^
    120 │     width: 100%;
    121 │   }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/SpeciesBrowserModal.module.css:119:47 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    117 │   }
    118 │ 
  > 119 │   :global(.species-card-actions) :is(button, :global(.button)) {
        │                                               ^^^^^^
    120 │     width: 100%;
    121 │   }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/character-builder/wizard/ConsequenceSelector.tsx:24:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 22 detected (max: 15).
  
    22 │   | { kind: 'no-parent' }
    23 │ 
  > 24 │ export function ConsequenceSelector({
       │                 ^^^^^^^^^^^^^^^^^^^
    25 │   label,
    26 │   selectedId,
  
  i Please refactor this function to reduce its complexity score from 22 to the max allowed complexity 15.
  

src/features/character-builder/wizard/ConsequenceSelector.tsx:41:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: attempt
  
    39 │   )
    40 │ 
  > 41 │   useEffect(() => {
       │   ^^^^^^^^^
    42 │     if (filter === 'subclasses' && !parentId) {
    43 │       setState({ kind: 'no-parent' })
  
  i This dependency can be removed from the list.
  
    74 │       active = false
    75 │     }
  > 76 │   }, [attempt, filter, load, parentId])
       │       ^^^^^^^
    77 │ 
    78 │   const catalogOptions = state.kind === 'success' || state.kind === 'loading' || state.kind === 'error'
  

src/features/character-builder/wizard/CharacterWizard.tsx:68:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    66 │ ])
    67 │ 
  > 68 │ function validationErrors(character: Character): string[] {
       │          ^^^^^^^^^^^^^^^^
    69 │   const errors: string[] = []
    70 │   const required = (path: string, value: string, max?: number) => {
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

src/features/character-builder/wizard/CharacterWizard.tsx:331:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: stepIndex
  
    329 │   const headingRef = useRef<HTMLHeadingElement>(null)
    330 │ 
  > 331 │   useEffect(() => {
        │   ^^^^^^^^^
    332 │     headingRef.current?.focus()
    333 │   }, [stepIndex])
  
  i This dependency can be removed from the list.
  
    331 │   useEffect(() => {
    332 │     headingRef.current?.focus()
  > 333 │   }, [stepIndex])
        │       ^^^^^^^^^
    334 │ 
    335 │   useEffect(() => {
  

src/features/compendium-browser/ReferenceBrowser.tsx:13:4 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 19 detected (max: 15).
  
    11 │   catalog,
    12 │   onClose,
  > 13 │ }) => {
       │    ^^^
    14 │   const [rules, setRules] = useState<Rule[]>([]);
    15 │   const [creatures, setCreatures] = useState<Creature[]>([]);
  
  i Please refactor this function to reduce its complexity score from 19 to the max allowed complexity 15.
  

src/features/compendium-browser/ReferenceBrowser.tsx:37:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook does not specify all of its dependencies: reload
  
    35 │   };
    36 │ 
  > 37 │   useEffect(() => {
       │   ^^^^^^^^^
    38 │     setQuery("");
    39 │     reload();
  
  i This dependency is not specified in the hook dependency list.
  
    37 │   useEffect(() => {
    38 │     setQuery("");
  > 39 │     reload();
       │     ^^^^^^
    40 │   }, [catalog]);
    41 │ 
  

src/features/compendium-browser/ReferenceBrowser.tsx:37:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: catalog
  
    35 │   };
    36 │ 
  > 37 │   useEffect(() => {
       │   ^^^^^^^^^
    38 │     setQuery("");
    39 │     reload();
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    38 │     setQuery("");
    39 │     reload();
  > 40 │   }, [catalog]);
       │       ^^^^^^^
    41 │ 
    42 │   const entries = useMemo(() => {
  

src/styles/modules/ReceiptDiagnostic.module.css:6:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    4 │    ========================================================================== */
    5 │ 
  > 6 │ :global(.receipt-summary) {
      │  ^^^^^^
    7 │   display: grid;
    8 │   gap: var(--gap-tight);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/ReceiptDiagnostic.module.css:13:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    11 │ }
    12 │ 
  > 13 │ :global(.receipt-diagnostic) {
       │  ^^^^^^
    14 │   font-family: var(--font-ui);
    15 │   font-size: var(--text-size-ui);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/ReceiptDiagnostic.module.css:20:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    18 │ }
    19 │ 
  > 20 │ :global(.receipt-evidence) {
       │  ^^^^^^
    21 │   max-width: 100%;
    22 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/ReceiptDiagnostic.module.css:24:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    22 │ }
    23 │ 
  > 24 │ :global(.receipt-evidence) pre {
       │  ^^^^^^
    25 │   max-height: 18rem;
    26 │   max-width: 100%;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/ReceiptDiagnostic.module.css:24:28 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × expected `,` but instead found `pre`
  
    22 │ }
    23 │ 
  > 24 │ :global(.receipt-evidence) pre {
       │                            ^^^
    25 │   max-height: 18rem;
    26 │   max-width: 100%;
  
  i Remove pre
  

src/features/combat/CombatTracker.tsx:363:33 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    361 │               type="button"
    362 │               className="ghost"
  > 363 │               onClick={async () => {
        │                                 ^^^
    364 │                 setBusy(true);
    365 │                 try {
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

src/features/combat/CombatTracker.tsx:49:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: onActiveChange
  
    47 │   const [loadVersion, setLoadVersion] = useState(0);
    48 │ 
  > 49 │   useEffect(() => {
       │   ^^^^^^^^^
    50 │     if (!sessionId) {
    51 │       if (onActiveChange) onActiveChange(false);
  
  i This dependency is not specified in the hook dependency list.
  
    57 │     setEncounter(null);
    58 │     setSetup([]);
  > 59 │     if (onActiveChange) onActiveChange(false);
       │                         ^^^^^^^^^^^^^^
    60 │     void getEncounter(sessionId)
    61 │       .then((value) => {
  
  i This dependency is not specified in the hook dependency list.
  
    57 │     setEncounter(null);
    58 │     setSetup([]);
  > 59 │     if (onActiveChange) onActiveChange(false);
       │         ^^^^^^^^^^^^^^
    60 │     void getEncounter(sessionId)
    61 │       .then((value) => {
  
  i This dependency is not specified in the hook dependency list.
  
    49 │   useEffect(() => {
    50 │     if (!sessionId) {
  > 51 │       if (onActiveChange) onActiveChange(false);
       │                           ^^^^^^^^^^^^^^
    52 │       return;
    53 │     }
  
  i This dependency is not specified in the hook dependency list.
  
    49 │   useEffect(() => {
    50 │     if (!sessionId) {
  > 51 │       if (onActiveChange) onActiveChange(false);
       │           ^^^^^^^^^^^^^^
    52 │       return;
    53 │     }
  
  i This dependency is not specified in the hook dependency list.
  
    68 │         if (mounted) {
    69 │           setEncounter(null);
  > 70 │           if (onActiveChange) onActiveChange(false);
       │                               ^^^^^^^^^^^^^^
    71 │           setLoadError(
    72 │             error instanceof Error ? error.message : "Failed to load encounter",
  
  i This dependency is not specified in the hook dependency list.
  
    68 │         if (mounted) {
    69 │           setEncounter(null);
  > 70 │           if (onActiveChange) onActiveChange(false);
       │               ^^^^^^^^^^^^^^
    71 │           setLoadError(
    72 │             error instanceof Error ? error.message : "Failed to load encounter",
  

src/features/combat/CombatTracker.tsx:49:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: loadVersion
  
    47 │   const [loadVersion, setLoadVersion] = useState(0);
    48 │ 
  > 49 │   useEffect(() => {
       │   ^^^^^^^^^
    50 │     if (!sessionId) {
    51 │       if (onActiveChange) onActiveChange(false);
  
  i This dependency can be removed from the list.
  
    78 │       mounted = false;
    79 │     };
  > 80 │   }, [sessionId, loadVersion]);
       │                  ^^^^^^^^^^^
    81 │ 
    82 │   useEffect(() => {
  

src/styles/modules/NewCampaignModal.module.css:7:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    5 │    ========================================================================== */
    6 │ 
  > 7 │ :global(.new-campaign-character) {
      │  ^^^^^^
    8 │   margin: 0;
    9 │   font-family: var(--font-ui);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:15:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    13 │ }
    14 │ 
  > 15 │ :global(.new-campaign-character) strong {
       │  ^^^^^^
    16 │   font-weight: var(--font-weight-heading);
    17 │   color: var(--accent-hover);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:15:34 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × expected `,` but instead found `strong`
  
    13 │ }
    14 │ 
  > 15 │ :global(.new-campaign-character) strong {
       │                                  ^^^^^^
    16 │   font-weight: var(--font-weight-heading);
    17 │   color: var(--accent-hover);
  
  i Remove strong
  

src/styles/modules/NewCampaignModal.module.css:20:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    18 │ }
    19 │ 
  > 20 │ :global(.new-campaign-form) {
       │  ^^^^^^
    21 │   display: grid;
    22 │   gap: var(--gap-element);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:25:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    23 │ }
    24 │ 
  > 25 │ :global(.new-campaign-field),
       │  ^^^^^^
    26 │ :global(.new-campaign-entities) legend {
    27 │   font-family: var(--font-ui);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:26:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    25 │ :global(.new-campaign-field),
  > 26 │ :global(.new-campaign-entities) legend {
       │  ^^^^^^
    27 │   font-family: var(--font-ui);
    28 │   font-size: var(--text-size-ui);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:26:33 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × expected `,` but instead found `legend`
  
    25 │ :global(.new-campaign-field),
  > 26 │ :global(.new-campaign-entities) legend {
       │                                 ^^^^^^
    27 │   font-family: var(--font-ui);
    28 │   font-size: var(--text-size-ui);
  
  i Remove legend
  

src/styles/modules/NewCampaignModal.module.css:34:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    32 │ }
    33 │ 
  > 34 │ :global(.new-campaign-entities) legend {
       │  ^^^^^^
    35 │   padding: 0 var(--gap-tight);
    36 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:34:33 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × expected `,` but instead found `legend`
  
    32 │ }
    33 │ 
  > 34 │ :global(.new-campaign-entities) legend {
       │                                 ^^^^^^
    35 │   padding: 0 var(--gap-tight);
    36 │ }
  
  i Remove legend
  

src/styles/modules/NewCampaignModal.module.css:38:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    36 │ }
    37 │ 
  > 38 │ :global(.new-campaign-prompt) {
       │  ^^^^^^
    39 │   min-height: 8rem;
    40 │   padding: var(--gap-control) var(--gap-element);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:47:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    45 │ }
    46 │ 
  > 47 │ :global(.new-campaign-generate) {
       │  ^^^^^^
    48 │   justify-self: start;
    49 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:51:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    49 │ }
    50 │ 
  > 51 │ :global(.new-campaign-entities) {
       │  ^^^^^^
    52 │   display: grid;
    53 │   gap: var(--gap-tight);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:61:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    59 │ }
    60 │ 
  > 61 │ :global(.new-campaign-entity) {
       │  ^^^^^^
    62 │   display: grid;
    63 │   grid-template-columns: auto minmax(0, 1fr) auto;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:73:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    71 │ }
    72 │ 
  > 73 │ :global(.new-campaign-entity):hover {
       │  ^^^^^^
    74 │   background: var(--bg-elevated);
    75 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:77:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    75 │ }
    76 │ 
  > 77 │ :global(.new-campaign-entity-type) {
       │  ^^^^^^
    78 │   font-family: var(--font-data);
    79 │   font-size: var(--text-size-caption);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/styles/modules/NewCampaignModal.module.css:87:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    85 │ }
    86 │ 
  > 87 │ :global(.new-campaign-empty) {
       │  ^^^^^^
    88 │   margin: 0;
    89 │   font-size: var(--text-size-ui);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:7:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    5 │    ========================================================================== */
    6 │ 
  > 7 │ :global(.wb-tabs) {
      │  ^^^^^^
    8 │   display: flex;
    9 │   align-items: center;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:15:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    13 │ }
    14 │ 
  > 15 │ :global(.wb-tab) {
       │  ^^^^^^
    16 │   display: inline-flex;
    17 │   align-items: center;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:26:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    24 │ }
    25 │ 
  > 26 │ :global(.wb-tab):is(:global(.active), [aria-selected="true"]) {
       │  ^^^^^^
    27 │   color: var(--accent-hover);
    28 │   border-color: var(--accent-primary);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:26:22 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    24 │ }
    25 │ 
  > 26 │ :global(.wb-tab):is(:global(.active), [aria-selected="true"]) {
       │                      ^^^^^^
    27 │   color: var(--accent-hover);
    28 │   border-color: var(--accent-primary);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:32:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    30 │ }
    31 │ 
  > 32 │ :global(.wb-count-badge) {
       │  ^^^^^^
    33 │   padding: 0.1rem var(--gap-control);
    34 │   font-family: var(--font-data);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:42:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    40 │ }
    41 │ 
  > 42 │ :global(.wb-count-badge):global(.muted) {
       │  ^^^^^^
    43 │   background: var(--bg-void);
    44 │   color: var(--text-secondary);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:42:26 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    40 │ }
    41 │ 
  > 42 │ :global(.wb-count-badge):global(.muted) {
       │                          ^^^^^^
    43 │   background: var(--bg-void);
    44 │   color: var(--text-secondary);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:47:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    45 │ }
    46 │ 
  > 47 │ :global(.wb-body) {
       │  ^^^^^^
    48 │   align-content: start;
    49 │   padding-top: var(--gap-tight);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:53:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    52 │ /* Toolbar & Filters */
  > 53 │ :global(.wb-canon) {
       │  ^^^^^^
    54 │   display: grid;
    55 │   align-content: start;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:59:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    57 │ }
    58 │ 
  > 59 │ :global(.wb-toolbar) {
       │  ^^^^^^
    60 │   display: flex;
    61 │   align-items: center;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:65:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    63 │ }
    64 │ 
  > 65 │ :global(.wb-search) {
       │  ^^^^^^
    66 │   flex: 1 1 auto;
    67 │   min-width: 0;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:77:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    75 │ }
    76 │ 
  > 77 │ :global(.wb-filter-bar) {
       │  ^^^^^^
    78 │   display: flex;
    79 │   flex-wrap: wrap;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:85:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    83 │ }
    84 │ 
  > 85 │ :global(.wb-filter-pills) {
       │  ^^^^^^
    86 │   display: flex;
    87 │   flex-wrap: wrap;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:93:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    92 │ /* Multi-Column Entity & Discovery Cards */
  > 93 │ :global(.wb-entity-list),
       │  ^^^^^^
    94 │ :global(.wb-discoveries) {
    95 │   display: grid;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:94:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    92 │ /* Multi-Column Entity & Discovery Cards */
    93 │ :global(.wb-entity-list),
  > 94 │ :global(.wb-discoveries) {
       │  ^^^^^^
    95 │   display: grid;
    96 │   grid-template-columns: repeat(auto-fill, minmax(min(100%, 340px), 1fr));
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:101:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
     99 │ }
    100 │ 
  > 101 │ :global(.wb-entity-card),
        │  ^^^^^^
    102 │ :global(.discovery-card) {
    103 │   height: 100%;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:102:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    101 │ :global(.wb-entity-card),
  > 102 │ :global(.discovery-card) {
        │  ^^^^^^
    103 │   height: 100%;
    104 │   display: grid;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:114:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    112 │ }
    113 │ 
  > 114 │ :global(.wb-entity-card):hover,
        │  ^^^^^^
    115 │ :global(.discovery-card):hover {
    116 │   border-color: var(--border-strong);
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:115:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    114 │ :global(.wb-entity-card):hover,
  > 115 │ :global(.discovery-card):hover {
        │  ^^^^^^
    116 │   border-color: var(--border-strong);
    117 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:119:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    117 │ }
    118 │ 
  > 119 │ :global(.is-rejected) {
        │  ^^^^^^
    120 │   opacity: var(--opacity-disabled);
    121 │ }
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

src/features/world-builder/WorldBuilderModal.module.css:123:2 parse ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × `:local` and `:global` pseudo-classes are not standard CSS features.
  
    121 │ }
    122 │ 
  > 123 │ :global(.wb-card-top) {
        │  ^^^^^^
    124 │   display: flex;
    125 │   align-items: flex-start;
  
  i You can enable `:local` and `:global` pseudo-class parsing by setting the `css.parser.cssModules` option to `true` in your configuration file.
  

The number of diagnostics exceeds the number allowed by Biome.
Diagnostics not shown: 191.
Checked 128 files in 30ms. No fixes applied.
Found 238 errors.
Found 33 warnings.
lint ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × Some errors were emitted while running checks.
  

Classification: analyzer-complete
```

## Dependency-cruiser frontend graph

```text

  warn no-orphans: src/types.ts
    -

  warn no-orphans: src/features/character-builder/wizard/ConsequenceTile.tsx
    -

  warn no-orphans: src/components/shared/lib/streaming.ts
    -

  warn no-orphans: src/components/shared/lib/preferences.ts
    -

  warn no-orphans: src/components/shared/lib/entityCard.ts
    -

  warn no-orphans: src/components/shared/lib/config.ts
    -


x 6 dependency violations (0 errors, 6 warnings). 196 modules, 318 dependencies cruised.

Classification: analyzer-complete
```

## Wallace stylesheet metrics

```text
───────────────────────────────────────────────────────────
Lines of Code │ Filesize │ Rules │ Selectors │ Declarations
25            │ 1.8KB    │ 0     │ 0         │ 0
───────────────────────────────────────────────────────────

Comments                     42B    (2 items)
Embedded Content              0B    (0 items)

Rulesets             Most common      Average      Maximum
Selectors / rule               0            0            0
Declarations / rule            0            0            0
Empty rules                                              0

Selectors            Most common      Average      Maximum
Complexity                     0            0            0
Specificity                0/0/0        0/0/0        0/0/0

                           Total       Unique        Ratio
All Selectors                  0            0         0.0%
ID Selectors                   0            0         0.0%
Accessibility                  0            0         0.0%
Vendor prefixed                0            0         0.0%

AtRules                    Total       Unique     Unique %
@media                         0            0         0.0%
@supports                      0            0         0.0%
@font-face                     0            0         0.0%
@import                       24           24       100.0%
@keyframes                     0            0         0.0%
@container                     0            0         0.0%
@property                      0            0         0.0%

Declarations               Total       Unique     Unique %
All Declarations               0            0         0.0%
!important                     0

Properties                 Total       Unique     Unique %
All Properties                 0            0         0.0%
Custom Properties              0            0         0.0%
Vendor Prefixed                0            0         0.0%
Browserhacks                   0            0         0.0%

Values                     Total       Unique     Unique %
Colors                         0            0         0.0%
Gradients                      0            0         0.0%
Font-sizes                     0            0         0.0%
Font-families                  0            0         0.0%
Line-heights                   0            0         0.0%
Text-shadows                   0            0         0.0%
Box-shadows                    0            0         0.0%
Z-indexes                      0            0         0.0%
Vendor Prefixed                0            0         0.0%
Browserhacks                   0            0         0.0%
Units                          0            0         0.0%
Classification: analyzer-complete
```

## Stylelint stylesheet diagnostics

```text
TOOL-ERROR: Stylelint stylesheet diagnostics exited with unexpected status 2.

src/styles/modules/CharacterWizardModal.module.css
  209:1  ✖  Expected selector ":is(   :global(.wizard-collection),   :global(.wizard-list),   :global(.wizard-map),   :global(.wizard-collection-item) ) > button" to come before selector ":is(   :global(.wizard-collection-item),   :global(.wizard-list) > div,   :global(.wizard-map) > div ) > button:last-child"  no-descending-specificity
  218:1  ✖  Expected selector ":global(.character-wizard) button:disabled" to come before selector ":is(   :global(.wizard-collection-item),   :global(.wizard-list) > div,   :global(.wizard-map) > div ) > button:last-child"                                                                                          no-descending-specificity

src/styles/base/controls.css
  285:1  ✖  Expected ".game-tabs [role="tab"]:hover:enabled" to have a specificity no more than "0,3,0"                                selector-max-specificity
  309:1  ✖  Expected selector ".game-tabs [role="tab"]:focus-visible" to come before selector ".game-tabs [role="tab"]:hover:enabled"  no-descending-specificity

✖ 4 problems (4 errors, 0 warnings)

Classification: tool-error
```

## JSCPD duplication

```text
Error: ENOENT: no such file or directory, lstat '/home/johnro/vox-magistri-be/frontend/app'
    at realpathSync (node:fs:2741:29)
    at /home/johnro/.npm/_npx/f96b6f8e572bd88e/node_modules/@jscpd/finder/dist/index.js:189:47
    at Array.map (<anonymous>)
    at getFilesToDetect (/home/johnro/.npm/_npx/f96b6f8e572bd88e/node_modules/@jscpd/finder/dist/index.js:188:45)
    at detectClones (/home/johnro/.npm/_npx/f96b6f8e572bd88e/node_modules/jscpd/dist/jscpd.js:296:42)
    at jscpd (/home/johnro/.npm/_npx/f96b6f8e572bd88e/node_modules/jscpd/dist/jscpd.js:337:12)
    at /home/johnro/.npm/_npx/f96b6f8e572bd88e/node_modules/jscpd/dist/jscpd.js:351:11
    at Object.<anonymous> (/home/johnro/.npm/_npx/f96b6f8e572bd88e/node_modules/jscpd/dist/jscpd.js:356:3)
    at Module._compile (node:internal/modules/cjs/loader:1521:14)
    at Module._extensions..js (node:internal/modules/cjs/loader:1623:10) {
  errno: -2,
  code: 'ENOENT',
  syscall: 'lstat',
  path: '/home/johnro/vox-magistri-be/frontend/app'
}
Classification: analyzer-complete
```
