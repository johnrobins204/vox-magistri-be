# Deterministic Codebase Audit Report
- **Generated:** 2026-12-14 16:37:25 UTC
- **Root:** vox-magistri-be
- **Owned files:** 475
- **Scope contract:** docs/audit/audit-scope.json

Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.

## Ruff structural diagnostics

```text
app/api/v1/campaign.py:53:36: PLR2004 Magic value used in comparison, consider replacing `8000` with a constant variable
app/api/v1/session.py:239:11: C901 `stream_message` is too complex (16 > 10)
app/api/v1/session.py:251:15: C901 `events` is too complex (13 > 10)
app/api/v1/session.py:251:15: PLR0912 Too many branches (14 > 12)
app/api/v1/turn.py:96:11: C901 `_open_session_locked` is too complex (13 > 10)
app/api/v1/turn.py:96:11: PLR0912 Too many branches (14 > 12)
app/api/v1/ws.py:59:11: PLR0911 Too many return statements (7 > 6)
app/api/v1/ws.py:155:11: C901 `_await_reply` is too complex (25 > 10)
app/api/v1/ws.py:155:11: PLR0912 Too many branches (22 > 12)
app/api/v1/ws.py:155:11: PLR0915 Too many statements (62 > 50)
app/api/v1/ws.py:268:11: C901 `ws_session` is too complex (20 > 10)
app/api/v1/ws.py:268:11: PLR0912 Too many branches (22 > 12)
app/api/v1/ws.py:268:11: PLR0915 Too many statements (56 > 50)
app/factory.py:29:5: C901 `create_app` is too complex (17 > 10)
app/factory.py:29:5: PLR0915 Too many statements (65 > 50)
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
app/models/character/character.py:53:9: PLR1730 [*] Replace `if` statement with `min` call
app/models/character/progression.py:71:21: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/models/conditions.py:16:24: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
app/models/inventory/equipment.py:52:99: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
app/repos/__init__.py:84:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/__init__.py:121:9: PLR0913 Too many arguments in function definition (8 > 5)
app/repos/__init__.py:151:9: PLR0913 Too many arguments in function definition (14 > 5)
app/repos/__init__.py:271:9: PLR0913 Too many arguments in function definition (6 > 5)
app/repos/__init__.py:290:9: PLR0913 Too many arguments in function definition (7 > 5)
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
app/services/adjudication_pipeline.py:86:5: C901 `_fallback_outcome` is too complex (11 > 10)
app/services/adjudication_pipeline.py:95:32: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/services/adjudication_pipeline.py:97:28: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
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
app/type_defs.py:129:9: PLR0913 Too many arguments in function definition (6 > 5)
app/type_defs.py:145:9: PLR0913 Too many arguments in function definition (14 > 5)
app/type_defs.py:169:9: PLR0913 Too many arguments in function definition (8 > 5)
app/type_defs.py:199:9: PLR0913 Too many arguments in function definition (6 > 5)
app/type_defs.py:214:9: PLR0913 Too many arguments in function definition (8 > 5)
app/type_defs.py:352:9: PLR0913 Too many arguments in function definition (8 > 5)
app/type_defs.py:364:9: PLR0913 Too many arguments in function definition (6 > 5)
scripts/backlog.py:265:5: C901 `main` is too complex (11 > 10)
scripts/detect_replay.py:66:5: C901 `_scan` is too complex (11 > 10)
scripts/ingestion/classes.py:141:5: C901 `build_class_catalog` is too complex (24 > 10)
scripts/ingestion/classes.py:141:5: PLR0912 Too many branches (23 > 12)
scripts/ingestion/classes.py:141:5: PLR0915 Too many statements (68 > 50)
scripts/ingestion/classes.py:242:41: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
scripts/ingestion/core.py:53:48: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
scripts/ingestion/creatures.py:96:48: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
scripts/ingestion/open5e.py:67:29: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
scripts/sync_open5e.py:65:32: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
scripts/sync_open5e.py:65:59: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
scripts/sync_open5e.py:70:34: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_about_api.py:12:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_about_api.py:41:12: PLR0402 [*] Use `from app import metadata` in lieu of alias
tests/test_action_economy_actor_resolution.py:292:86: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_action_economy_actor_resolution.py:295:64: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_action_economy_actor_resolution.py:341:68: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_action_economy_actor_resolution.py:344:84: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_action_economy_attack.py:103:72: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_action_economy_attack.py:302:64: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
tests/test_action_economy_attack.py:303:72: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
tests/test_action_economy_audit_characterization.py:109:63: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_action_economy_compat_cutover.py:145:5: C901 `test_wp5_fixtures_use_explicit_canonical_nested_json` is too complex (12 > 10)
tests/test_action_economy_contract.py:23:31: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_action_economy_contract.py:52:91: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_action_economy_executor.py:263:80: PLR2004 Magic value used in comparison, consider replacing `25` with a constant variable
tests/test_action_economy_executor.py:383:59: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_action_economy_models.py:33:39: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
tests/test_action_economy_models.py:35:40: PLR2004 Magic value used in comparison, consider replacing `45` with a constant variable
tests/test_action_economy_models.py:74:55: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_action_economy_models.py:119:52: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_action_economy_models.py:120:53: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_action_economy_package.py:12:8: PLR0402 [*] Use `from app.models import action_economy` in lieu of alias
tests/test_action_economy_reset.py:181:46: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
tests/test_action_economy_reset.py:256:74: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_action_economy_resolutions.py:38:28: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_action_economy_resolutions.py:40:47: PLR2004 Magic value used in comparison, consider replacing `22` with a constant variable
tests/test_action_economy_resolutions.py:41:34: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_action_economy_resolutions.py:50:32: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_action_economy_resolutions.py:94:41: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_action_economy_resolutions.py:95:38: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_action_economy_resolutions.py:158:90: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_action_economy_resources.py:62:61: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_action_economy_resources.py:150:52: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_action_economy_resources.py:228:34: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_action_economy_store.py:78:96: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_action_economy_store.py:143:86: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_action_economy_transitions.py:78:80: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_action_economy_transitions.py:83:73: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
tests/test_action_economy_transitions.py:201:80: PLR2004 Magic value used in comparison, consider replacing `25` with a constant variable
tests/test_adjudication_pipeline.py:72:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_adjudication_pipeline.py:109:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_adjudication_pipeline.py:126:38: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_adjudication_workflow.py:57:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_adjudication_workflow.py:98:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_adjudication_workflow.py:153:78: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_agent_configuration.py:213:12: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
tests/test_agent_configuration.py:213:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_app_factory.py:10:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_attack_tool.py:123:26: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_attack_tool.py:124:35: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
tests/test_attack_tool.py:125:36: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_attack_tool.py:128:30: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_attack_tool.py:146:46: PLR2004 Magic value used in comparison, consider replacing `11` with a constant variable
tests/test_attack_tool.py:148:40: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_attack_tool.py:158:36: PLR2004 Magic value used in comparison, consider replacing `11` with a constant variable
tests/test_attack_tool.py:170:30: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
tests/test_attack_tool.py:171:36: PLR2004 Magic value used in comparison, consider replacing `21` with a constant variable
tests/test_attack_tool.py:182:40: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
tests/test_attack_tool.py:190:40: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_attack_tool.py:197:46: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_attack_tool.py:242:42: PLR2004 Magic value used in comparison, consider replacing `-5` with a constant variable
tests/test_attack_tool.py:251:36: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_audit_dependency_remediation.py:84:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_backlog_cli.py:185:35: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_backlog_schema.py:96:26: PLR2004 Magic value used in comparison, consider replacing `77` with a constant variable
tests/test_backlog_schema.py:117:34: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_campaign_model.py:15:29: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
tests/test_campaign_model.py:16:36: PLR2004 Magic value used in comparison, consider replacing `120` with a constant variable
tests/test_campaign_model.py:73:65: PLR2004 Magic value used in comparison, consider replacing `27` with a constant variable
tests/test_campaign_notes_api.py:11:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_campaign_notes_api.py:17:59: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_campaign_notes_api.py:28:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_campaign_notes_api.py:34:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_campaign_notes_api.py:37:81: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_campaign_notes_api.py:38:86: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_campaign_notes_api.py:39:60: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
tests/test_campaign_notes_api.py:40:57: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_campaign_notes_api.py:49:80: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_campaign_notes_api.py:56:12: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_campaign_notes_api.py:76:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_campaign_npc_model.py:33:34: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
tests/test_campaign_npc_model.py:159:34: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_campaign_prompt_api.py:66:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_campaign_prompt_api.py:101:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_campaign_prompt_api.py:115:12: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_campaign_prompt_api.py:126:40: PLR2004 Magic value used in comparison, consider replacing `502` with a constant variable
tests/test_campaign_prompt_api.py:136:36: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_campaign_reference_api.py:37:64: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_campaign_reference_api.py:40:65: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
tests/test_campaign_reference_api.py:46:64: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_campaign_reference_api.py:47:68: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_campaign_setup_api.py:21:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_campaign_setup_api.py:46:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_campaign_setup_api.py:98:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_campaign_validation.py:21:60: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_campaign_validation.py:22:69: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_canon_prompt.py:58:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_character_dice_dispatch.py:72:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_character_mutators.py:39:41: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_mutators.py:46:77: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_character_mutators.py:56:83: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_character_mutators.py:57:83: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_character_mutators.py:101:46: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_character_mutators.py:102:56: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_character_persistence_integration.py:59:39: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_character_persistence_integration.py:67:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_character_persistence_integration.py:68:72: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_persistence_integration.py:83:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_character_persistence_integration.py:85:56: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_persistence_integration.py:86:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_character_persistence_integration.py:93:79: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_persistence_integration.py:99:100: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_persistence_integration.py:117:62: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_persistence_integration.py:123:75: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_character_persistence_integration.py:134:56: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_character_read_api.py:20:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_character_read_api.py:29:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_character_read_api.py:41:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_character_read_api.py:47:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_character_read_api.py:55:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_character_read_api.py:66:40: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_character_section.py:146:26: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_character_section.py:159:26: PLR2004 Magic value used in comparison, consider replacing `50` with a constant variable
tests/test_character_section.py:168:26: PLR2004 Magic value used in comparison, consider replacing `50` with a constant variable
tests/test_character_section.py:188:25: PLR2004 Magic value used in comparison, consider replacing `60` with a constant variable
tests/test_character_section.py:189:43: PLR2004 Magic value used in comparison, consider replacing `60` with a constant variable
tests/test_character_section.py:190:31: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_character_section.py:191:27: PLR2004 Magic value used in comparison, consider replacing `1024` with a constant variable
tests/test_character_section.py:218:28: PLR2004 Magic value used in comparison, consider replacing `1024` with a constant variable
tests/test_character_section.py:219:28: PLR2004 Magic value used in comparison, consider replacing `968` with a constant variable
tests/test_character_wiring.py:83:90: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
tests/test_character_wiring.py:217:30: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_cleanup_surfaces.py:414:39: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_code_habits_inventory.py:223:5: C901 `test_t02_t04_consultant_candidate_counts` is too complex (12 > 10)
tests/test_code_habits_inventory.py:295:43: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_combat_mutation.py:51:60: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_combat_mutation.py:52:68: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_combat_mutation.py:65:60: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_combat_mutation.py:66:68: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_combat_mutation.py:67:94: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
tests/test_combat_mutation.py:79:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_combat_mutation.py:88:35: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
tests/test_combat_mutation.py:89:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_combat_mutation.py:90:75: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_combat_mutation.py:100:35: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_creature_model.py:91:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_creature_model.py:110:48: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_creatures_wiring.py:51:57: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
tests/test_detect_replay.py:132:66: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_detect_replay.py:142:58: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_embeddings.py:3:8: PLR0402 [*] Use `from app.intelligence import embeddings` in lieu of alias
tests/test_encounter_api.py:26:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_encounter_api.py:64:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_encounter_api.py:70:71: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_encounter_api.py:71:60: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
tests/test_encounter_api.py:97:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_encounter_api.py:98:57: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_encounter_api.py:109:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_encounter_api.py:111:41: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_encounter_api.py:112:37: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_encounter_api.py:124:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_encounter_api.py:133:46: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_encounter_api.py:143:42: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_encounter_api.py:145:67: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_encounter_api.py:151:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_encounter_order.py:47:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_encounter_order.py:79:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_encounter_prompt.py:39:28: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_encounter_service.py:62:32: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_encounter_service.py:74:68: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
tests/test_encounter_service.py:78:73: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_encounter_service.py:79:93: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_encounter_service.py:88:39: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_encounter_service.py:93:39: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_encounter_service.py:103:39: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_encounter_service.py:113:74: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_encounter_service.py:121:39: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_encounter_service.py:206:39: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_encounter_service.py:217:56: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_encounter_service.py:218:52: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_encounter_service.py:239:36: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_encounter_service.py:240:32: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_encounter_service.py:264:39: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
tests/test_encounter_store.py:42:74: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_factory_lifespan.py:6:8: PLR0402 [*] Use `from app import factory` in lieu of alias
tests/test_factory_lifespan.py:129:39: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_factory_lifespan.py:132:38: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_factory_lifespan.py:134:44: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_game_mutation_api.py:30:82: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_game_mutation_api.py:37:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_game_mutation_api.py:48:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_game_mutation_api.py:67:40: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_game_mutation_api.py:69:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_game_mutation_api.py:77:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_game_mutation_api.py:78:69: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_game_mutation_api.py:92:12: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_game_mutation_api.py:95:84: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_game_mutation_api.py:97:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_game_mutation_api.py:132:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_game_mutation_api.py:133:69: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_game_mutation_api.py:134:77: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_game_mutation_service.py:81:49: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_game_mutation_service.py:87:51: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_game_mutation_service.py:113:62: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_game_mutation_service.py:114:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_game_mutation_service.py:118:60: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_inference_architecture.py:109:57: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_inference_architecture.py:120:30: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_inference_audit_characterization.py:116:46: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_inference_health.py:15:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_inference_health.py:29:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_inference_health.py:45:40: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_inference_reply.py:50:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_inference_reply.py:122:43: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_inference_reply.py:128:41: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_inference_reply.py:130:30: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_inference_reply.py:214:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_inference_reply.py:284:40: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_inference_reply.py:300:5: PLR0915 Too many statements (54 > 50)
tests/test_inference_reply.py:337:41: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_inference_reply.py:546:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_inference_streaming.py:490:45: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_inference_workflows.py:97:27: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_inference_workflows.py:115:30: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_inference_workflows.py:151:48: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_ingest_classes.py:150:56: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_ingest_classes.py:154:56: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_ingest_classes.py:193:68: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_ingest_classes.py:261:30: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_ingest_creatures.py:133:28: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_ingest_creatures.py:170:28: PLR2004 Magic value used in comparison, consider replacing `0.25` with a constant variable
tests/test_ingest_creatures.py:329:41: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_ingest_creatures.py:377:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_ingest_rules.py:243:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_intel_snapshot.py:10:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_intel_snapshot.py:19:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_intel_snapshot.py:24:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_intel_snapshot.py:27:36: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_intel_snapshot.py:56:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_intel_snapshot.py:63:12: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_intel_snapshot.py:65:94: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_local_auth_boundaries.py:26:37: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_local_auth_boundaries.py:124:44: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_local_auth_boundaries.py:132:39: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_local_auth_boundaries.py:135:79: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_local_auth_boundaries.py:141:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_local_auth_boundaries.py:143:80: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_local_auth_boundaries.py:148:40: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_local_auth_boundaries.py:176:30: PLR2004 Magic value used in comparison, consider replacing `1008` with a constant variable
tests/test_logging_consistency.py:81:34: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
tests/test_main_wiring.py:90:29: PLR2004 Magic value used in comparison, consider replacing `6100` with a constant variable
tests/test_main_wiring.py:92:29: PLR2004 Magic value used in comparison, consider replacing `6300` with a constant variable
tests/test_message_corrections_api.py:47:76: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_message_corrections_api.py:48:63: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_message_corrections_api.py:57:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_message_corrections_api.py:69:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_message_corrections_api.py:84:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_message_corrections_api.py:93:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_message_corrections_api.py:102:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_message_corrections_api.py:110:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_message_corrections_api.py:118:32: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_message_corrections_api.py:126:32: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_message_corrections_api.py:134:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_message_corrections_api.py:144:32: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
tests/test_message_corrections_api.py:153:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_message_corrections_api.py:167:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_message_corrections_api.py:176:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_message_corrections_api.py:187:32: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
tests/test_message_corrections_api.py:198:32: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
tests/test_message_corrections_api.py:237:36: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
tests/test_message_corrections_api.py:242:36: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_message_kind.py:192:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_models_phase1_foundation.py:32:35: PLR2004 Magic value used in comparison, consider replacing `-5` with a constant variable
tests/test_models_phase1_foundation.py:33:36: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_models_phase1_foundation.py:35:43: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_models_phase1_foundation.py:97:23: PLR2004 Magic value used in comparison, consider replacing `16` with a constant variable
tests/test_models_phase1_foundation.py:114:37: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_models_phase1_foundation.py:115:37: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_models_phase1_foundation.py:116:41: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_models_phase1_foundation.py:120:27: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_models_phase1_foundation.py:121:39: PLR2004 Magic value used in comparison, consider replacing `21` with a constant variable
tests/test_models_phase1_foundation.py:124:22: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_models_phase1_foundation.py:125:39: PLR2004 Magic value used in comparison, consider replacing `28` with a constant variable
tests/test_models_phase1_foundation.py:130:30: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_models_phase1_foundation.py:135:30: PLR2004 Magic value used in comparison, consider replacing `175` with a constant variable
tests/test_models_phase1_foundation.py:154:38: PLR2004 Magic value used in comparison, consider replacing `55` with a constant variable
tests/test_models_phase1_foundation.py:176:47: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
tests/test_models_phase1_foundation.py:177:42: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_models_phase1_foundation.py:181:56: PLR2004 Magic value used in comparison, consider replacing `22` with a constant variable
tests/test_models_phase1_foundation.py:182:70: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_models_phase1_foundation.py:186:43: PLR2004 Magic value used in comparison, consider replacing `22` with a constant variable
tests/test_models_phase1_foundation.py:187:48: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_models_phase1_foundation.py:188:42: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_models_phase1_foundation.py:195:48: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_models_phase3_inventory.py:19:69: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
tests/test_models_phase3_inventory.py:38:69: PLR2004 Magic value used in comparison, consider replacing `18` with a constant variable
tests/test_models_phase3_inventory.py:71:54: PLR2004 Magic value used in comparison, consider replacing `15.0` with a constant variable
tests/test_models_phase3_inventory.py:75:32: PLR2004 Magic value used in comparison, consider replacing `17` with a constant variable
tests/test_monster_lookup.py:69:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_monster_render.py:241:25: PLR2004 Magic value used in comparison, consider replacing `5000` with a constant variable
tests/test_mutation_store.py:82:64: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_mutation_store.py:84:71: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_mutation_store.py:99:71: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_mutation_store.py:184:71: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_mutation_store.py:213:74: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_mutation_store.py:274:71: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_mutation_workflow.py:117:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_mutation_workflow.py:137:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_mutation_workflow.py:161:67: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_mutation_workflow.py:229:67: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_narrate_last_turn.py:205:36: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_narrate_last_turn.py:265:36: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_narrative_only_prompt.py:19:5: PLR0913 Too many arguments in function definition (6 > 5)
tests/test_narrative_only_prompt.py:230:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_ollama_embeddings.py:16:12: PLR2004 Magic value used in comparison, consider replacing `768` with a constant variable
tests/test_ollama_streaming.py:30:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_open5e_attribution.py:88:35: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_open5e_attribution.py:97:47: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_open5e_attribution.py:248:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_open5e_attribution.py:268:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_openapi_snapshot.py:68:40: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_patterns.py:173:5: C901 `test_pat_arch_028_prompt_assembly_ratchet_covers_all_production_python` is too complex (13 > 10)
tests/test_patterns.py:173:5: PLR0912 Too many branches (13 > 12)
tests/test_patterns.py:530:5: C901 `test_spec_0052_ollama_transport_has_one_async_pool` is too complex (11 > 10)
tests/test_patterns.py:795:31: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_patterns.py:953:67: PLR2004 Magic value used in comparison, consider replacing `1400` with a constant variable
tests/test_patterns.py:955:78: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
tests/test_patterns.py:956:83: PLR2004 Magic value used in comparison, consider replacing `800` with a constant variable
tests/test_patterns.py:958:87: PLR2004 Magic value used in comparison, consider replacing `350` with a constant variable
tests/test_patterns.py:960:90: PLR2004 Magic value used in comparison, consider replacing `250` with a constant variable
tests/test_prompt_builders.py:147:27: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_prompt_builders.py:203:43: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_prompt_builders.py:413:28: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_prompt_canonical_package.py:501:44: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_prompt_pipeline.py:265:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_prompt_pipeline.py:274:27: PLR1704 Redefining argument with the local name `content`
tests/test_prompt_pipeline.py:336:36: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_prompt_pipeline.py:489:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_recap_builder.py:4:5: PLR0913 Too many arguments in function definition (7 > 5)
tests/test_recap_playtest.py:31:27: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_recap_playtest.py:36:55: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_recap_settings.py:13:48: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_recap_settings.py:22:49: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_recap_settings.py:23:55: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_reference_budget.py:153:34: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_reference_budget.py:217:21: PLR1714 Consider merging multiple comparisons: `LEGACY_INGEST_NAME in (alias.name, alias.asname)`. Use a `set` if the elements are hashable.
tests/test_reference_budget.py:399:45: PLR2004 Magic value used in comparison, consider replacing `768` with a constant variable
tests/test_reference_classes_loader.py:84:43: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_reference_classes_route.py:37:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_reference_classes_route.py:57:76: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
tests/test_reference_classes_route.py:65:36: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_reference_classes_route.py:74:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_reference_classes_route.py:98:36: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
tests/test_reference_classes_route.py:121:36: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
tests/test_reference_route.py:33:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_reference_route.py:36:36: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
tests/test_reference_route.py:47:61: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
tests/test_reference_route.py:48:60: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
tests/test_reference_route.py:52:75: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_reference_route.py:60:32: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_reference_route.py:69:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_reference_species_ingest.py:56:28: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
tests/test_reference_species_ingest.py:83:30: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_reference_species_ingest.py:84:28: PLR2004 Magic value used in comparison, consider replacing `49` with a constant variable
tests/test_reference_species_ingest.py:85:28: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_reference_species_loader.py:49:28: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
tests/test_reference_weapons_route.py:63:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_reference_weapons_route.py:73:61: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
tests/test_reference_weapons_route.py:74:60: PLR2004 Magic value used in comparison, consider replacing `405` with a constant variable
tests/test_reference_weapons_route.py:82:32: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_reference_wiring.py:20:57: PLR2004 Magic value used in comparison, consider replacing `68` with a constant variable
tests/test_reference_wiring.py:29:57: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_regenerate_worker.py:76:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_regenerate_worker.py:133:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_regenerate_worker.py:152:42: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_regenerate_worker.py:156:58: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_regenerate_worker.py:160:44: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_regenerate_worker.py:187:50: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_repo_helpers.py:258:32: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_repo_helpers.py:259:33: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_repo_helpers.py:269:33: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_repo_helpers.py:324:43: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_repo_helpers.py:621:44: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_repos_db.py:130:68: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_repos_sessions_messages.py:204:68: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_repos_sessions_messages.py:216:65: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_repos_sessions_messages.py:217:68: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_repos_sessions_messages.py:218:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_repos_sessions_messages.py:226:68: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_repos_sessions_messages.py:227:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_repos_sessions_messages.py:246:68: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_repos_sessions_messages.py:247:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_repos_sessions_messages.py:296:48: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_repos_turns_world.py:190:70: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_repos_turns_world.py:191:54: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_repos_turns_world.py:204:64: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_repos_turns_world.py:205:48: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_repos_turns_world.py:293:70: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_req0079_domain_boundaries.py:57:44: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_req0079_domain_boundaries.py:136:46: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_req0079_domain_boundaries.py:318:33: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_req0079_domain_boundaries.py:886:54: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_req0079_sqlite_turn_characterization.py:343:32: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_req0079_sqlite_turn_characterization.py:360:64: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_req0079_sqlite_turn_characterization.py:371:40: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_req0079_sqlite_turn_characterization.py:547:42: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_req0079_sqlite_turn_characterization.py:552:64: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_rest_streaming.py:51:43: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_rest_streaming.py:56:44: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_rest_streaming.py:99:44: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_roll.py:34:43: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
tests/test_roll.py:40:39: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_roll.py:44:39: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_roll.py:48:39: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_roll.py:68:28: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_roll.py:69:29: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
tests/test_roll.py:76:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_roll.py:77:29: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_roll.py:85:39: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
tests/test_roll.py:92:56: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
tests/test_roll.py:128:51: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
tests/test_roll.py:131:51: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
tests/test_roll.py:134:44: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_roll.py:135:39: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_roll.py:138:39: PLR2004 Magic value used in comparison, consider replacing `1020` with a constant variable
tests/test_roll.py:141:25: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
tests/test_roll.py:143:39: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_roll.py:152:12: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_roll.py:152:44: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_roll.py:164:29: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_roll.py:168:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_roll.py:176:29: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
tests/test_roll.py:186:35: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_roll.py:197:39: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_roll_character.py:78:39: PLR2004 Magic value used in comparison, consider replacing `17` with a constant variable
tests/test_roll_character.py:85:39: PLR2004 Magic value used in comparison, consider replacing `16` with a constant variable
tests/test_roll_character.py:89:39: PLR2004 Magic value used in comparison, consider replacing `17` with a constant variable
tests/test_roll_character.py:96:39: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_roll_character.py:100:39: PLR2004 Magic value used in comparison, consider replacing `11` with a constant variable
tests/test_roll_character.py:107:39: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
tests/test_roll_character.py:116:39: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_roll_character.py:140:39: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_roll_character.py:192:68: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_rules_dataset.py:33:41: PLR2004 Magic value used in comparison, consider replacing `768` with a constant variable
tests/test_rules_playtest.py:14:38: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_rules_playtest.py:15:38: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_rules_proficiencies.py:29:65: PLR2004 Magic value used in comparison, consider replacing `2.0` with a constant variable
tests/test_rules_selection.py:98:27: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_rules_settings.py:15:21: PLR2004 Magic value used in comparison, consider replacing `6000` with a constant variable
tests/test_rules_settings.py:29:53: PLR2004 Magic value used in comparison, consider replacing `6000` with a constant variable
tests/test_rules_settings.py:30:59: PLR2004 Magic value used in comparison, consider replacing `6000` with a constant variable
tests/test_rules_skills.py:41:53: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_rules_skills.py:43:50: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_rules_tool.py:141:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_rules_tool.py:180:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_rules_tool.py:220:29: PLR2004 Magic value used in comparison, consider replacing `120` with a constant variable
tests/test_rules_tool.py:394:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_session_character_api.py:78:40: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_session_character_api.py:87:36: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_session_character_api.py:126:36: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_session_character_api.py:156:67: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_session_character_api.py:160:85: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_session_character_api.py:168:65: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_session_character_store.py:65:51: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_session_character_store.py:66:64: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_session_character_store.py:89:65: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_session_character_store.py:133:93: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_session_character_store.py:154:51: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_session_character_store.py:194:69: PLR2004 Magic value used in comparison, consider replacing `24` with a constant variable
tests/test_session_character_store.py:277:76: PLR2004 Magic value used in comparison, consider replacing `12` with a constant variable
tests/test_session_messages.py:33:36: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_session_messages.py:95:54: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_session_rest.py:15:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_session_rest.py:26:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_session_rest.py:41:33: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_session_rest.py:42:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_session_rest.py:48:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_session_rest.py:62:31: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_session_rest.py:64:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_session_rest.py:65:34: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_session_rest.py:78:36: PLR2004 Magic value used in comparison, consider replacing `429` with a constant variable
tests/test_session_rest.py:82:39: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_session_rest.py:96:40: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_session_rest.py:107:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_session_rest.py:114:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_slash_dispatch.py:72:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_slash_dispatch.py:268:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_slash_dispatch.py:292:38: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_slash_dispatch.py:537:38: PLR2004 Magic value used in comparison, consider replacing `7` with a constant variable
tests/test_spellcasting_model.py:16:30: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_spellcasting_model.py:59:38: PLR2004 Magic value used in comparison, consider replacing `16` with a constant variable
tests/test_spellcasting_model.py:60:43: PLR2004 Magic value used in comparison, consider replacing `8` with a constant variable
tests/test_sqlite_store.py:203:59: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_sqlite_store.py:205:83: PLR2004 Magic value used in comparison, consider replacing `5` with a constant variable
tests/test_sqlite_store.py:370:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_sqlite_store.py:414:25: PLR2004 Magic value used in comparison, consider replacing `80` with a constant variable
tests/test_sqlite_store.py:415:36: PLR2004 Magic value used in comparison, consider replacing `80` with a constant variable
tests/test_store_migration.py:169:16: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
tests/test_store_migration.py:169:32: PLR2004 Magic value used in comparison, consider replacing `13` with a constant variable
tests/test_store_migration.py:213:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:219:29: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:235:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:261:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:294:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:310:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:372:34: PLR2004 Magic value used in comparison, consider replacing `14` with a constant variable
tests/test_store_migration.py:398:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:408:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:412:29: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:421:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:433:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:438:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:450:34: PLR2004 Magic value used in comparison, consider replacing `99` with a constant variable
tests/test_store_migration.py:471:28: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_store_migration.py:472:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:485:28: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_store_migration.py:487:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:503:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:517:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:532:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:572:57: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_store_migration.py:575:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:580:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:602:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:621:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:635:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:654:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:655:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:677:23: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:710:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:746:38: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_store_migration.py:754:34: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
tests/test_sync_open5e.py:145:51: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_sync_open5e.py:168:67: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_sync_open5e.py:181:37: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_sync_open5e.py:261:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_tool_calling.py:205:29: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_tool_calling.py:267:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_tool_calling.py:271:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_tool_calling.py:317:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_tool_calling.py:326:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_tool_calling.py:344:32: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_tool_calling.py:359:32: PLR2004 Magic value used in comparison, consider replacing `502` with a constant variable
tests/test_tool_calling.py:374:32: PLR2004 Magic value used in comparison, consider replacing `500` with a constant variable
tests/test_tool_calling.py:412:32: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_tool_calling.py:432:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_tool_calling.py:599:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_tool_calling.py:649:33: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_tool_calling.py:674:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_tool_descriptions.py:33:36: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
tests/test_tool_descriptions.py:89:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_tool_descriptions.py:101:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:46:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:50:33: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:54:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:81:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:93:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:114:41: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:117:42: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:130:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:139:34: PLR2004 Magic value used in comparison, consider replacing `502` with a constant variable
tests/test_turn_api.py:148:33: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:149:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:187:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_turn_api.py:200:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:317:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_turn_api.py:362:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:371:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:381:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:389:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:500:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_turn_api.py:515:33: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:516:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:533:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:541:36: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:582:33: PLR2004 Magic value used in comparison, consider replacing `409` with a constant variable
tests/test_turn_api.py:594:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_turn_api.py:602:35: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_turn_api.py:627:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:639:36: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_turn_api.py:696:34: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_turn_api.py:728:36: PLR2004 Magic value used in comparison, consider replacing `400` with a constant variable
tests/test_turn_commit_workflow.py:90:9: PLR0913 Too many arguments in function definition (8 > 5)
tests/test_turn_draft_contract.py:166:35: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_turn_draft_service.py:53:32: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_turn_draft_service.py:61:42: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_turn_draft_service.py:122:51: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
tests/test_turn_interview.py:15:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_turn_plan_guide.py:168:38: PLR2004 Magic value used in comparison, consider replacing `4000` with a constant variable
tests/test_turn_plan_guide.py:169:44: PLR2004 Magic value used in comparison, consider replacing `2000` with a constant variable
tests/test_turn_store.py:60:39: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_turn_store.py:200:71: PLR2004 Magic value used in comparison, consider replacing `4` with a constant variable
tests/test_turn_store.py:281:71: PLR2004 Magic value used in comparison, consider replacing `10` with a constant variable
tests/test_turn_workflow.py:197:21: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_websocket.py:6:35: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_world_api.py:22:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_world_api.py:28:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_world_api.py:43:36: PLR2004 Magic value used in comparison, consider replacing `401` with a constant variable
tests/test_world_api.py:92:36: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:95:32: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_world_api.py:111:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_api.py:112:44: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_world_api.py:124:81: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:132:31: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_api.py:136:35: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_world_api.py:140:35: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_api.py:151:37: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_api.py:154:88: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:155:86: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:156:80: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:157:95: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_world_api.py:160:35: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
tests/test_world_api.py:161:57: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
tests/test_world_api.py:170:39: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_api.py:217:98: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:219:81: PLR2004 Magic value used in comparison, consider replacing `422` with a constant variable
tests/test_world_api.py:231:36: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_world_api.py:235:36: PLR2004 Magic value used in comparison, consider replacing `503` with a constant variable
tests/test_world_detection_api.py:65:32: PLR2004 Magic value used in comparison, consider replacing `202` with a constant variable
tests/test_world_detection_api.py:71:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_detection_api.py:87:26: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_world_detection_api.py:116:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_detection_api.py:128:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
tests/test_world_detection_api.py:138:32: PLR2004 Magic value used in comparison, consider replacing `204` with a constant variable
tests/test_world_detection_worker.py:250:46: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_world_injection.py:240:38: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_world_mentions.py:60:34: PLR2004 Magic value used in comparison, consider replacing `160` with a constant variable
tests/test_world_mentions.py:71:40: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_world_mentions.py:129:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_world_mentions.py:175:37: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_world_mentions.py:199:28: PLR2004 Magic value used in comparison, consider replacing `160` with a constant variable
tests/test_world_mentions.py:238:38: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
tests/test_world_mining.py:51:37: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
tests/test_world_mining.py:174:32: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_world_prompt.py:14:5: PLR0913 Too many arguments in function definition (7 > 5)
tests/test_world_vocab.py:24:51: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_world_vocab.py:37:49: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_world_vocab.py:43:57: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
tests/test_world_vocab.py:49:52: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_world_vocab.py:50:58: PLR2004 Magic value used in comparison, consider replacing `1500` with a constant variable
tests/test_ws_session.py:24:32: PLR2004 Magic value used in comparison, consider replacing `201` with a constant variable
tests/test_ws_session.py:73:27: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_ws_session.py:97:36: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_ws_session.py:127:53: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
tests/test_ws_session.py:168:30: PLR2004 Magic value used in comparison, consider replacing `1008` with a constant variable
tests/test_ws_session.py:520:9: PLR1711 [*] Useless `return` statement at end of function
tests/test_ws_session.py:746:32: PLR2004 Magic value used in comparison, consider replacing `200` with a constant variable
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
app/services/turn/turn_draft_service.py:200: unused variable 'collaborator' (100% confidence)
tests/conftest.py:29: unused variable 'kw' (100% confidence)
tests/test_canon_prompt.py:26: unused variable 'kw' (100% confidence)
tests/test_character_dice_dispatch.py:56: unused variable 'kw' (100% confidence)
tests/test_character_wiring.py:55: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:45: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:59: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:70: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:81: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:97: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:113: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:136: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:155: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:172: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:197: unused variable 'kw' (100% confidence)
tests/test_inference_reply.py:240: unused variable 'kw' (100% confidence)
tests/test_message_corrections_api.py:221: unused variable 'kw' (100% confidence)
tests/test_message_kind.py:30: unused variable 'kw' (100% confidence)
tests/test_mutation_store.py:165: unused variable 'traceback' (100% confidence)
tests/test_narrative_only_prompt.py:134: unused variable 'kw' (100% confidence)
tests/test_prompt_pipeline.py:36: unused variable 'kw' (100% confidence)
tests/test_prompt_pipeline.py:461: unused variable 'kw' (100% confidence)
tests/test_regenerate_worker.py:31: unused variable 'kw' (100% confidence)
tests/test_regenerate_worker.py:121: unused variable 'kw' (100% confidence)
tests/test_regenerate_worker.py:135: unused variable 'kw' (100% confidence)
tests/test_session_character_store.py:223: unused variable 'traceback' (100% confidence)
tests/test_slash_dispatch.py:56: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:94: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:111: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:138: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:179: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:209: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:253: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:401: unused variable 'kw' (100% confidence)
tests/test_slash_dispatch.py:590: unused variable 'kw' (100% confidence)
tests/test_sync_open5e.py:217: unused variable 'block_sockets' (100% confidence)
tests/test_turn_store.py:246: unused variable 'traceback' (100% confidence)
tests/test_turn_store.py:388: unused variable 'traceback' (100% confidence)
tests/test_world_detection_api.py:45: unused variable 'kw' (100% confidence)
tests/test_world_detection_worker.py:78: unused variable 'kw' (100% confidence)
tests/test_world_detection_worker.py:267: unused variable 'kw' (100% confidence)
tests/test_world_injection.py:58: unused variable 'kw' (100% confidence)
tests/test_ws_session.py:105: unused variable 'kw' (100% confidence)
tests/test_ws_session.py:133: unused variable 'kw' (100% confidence)
tests/test_ws_session.py:259: unused variable 'kw' (100% confidence)
tests/test_ws_session.py:598: unused variable 'kw' (100% confidence)
tests/test_ws_session.py:679: unused variable 'kw' (100% confidence)
tests/test_ws_session.py:720: unused variable 'kw' (100% confidence)
Classification: analyzer-complete
```

## Biome frontend diagnostics

```text
src/components/AdminCard.tsx:79:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 67 detected (max: 15).
  
    78 │ /** One collapsible card per admin command: header = command, body = reply (ADR-0015). */
  > 79 │ export function AdminCard({ command, reply, onToggleCanon, commitResult = null }: AdminCardProps) {
       │                 ^^^^^^^^^
    80 │   const [collapsed, setCollapsed] = useState(false)
    81 │   const primary = command ?? reply
  
  i Please refactor this function to reduce its complexity score from 67 to the max allowed complexity 15.
  

src/components/CampaignExplorer.tsx:28:4 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━

  ! Excessive complexity of 23 detected (max: 15).
  
    26 │   onEntitySelect,
    27 │   onCombatOpen,
  > 28 │ }) => {
       │    ^^^
    29 │   const [searchQuery, setSearchQuery] = useState('')
    30 │   const [includeRejected, setIncludeRejected] = useState(false)
  
  i Please refactor this function to reduce its complexity score from 23 to the max allowed complexity 15.
  

src/components/CampaignExplorer.tsx:71:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: reloadNotes
  
    69 │   }
    70 │ 
  > 71 │   useEffect(() => {
       │   ^^^^^^^^^
    72 │     setNotes([])
    73 │     setSelectedNoteId(null)
  
  i This dependency is not specified in the hook dependency list.
  
    74 │     setCreatingNote(false)
    75 │     setReferenceCatalog(null)
  > 76 │     reloadNotes()
       │     ^^^^^^^^^^^
    77 │   }, [sessionId])
    78 │ 
  

src/components/CampaignExplorer.tsx:71:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: sessionId
  
    69 │   }
    70 │ 
  > 71 │   useEffect(() => {
       │   ^^^^^^^^^
    72 │     setNotes([])
    73 │     setSelectedNoteId(null)
  
  i This dependency can be removed from the list.
  
    75 │     setReferenceCatalog(null)
    76 │     reloadNotes()
  > 77 │   }, [sessionId])
       │       ^^^^^^^^^
    78 │ 
    79 │   const nodes = useMemo(
  

src/components/CombatTracker.tsx:308:33 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    306 │               type="button"
    307 │               className="ghost"
  > 308 │               onClick={async () => {
        │                                 ^^^
    309 │                 setBusy(true)
    310 │                 try {
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

src/components/CombatTracker.tsx:43:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: onActiveChange
  
    41 │   const [loadVersion, setLoadVersion] = useState(0)
    42 │ 
  > 43 │   useEffect(() => {
       │   ^^^^^^^^^
    44 │     if (!sessionId) {
    45 │       if (onActiveChange) onActiveChange(false)
  
  i This dependency is not specified in the hook dependency list.
  
    51 │     setEncounter(null)
    52 │     setSetup([])
  > 53 │     if (onActiveChange) onActiveChange(false)
       │                         ^^^^^^^^^^^^^^
    54 │     void getEncounter(sessionId)
    55 │       .then((value) => {
  
  i This dependency is not specified in the hook dependency list.
  
    51 │     setEncounter(null)
    52 │     setSetup([])
  > 53 │     if (onActiveChange) onActiveChange(false)
       │         ^^^^^^^^^^^^^^
    54 │     void getEncounter(sessionId)
    55 │       .then((value) => {
  
  i This dependency is not specified in the hook dependency list.
  
    43 │   useEffect(() => {
    44 │     if (!sessionId) {
  > 45 │       if (onActiveChange) onActiveChange(false)
       │                           ^^^^^^^^^^^^^^
    46 │       return
    47 │     }
  
  i This dependency is not specified in the hook dependency list.
  
    43 │   useEffect(() => {
    44 │     if (!sessionId) {
  > 45 │       if (onActiveChange) onActiveChange(false)
       │           ^^^^^^^^^^^^^^
    46 │       return
    47 │     }
  
  i This dependency is not specified in the hook dependency list.
  
    62 │         if (mounted) {
    63 │           setEncounter(null)
  > 64 │           if (onActiveChange) onActiveChange(false)
       │                               ^^^^^^^^^^^^^^
    65 │           setLoadError(error instanceof Error ? error.message : 'Failed to load encounter')
    66 │           setLoadState('error')
  
  i This dependency is not specified in the hook dependency list.
  
    62 │         if (mounted) {
    63 │           setEncounter(null)
  > 64 │           if (onActiveChange) onActiveChange(false)
       │               ^^^^^^^^^^^^^^
    65 │           setLoadError(error instanceof Error ? error.message : 'Failed to load encounter')
    66 │           setLoadState('error')
  

src/components/CombatTracker.tsx:43:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: loadVersion
  
    41 │   const [loadVersion, setLoadVersion] = useState(0)
    42 │ 
  > 43 │   useEffect(() => {
       │   ^^^^^^^^^
    44 │     if (!sessionId) {
    45 │       if (onActiveChange) onActiveChange(false)
  
  i This dependency can be removed from the list.
  
    70 │       mounted = false
    71 │     }
  > 72 │   }, [sessionId, loadVersion])
       │                  ^^^^^^^^^^^
    73 │ 
    74 │   useEffect(() => {
  

src/components/Composer.tsx:152:36 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    150 │         </p>
    151 │         <ol className="plan-steps">
  > 152 │           {steps.map((step, index) => (
        │                                    ^^^
    153 │             <li key={`${step.kind}-${index}`} className="plan-step">
    154 │               <div className="plan-step-heading">
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

src/components/Composer.tsx:305:69 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 24 detected (max: 15).
  
    303 │   }
    304 │ 
  > 305 │   const handleKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
        │                                                                     ^^^
    306 │     if (mode !== 'chat') return
    307 │     if (open) {
  
  i Please refactor this function to reduce its complexity score from 24 to the max allowed complexity 15.
  

src/components/Composer.tsx:236:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 50 detected (max: 15).
  
    234 │ }
    235 │ 
  > 236 │ export function Composer({
        │                 ^^^^^^^^
    237 │   mode,
    238 │   draft,
  
  i Please refactor this function to reduce its complexity score from 50 to the max allowed complexity 15.
  

src/components/Composer.tsx:279:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: query
  
    277 │   }, [mode, query, tools])
    278 │ 
  > 279 │   useEffect(() => setActiveIndex(0), [query])
        │   ^^^^^^^^^
    280 │   useEffect(() => {
    281 │     if (dismissedFor !== null && draft !== dismissedFor) setDismissedFor(null)
  
  i This dependency can be removed from the list.
  
    277 │   }, [mode, query, tools])
    278 │ 
  > 279 │   useEffect(() => setActiveIndex(0), [query])
        │                                       ^^^^^
    280 │   useEffect(() => {
    281 │     if (dismissedFor !== null && draft !== dismissedFor) setDismissedFor(null)
  

src/components/NewCampaignModal.tsx:89:35 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    87 │   }
    88 │ 
  > 89 │   const handleGenerate = async () => {
       │                                   ^^^
    90 │     if (generating || starting || locked) return
    91 │     const brief = prompt
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

src/components/NewCampaignModal.tsx:113:48 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    111 │   }
    112 │ 
  > 113 │   const handleStart = async (event: FormEvent) => {
        │                                                ^^^
    114 │     event.preventDefault()
    115 │     if (starting || generating || !prompt.trim()) {
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

src/components/NewCampaignModal.tsx:18:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━

  ! Excessive complexity of 20 detected (max: 15).
  
    16 │ const SELECTION_MAX = 12
    17 │ 
  > 18 │ export function NewCampaignModal({
       │                 ^^^^^^^^^^^^^^^^
    19 │   open,
    20 │   character,
  
  i Please refactor this function to reduce its complexity score from 20 to the max allowed complexity 15.
  

src/components/NewCampaignModal.tsx:58:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: onClose
  
    56 │   }, [open])
    57 │ 
  > 58 │   useEffect(() => {
       │   ^^^^^^^^^
    59 │     if (!open) return
    60 │     const handleKeyDown = (event: KeyboardEvent) => {
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    63 │     document.addEventListener('keydown', handleKeyDown)
    64 │     return () => document.removeEventListener('keydown', handleKeyDown)
  > 65 │   }, [open, onClose])
       │             ^^^^^^^
    66 │ 
    67 │   if (!open) return null
  

src/components/ReferenceBrowser.tsx:10:89 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━

  ! Excessive complexity of 19 detected (max: 15).
  
     8 │ }
     9 │ 
  > 10 │ export const ReferenceBrowser: React.FC<ReferenceBrowserProps> = ({ catalog, onClose }) => {
       │                                                                                         ^^^
    11 │   const [rules, setRules] = useState<Rule[]>([])
    12 │   const [creatures, setCreatures] = useState<Creature[]>([])
  
  i Please refactor this function to reduce its complexity score from 19 to the max allowed complexity 15.
  

src/components/ReferenceBrowser.tsx:30:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: reload
  
    28 │   }
    29 │ 
  > 30 │   useEffect(() => {
       │   ^^^^^^^^^
    31 │     setQuery('')
    32 │     reload()
  
  i This dependency is not specified in the hook dependency list.
  
    30 │   useEffect(() => {
    31 │     setQuery('')
  > 32 │     reload()
       │     ^^^^^^
    33 │   }, [catalog])
    34 │ 
  

src/components/ReferenceBrowser.tsx:30:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: catalog
  
    28 │   }
    29 │ 
  > 30 │   useEffect(() => {
       │   ^^^^^^^^^
    31 │     setQuery('')
    32 │     reload()
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    31 │     setQuery('')
    32 │     reload()
  > 33 │   }, [catalog])
       │       ^^^^^^^
    34 │ 
    35 │   const entries = useMemo(() => {
  

src/App.tsx:231:27 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 37 detected (max: 15).
  
    229 │     }
    230 │     const operationSession = sessionId;
  > 231 │     const run = (async () => {
        │                           ^^^
    232 │       while (true) {
    233 │         const server = turnDraftRef.current;
  
  i Please refactor this function to reduce its complexity score from 37 to the max allowed complexity 15.
  

src/App.tsx:292:28 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 28 detected (max: 15).
  
    290 │     let mounted = true;
    291 │ 
  > 292 │     const start = async () => {
        │                            ^^^
    293 │       try {
    294 │         const intel = await getIntelStatus();
  
  i Please refactor this function to reduce its complexity score from 28 to the max allowed complexity 15.
  

src/App.tsx:384:33 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 42 detected (max: 15).
  
    382 │         if (narrationIdentityRef.current) setNarrationUnavailable(true);
    383 │       },
  > 384 │       onEvent: (event: WsEvent) => {
        │                                 ^^^
    385 │         if (!mounted) return;
    386 │         if (event.type === "snapshot") {
  
  i Please refactor this function to reduce its complexity score from 42 to the max allowed complexity 15.
  

src/App.tsx:529:44 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 23 detected (max: 15).
  
    527 │   }, [enqueueNarration]);
    528 │ 
  > 529 │   const submitDraft = useCallback(async () => {
        │                                            ^^^
    530 │     if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    531 │     actionInFlightRef.current = true;
  
  i Please refactor this function to reduce its complexity score from 23 to the max allowed complexity 15.
  

src/App.tsx:619:44 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    617 │   }, [adoptTurnDraft, saveDraftNow, sessionId]);
    618 │ 
  > 619 │   const previewTurn = useCallback(async () => {
        │                                            ^^^
    620 │     if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    621 │     actionInFlightRef.current = true;
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

src/App.tsx:647:43 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    645 │   }, [adoptTurnDraft, saveDraftNow, sessionId]);
    646 │ 
  > 647 │   const cancelTurn = useCallback(async () => {
        │                                           ^^^
    648 │     if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    649 │     actionInFlightRef.current = true;
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

src/App.tsx:686:44 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    684 │   }, [adoptTurnDraft, saveDraftNow, sessionId]);
    685 │ 
  > 686 │   const restartTurn = useCallback(async () => {
        │                                            ^^^
    687 │     if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    688 │     actionInFlightRef.current = true;
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

src/App.tsx:289:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: activeCharacterId
  
    288 │   // Bootstrap: intel status, then restore the stored session or create a new one.
  > 289 │   useEffect(() => {
        │   ^^^^^^^^^
    290 │     let mounted = true;
    291 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    312 │         const session = await createSession(
  > 313 │           sendableHero(roster, activeCharacterId),
        │                                ^^^^^^^^^^^^^^^^^
    314 │         );
    315 │         if (!mounted) return;
  
  i Either include it or remove the dependency array
  

src/App.tsx:289:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: roster
  
    288 │   // Bootstrap: intel status, then restore the stored session or create a new one.
  > 289 │   useEffect(() => {
        │   ^^^^^^^^^
    290 │     let mounted = true;
    291 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    312 │         const session = await createSession(
  > 313 │           sendableHero(roster, activeCharacterId),
        │                        ^^^^^^
    314 │         );
    315 │         if (!mounted) return;
  
  i Either include it or remove the dependency array
  

src/App.tsx:529:23 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: adoptTurnDraft
  
    527 │   }, [enqueueNarration]);
    528 │ 
  > 529 │   const submitDraft = useCallback(async () => {
        │                       ^^^^^^^^^^^
    530 │     if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    531 │     actionInFlightRef.current = true;
  
  i This dependency can be removed from the list.
  
    575 │       setTurnInFlight(false);
    576 │     }
  > 577 │   }, [adoptTurnDraft, saveDraftNow, sessionId, enqueueNarration]);
        │       ^^^^^^^^^^^^^^
    578 │ 
    579 │   const changeComposerDraft = useCallback((value: string) => {
  

src/App.tsx:608:26 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: adoptTurnDraft
  
    606 │   }, [saveDraftNow, sessionId, turnLocked]);
    607 │ 
  > 608 │   const retryDraftSave = useCallback(async () => {
        │                          ^^^^^^^^^^^
    609 │     if (!sessionId) return;
    610 │     setErrorText("");
  
  i This dependency can be removed from the list.
  
    615 │       setErrorText(error instanceof Error ? error.message : "Draft retry failed");
    616 │     }
  > 617 │   }, [adoptTurnDraft, saveDraftNow, sessionId]);
        │       ^^^^^^^^^^^^^^
    618 │ 
    619 │   const previewTurn = useCallback(async () => {
  

src/components/NarrativeLog.tsx:92:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━

  ! Excessive complexity of 33 detected (max: 15).
  
    90 │ }
    91 │ 
  > 92 │ function Bubble({
       │          ^^^^^^
    93 │   message,
    94 │   entities,
  
  i Please refactor this function to reduce its complexity score from 33 to the max allowed complexity 15.
  

src/components/NarrativeLog.tsx:374:47 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━

  ! Excessive complexity of 18 detected (max: 15).
  
    372 │   const replies = useMemo(() => replyIndex(messages), [messages])
    373 │ 
  > 374 │   const { visible, hiddenCount } = useMemo(() => {
        │                                               ^^^
    375 │     if (activeView === 'admin') {
    376 │       return { visible: messages, hiddenCount: 0 }
  
  i Please refactor this function to reduce its complexity score from 18 to the max allowed complexity 15.
  

src/components/NarrativeLog.tsx:587:31 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━

  ! Excessive complexity of 27 detected (max: 15).
  
    585 │         <p className="empty-state">The table is quiet. Use /narrate to describe your first move.</p>
    586 │       ) : (
  > 587 │         visible.map((message) => {
        │                               ^^^
    588 │           if (isAdmin(message)) {
    589 │             if (message.role === 'user') {
  
  i Please refactor this function to reduce its complexity score from 27 to the max allowed complexity 15.
  

src/components/NarrativeLog.tsx:332:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    330 │ }
    331 │ 
  > 332 │ export function NarrativeLog({
        │                 ^^^^^^^^^^^^
    333 │   messages: all,
    334 │   entities,
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

src/components/NarrativeLog.tsx:499:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: dismissEntityCard
  
    497 │   }, [activeMark])
    498 │ 
  > 499 │   useEffect(() => {
        │   ^^^^^^^^^
    500 │     const handlePointerDown = (event: PointerEvent) => {
    501 │       const target = event.target as Node
  
  i This dependency is not specified in the hook dependency list.
  
    502 │       if (activeMark?.trigger.contains(target)) return
    503 │       if (cardRef.current?.contains(target)) return
  > 504 │       dismissEntityCard(false)
        │       ^^^^^^^^^^^^^^^^^
    505 │     }
    506 │ 
  

src/components/NarrativeLog.tsx:513:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: cancelEntityLeave
  
    511 │   }, [activeMark])
    512 │ 
  > 513 │   useEffect(() => {
        │   ^^^^^^^^^
    514 │     const handleKeyDown = (event: KeyboardEvent) => {
    515 │       const current = activeMarkRef.current
  
  i This dependency is not specified in the hook dependency list.
  
    515 │       const current = activeMarkRef.current
    516 │       if (event.key === 'Escape' && current) {
  > 517 │         cancelEntityLeave()
        │         ^^^^^^^^^^^^^^^^^
    518 │         const trigger = current.trigger
    519 │         activeMarkRef.current = null
  
  i Either include it or remove the dependency array
  

src/components/NarrativeLog.tsx:532:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: visible, isSending
  
    530 │   }, [])
    531 │ 
  > 532 │   useEffect(() => {
        │   ^^^^^^^^^
    533 │     if (typeof logRef.current?.scrollTo === 'function') {
    534 │       logRef.current.scrollTo({ top: logRef.current.scrollHeight })
  
  i This dependency can be removed from the list.
  
    534 │       logRef.current.scrollTo({ top: logRef.current.scrollHeight })
    535 │     }
  > 536 │   }, [visible, isSending])
        │       ^^^^^^^
    537 │ 
    538 │   return (
  
  i Outer scope values aren't valid dependencies because mutating them doesn't re-render the component.
  
    534 │       logRef.current.scrollTo({ top: logRef.current.scrollHeight })
    535 │     }
  > 536 │   }, [visible, isSending])
        │                ^^^^^^^^^
    537 │ 
    538 │   return (
  

src/components/character/CharacterRosterModal.tsx:10:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 25 detected (max: 15).
  
     8 │ }
     9 │ 
  > 10 │ export function CharacterRosterModal({ open, onClose }: CharacterRosterModalProps) {
       │                 ^^^^^^^^^^^^^^^^^^^^
    11 │   const [characters, setCharacters] = useState<CharacterResp[] | null>(null)
    12 │   const [loading, setLoading] = useState(false)
  
  i Please refactor this function to reduce its complexity score from 25 to the max allowed complexity 15.
  

src/components/character/CharacterRosterModal.tsx:43:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook does not specify all of its dependencies: loadCharacters
  
    41 │   }
    42 │ 
  > 43 │   useEffect(() => {
       │   ^^^^^^^^^
    44 │     if (!open) {
    45 │       loadedForOpen.current = false
  
  i This dependency is not specified in the hook dependency list.
  
    55 │     if (loadedForOpen.current) return
    56 │     loadedForOpen.current = true
  > 57 │     void loadCharacters()
       │          ^^^^^^^^^^^^^^
    58 │     // The closed-to-open transition is the only automatic reload trigger.
    59 │     // eslint-disable-next-line react-hooks/exhaustive-deps
  

src/components/WorldBuilderModal.tsx:255:59 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 25 detected (max: 15).
  
    253 │   }
    254 │ 
  > 255 │   const handleFormSubmit = async (event: React.FormEvent) => {
        │                                                           ^^^
    256 │     event.preventDefault()
    257 │     setErrorMsg(null)
  
  i Please refactor this function to reduce its complexity score from 25 to the max allowed complexity 15.
  

src/components/WorldBuilderModal.tsx:623:46 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 24 detected (max: 15).
  
    621 │               ) : (
    622 │                 <div className="wb-entity-list">
  > 623 │                   {filteredLore.map((entity) => {
        │                                              ^^^
    624 │                     const isBusy = busyId === entity.id
    625 │                     const isConfirmingDelete = confirmDeleteId === entity.id
  
  i Please refactor this function to reduce its complexity score from 24 to the max allowed complexity 15.
  

src/components/WorldBuilderModal.tsx:90:4 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━

  ! Excessive complexity of 43 detected (max: 15).
  
    88 │   onClose,
    89 │   onEntitiesChange,
  > 90 │ }) => {
       │    ^^^
    91 │   const [activeTab, setActiveTab] = useState<ActiveTab>('canon')
    92 │   const [searchQuery, setSearchQuery] = useState('')
  
  i Please refactor this function to reduce its complexity score from 43 to the max allowed complexity 15.
  

src/components/WorldBuilderModal.tsx:109:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: entities.some
  
    107 │   const [errorMsg, setErrorMsg] = useState<string | null>(null)
    108 │ 
  > 109 │   useEffect(() => {
        │   ^^^^^^^^^
    110 │     if (!open) return
    111 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    110 │     if (!open) return
    111 │ 
  > 112 │     const hasPending = entities.some((e) => e.status === 'pending')
        │                        ^^^^^^^^^^^^^
    113 │     setActiveTab(hasPending ? 'discoveries' : 'canon')
    114 │     setFormState(null)
  

src/components/WorldBuilderModal.tsx:109:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: onEntitiesChange
  
    107 │   const [errorMsg, setErrorMsg] = useState<string | null>(null)
    108 │ 
  > 109 │   useEffect(() => {
        │   ^^^^^^^^^
    110 │     if (!open) return
    111 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    120 │       .then((res) => {
    121 │         if (cancelled) return
  > 122 │         onEntitiesChange(res.entities)
        │         ^^^^^^^^^^^^^^^^
    123 │         if (!hasPending && res.entities.some((e) => e.status === 'pending')) {
    124 │           setActiveTab('discoveries')
  

src/components/WorldBuilderModal.tsx:153:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: entities.find
  
    151 │   }, [open, formState, onClose])
    152 │ 
  > 153 │   useEffect(() => {
        │   ^^^^^^^^^
    154 │     if (!open || !focusEntityId) return
    155 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    154 │     if (!open || !focusEntityId) return
    155 │ 
  > 156 │     const matchingEntity = entities.find((entity) => entity.id === focusEntityId)
        │                            ^^^^^^^^^^^^^
    157 │     if (matchingEntity) {
    158 │       setActiveTab(matchingEntity.status === 'pending' ? 'discoveries' : 'canon')
  

src/components/WorldBuilderModal.tsx:153:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: entities.some
  
    151 │   }, [open, formState, onClose])
    152 │ 
  > 153 │   useEffect(() => {
        │   ^^^^^^^^^
    154 │     if (!open || !focusEntityId) return
    155 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    160 │     } else {
    161 │       setFormState(null)
  > 162 │       setActiveTab(entities.some((entity) => entity.status === 'pending')
        │                    ^^^^^^^^^^^^^
    163 │         ? 'discoveries'
    164 │         : 'canon')
  

src/components/WorldBuilderModal.tsx:153:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━━━━━

  ! This hook does not specify all of its dependencies: onFocusCleared
  
    151 │   }, [open, formState, onClose])
    152 │ 
  > 153 │   useEffect(() => {
        │   ^^^^^^^^^
    154 │     if (!open || !focusEntityId) return
    155 │ 
  
  i This dependency is not specified in the hook dependency list.
  
    164 │         : 'canon')
    165 │     }
  > 166 │     onFocusCleared?.()
        │     ^^^^^^^^^^^^^^
    167 │   }, [open, focusEntityId])
    168 │ 
  

src/components/character/wizard/ConsequenceSelector.tsx:23:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 22 detected (max: 15).
  
    21 │   | { kind: 'no-parent' }
    22 │ 
  > 23 │ export function ConsequenceSelector({
       │                 ^^^^^^^^^^^^^^^^^^^
    24 │   label,
    25 │   selectedId,
  
  i Please refactor this function to reduce its complexity score from 22 to the max allowed complexity 15.
  

src/components/character/wizard/ConsequenceSelector.tsx:40:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: attempt
  
    38 │   )
    39 │ 
  > 40 │   useEffect(() => {
       │   ^^^^^^^^^
    41 │     if (filter === 'subclasses' && !parentId) {
    42 │       setState({ kind: 'no-parent' })
  
  i This dependency can be removed from the list.
  
    73 │       active = false
    74 │     }
  > 75 │   }, [attempt, filter, load, parentId])
       │       ^^^^^^^
    76 │ 
    77 │   const catalogOptions = state.kind === 'success' || state.kind === 'loading' || state.kind === 'error'
  

src/components/character/wizard/CharacterWizard.tsx:67:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━

  ! Excessive complexity of 26 detected (max: 15).
  
    65 │ ])
    66 │ 
  > 67 │ function validationErrors(character: Character): string[] {
       │          ^^^^^^^^^^^^^^^^
    68 │   const errors: string[] = []
    69 │   const required = (path: string, value: string, max?: number) => {
  
  i Please refactor this function to reduce its complexity score from 26 to the max allowed complexity 15.
  

src/components/character/wizard/CharacterWizard.tsx:330:3 lint/correctness/useExhaustiveDependencies ━━━━━━━━━━

  ! This hook specifies more dependencies than necessary: stepIndex
  
    328 │   const headingRef = useRef<HTMLHeadingElement>(null)
    329 │ 
  > 330 │   useEffect(() => {
        │   ^^^^^^^^^
    331 │     headingRef.current?.focus()
    332 │   }, [stepIndex])
  
  i This dependency can be removed from the list.
  
    330 │   useEffect(() => {
    331 │     headingRef.current?.focus()
  > 332 │   }, [stepIndex])
        │       ^^^^^^^^^
    333 │ 
    334 │   useEffect(() => {
  

src/lib/character.ts:272:17 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 28 detected (max: 15).
  
    270 │   isObject(value) && hasString(value, 'updated_at')
    271 │ 
  > 272 │ export function isCharacter(value: unknown): value is Character {
        │                 ^^^^^^^^^^^
    273 │   if (!isObject(value) || !hasString(value, 'updated_at') || !hasString(value, 'id')) return false
    274 │   if (
  
  i Please refactor this function to reduce its complexity score from 28 to the max allowed complexity 15.
  

src/lib/manualWorldPin.ts:45:10 lint/complexity/noExcessiveCognitiveComplexity ━━━━━━━━━━━━━━━━━━━━━

  ! Excessive complexity of 17 detected (max: 15).
  
    43 │ }
    44 │ 
  > 45 │ function boundedNotes(narration: string, selection: string): string {
       │          ^^^^^^^^^^^^
    46 │   const ranges = sentenceRanges(narration)
    47 │   const selectionIndex = narration.indexOf(selection)
  
  i Please refactor this function to reduce its complexity score from 17 to the max allowed complexity 15.
  

Checked 114 files in 32ms. No fixes applied.
Found 52 warnings.
Classification: analyzer-complete
```

## Dependency-cruiser frontend graph

```text

  warn no-orphans: frontend/src/types.ts
    -

  warn no-orphans: frontend/src/lib/streaming.ts
    -

  warn no-orphans: frontend/src/lib/preferences.ts
    -

  warn no-orphans: frontend/src/lib/entityCard.ts
    -

  warn no-orphans: frontend/src/lib/config.ts
    -

  warn no-orphans: frontend/src/components/character/wizard/ConsequenceTile.tsx
    -


x 6 dependency violations (0 errors, 6 warnings). 171 modules, 286 dependencies cruised.

Classification: analyzer-complete
```

## Wallace stylesheet metrics

```text
───────────────────────────────────────────────────────────
Lines of Code │ Filesize │ Rules │ Selectors │ Declarations
34            │ 2.4KB    │ 0     │ 0         │ 0
───────────────────────────────────────────────────────────

Comments                    127B    (5 items)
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
@import                       33           33       100.0%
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

frontend/src/styles/consequence-tiles.css
    8:1  ✖  Expected selector ".consequence-selector" to come before selector ".wizard-step-fields > .consequence-selector"  no-descending-specificity
  136:1  ✖  Expected selector ".consequence-tile:focus-visible" to come before selector ".consequence-tile:hover:enabled"    no-descending-specificity
  143:1  ✖  Expected selector ".consequence-tile:disabled" to come before selector ".consequence-tile:hover:enabled"         no-descending-specificity

frontend/src/styles/character-wizard.css
    7:1  ✖  Expected ".modal.creator:has(.character-wizard) > .modal-scroll" to have a specificity no more than "0,3,0"                                                                                                                                   selector-max-specificity
  135:1  ✖  Expected ".wizard-step-fields .form-field:has(input[type="checkbox"])" to have a specificity no more than "0,3,0"                                                                                                                             selector-max-specificity
  146:1  ✖  Expected ".wizard-step-fields .form-field:has(input[type="checkbox"]) > input" to have a specificity no more than "0,3,0"                                                                                                                     selector-max-specificity
  151:1  ✖  Expected ".wizard-step-fields .form-field:has(input[type="checkbox"]) > span" to have a specificity no more than "0,3,0"                                                                                                                      selector-max-specificity
  228:1  ✖  Expected selector ":is(   .wizard-collection,   .wizard-list,   .wizard-map,   .wizard-collection-item ) > button" to come before selector ":is(   .wizard-collection-item,   .wizard-list > div,   .wizard-map > div ) > button:last-child"  no-descending-specificity
  237:1  ✖  Expected selector ".character-wizard button:disabled" to come before selector ":is(   .wizard-collection-item,   .wizard-list > div,   .wizard-map > div ) > button:last-child"                                                               no-descending-specificity
  260:3  ✖  Expected ".modal-backdrop:has(> .modal.creator:has(.character-wizard))" to have a specificity no more than "0,3,0"                                                                                                                            selector-max-specificity
  277:3  ✖  Expected selector ".wizard-step-fields" to come before selector ".character-wizard[data-step] .wizard-step-fields"                                                                                                                            no-descending-specificity
  306:3  ✖  Expected ".modal-backdrop:has(> .modal.creator:has(.character-wizard))" to have a specificity no more than "0,3,0"                                                                                                                            selector-max-specificity

✖ 12 problems (12 errors, 0 warnings)

Classification: tool-error
```

## JSCPD duplication

```text
Clone found (css):
 - [1m[32mfrontend/src/styles/components/narrative-log.corrections.css[39m[22m [70:2 - 81:7] (11 lines, 95 tokens)
   [1m[32mfrontend/src/styles/components/narrative-log.composer.css[39m[22m [17:2 - 28:7]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [377:2 - 387:7] (10 lines, 91 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [315:5 - 326:6]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx[39m[22m [240:37 - 255:55] (15 lines, 113 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/wizard/ConsequenceSelector.test.tsx[39m[22m [23:22 - 38:65] (15 lines, 113 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/wizard/ConsequenceSelector.test.tsx[39m[22m [158:2 - 169:33] (11 lines, 76 tokens)
   [1m[32mfrontend/src/components/character/wizard/ConsequenceSelector.test.tsx[39m[22m [126:2 - 138:37]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/wizard/ConsequenceTile.test.tsx[39m[22m [7:18 - 22:79] (15 lines, 113 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/CharacterCreator.test.tsx[39m[22m [9:1 - 19:2] (10 lines, 97 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [9:1 - 20:2]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/CharacterCreator.test.tsx[39m[22m [19:2 - 56:3] (37 lines, 283 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [22:5 - 59:6]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/CharacterCreator.test.tsx[39m[22m [132:19 - 145:3] (13 lines, 106 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 136:2]

Clone found (tsx):
 - [1m[32mfrontend/src/components/character/CharacterCreator.test.tsx[39m[22m [277:10 - 292:71] (15 lines, 188 tokens)
   [1m[32mfrontend/src/components/character/CharacterCreator.test.tsx[39m[22m [211:9 - 227:71]

Clone found (tsx):
 - [1m[32mfrontend/src/components/AboutModel.test.tsx[39m[22m [16:13 - 29:16] (13 lines, 108 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 145:17]

Clone found (javascript):
 - [1m[32mfrontend/src/components/Composer.test.tsx[39m[22m [45:14 - 125:2] (80 lines, 923 tokens)
   [1m[32mfrontend/src/components/Composer.test.tsx[39m[22m [26:14 - 45:5]

Clone found (javascript):
 - [1m[32mfrontend/src/components/Composer.test.tsx[39m[22m [45:2 - 165:6] (120 lines, 1314 tokens)
   [1m[32mfrontend/src/components/Composer.test.tsx[39m[22m [45:8 - 45:5]

Clone found (tsx):
 - [1m[32mfrontend/src/components/CombatTracker.test.tsx[39m[22m [94:13 - 106:2] (12 lines, 92 tokens)
   [1m[32mfrontend/src/components/CombatTracker.test.tsx[39m[22m [47:15 - 59:10]

Clone found (tsx):
 - [1m[32mfrontend/src/components/CombatTracker.test.tsx[39m[22m [123:8 - 141:6] (18 lines, 107 tokens)
   [1m[32mfrontend/src/components/CombatTracker.test.tsx[39m[22m [59:10 - 77:6]

Clone found (javascript):
 - [1m[32mfrontend/src/components/EntityCard.test.tsx[39m[22m [65:7 - 83:5] (18 lines, 201 tokens)
   [1m[32mfrontend/src/components/EntityCard.test.tsx[39m[22m [52:2 - 78:7]

Clone found (tsx):
 - [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [43:19 - 58:68] (15 lines, 113 tokens)
   [1m[32mfrontend/src/components/character/wizard/CharacterWizard.test.tsx[39m[22m [123:18 - 138:86]

Clone found (tsx):
 - [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [113:5 - 128:20] (15 lines, 115 tokens)
   [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [81:2 - 96:30]

Clone found (tsx):
 - [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [169:5 - 198:16] (29 lines, 178 tokens)
   [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [81:2 - 96:30]

Clone found (tsx):
 - [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [212:2 - 229:7] (17 lines, 120 tokens)
   [1m[32mfrontend/src/components/NewCampaignModal.test.tsx[39m[22m [111:2 - 128:9]

Clone found (typescript):
 - [1m[32mfrontend/src/lib/api.test.ts[39m[22m [241:2 - 269:3] (28 lines, 217 tokens)
   [1m[32mfrontend/src/components/character/wizard/catalogAdapters.test.ts[39m[22m [87:2 - 115:7]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [133:6 - 159:3] (26 lines, 188 tokens)
   [1m[32mfrontend/src/components/character/CharacterRosterModal.test.tsx[39m[22m [44:4 - 70:2]

Clone found (tsx):
 - [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [217:2 - 244:6] (27 lines, 162 tokens)
   [1m[32mfrontend/src/components/character/CharacterRosterModal.test.tsx[39m[22m [170:7 - 197:9]

Clone found (tsx):
 - [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [152:2 - 164:6] (12 lines, 122 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [133:2 - 145:5]

Clone found (tsx):
 - [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [413:14 - 426:9] (13 lines, 170 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [383:12 - 198:18]

Clone found (tsx):
 - [1m[32mfrontend/src/App.newCampaign.test.tsx[39m[22m [25:2 - 43:28] (18 lines, 164 tokens)
   [1m[32mfrontend/src/App.characterRoster.test.tsx[39m[22m [32:2 - 50:42]

Clone found (tsx):
 - [1m[32mfrontend/src/App.newCampaign.test.tsx[39m[22m [52:1 - 62:6] (10 lines, 237 tokens)
   [1m[32mfrontend/src/App.turnLifecycle.test.tsx[39m[22m [36:2 - 81:3]

Clone found (python):
 - [1m[32mtests/test_session_character_api.py[39m[22m [16:6 - 28:15] (12 lines, 90 tokens)
   [1m[32mtests/test_character_section.py[39m[22m [18:2 - 30:2]

Clone found (python):
 - [1m[32mtests/test_turn_commit_workflow.py[39m[22m [405:12 - 416:15] (11 lines, 83 tokens)
   [1m[32mtests/test_turn_commit_workflow.py[39m[22m [350:13 - 361:14]

Clone found (python):
 - [1m[32mtests/test_inference_streaming.py[39m[22m [392:64 - 424:2] (32 lines, 303 tokens)
   [1m[32mtests/test_inference_streaming.py[39m[22m [335:63 - 367:11]

Clone found (python):
 - [1m[32mtests/test_session_character_store.py[39m[22m [12:1 - 29:7] (17 lines, 151 tokens)
   [1m[32mtests/test_world_injection.py[39m[22m [24:1 - 42:4]

Clone found (python):
 - [1m[32mtests/test_turn_audit_characterization.py[39m[22m [37:14 - 72:2] (35 lines, 234 tokens)
   [1m[32mtests/test_turn_commit_workflow.py[39m[22m [128:6 - 165:2]

Clone found (python):
 - [1m[32mtests/test_turn_store.py[39m[22m [240:9 - 254:30] (14 lines, 108 tokens)
   [1m[32mtests/test_session_character_store.py[39m[22m [217:5 - 231:33]

Clone found (python):
 - [1m[32mtests/test_turn_store.py[39m[22m [384:25 - 396:33] (12 lines, 93 tokens)
   [1m[32mtests/test_session_character_store.py[39m[22m [219:18 - 231:33]

Clone found (python):
 - [1m[32mtests/test_action_economy_store.py[39m[22m [16:9 - 37:2] (21 lines, 146 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [86:2 - 108:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_store.py[39m[22m [178:10 - 192:2] (14 lines, 95 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [94:7 - 38:13]

Clone found (python):
 - [1m[32mtests/test_action_economy_store.py[39m[22m [299:2 - 332:2] (33 lines, 223 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [86:2 - 48:2]

Clone found (python):
 - [1m[32mtests/test_reference_classes_loader.py[39m[22m [16:1 - 44:6] (28 lines, 108 tokens)
   [1m[32mtests/test_reference_classes_route.py[39m[22m [6:1 - 34:75]

Clone found (python):
 - [1m[32mtests/test_inference_reply.py[39m[22m [198:25 - 210:51] (12 lines, 128 tokens)
   [1m[32mtests/test_inference_reply.py[39m[22m [84:7 - 96:35]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [34:1 - 44:62] (10 lines, 99 tokens)
   [1m[32mtests/test_session_character_api.py[39m[22m [63:1 - 73:52]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [150:7 - 165:2] (15 lines, 104 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [94:7 - 39:3]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [263:2 - 288:12] (25 lines, 145 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [210:2 - 233:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [318:9 - 333:15] (15 lines, 96 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [195:2 - 210:18]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [333:13 - 347:7] (14 lines, 92 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [211:17 - 224:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [406:69 - 430:12] (24 lines, 165 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [140:67 - 38:13]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [428:3 - 482:14] (54 lines, 360 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [171:2 - 224:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_package.py[39m[22m [497:17 - 557:9] (60 lines, 406 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [288:2 - 226:9]

Clone found (python):
 - [1m[32mtests/test_turn_commit_adjudication.py[39m[22m [109:2 - 120:7] (11 lines, 85 tokens)
   [1m[32mtests/test_turn_commit_adjudication.py[39m[22m [72:2 - 83:9]

Clone found (python):
 - [1m[32mtests/test_store_migration.py[39m[22m [76:14 - 93:13] (17 lines, 143 tokens)
   [1m[32mtests/test_world_injection.py[39m[22m [25:9 - 42:17]

Clone found (python):
 - [1m[32mtests/test_store_migration.py[39m[22m [225:2 - 235:13] (10 lines, 88 tokens)
   [1m[32mtests/test_store_migration.py[39m[22m [200:5 - 210:12]

Clone found (python):
 - [1m[32mtests/test_repos_sessions_messages.py[39m[22m [24:2 - 49:7] (25 lines, 142 tokens)
   [1m[32mtests/test_repos_turns_world.py[39m[22m [32:9 - 57:7]

Clone found (python):
 - [1m[32mtests/test_open5e_attribution.py[39m[22m [49:4 - 62:4] (13 lines, 108 tokens)
   [1m[32mtests/test_ingest_open5e.py[39m[22m [38:2 - 50:2]

Clone found (python):
 - [1m[32mtests/test_repo_helpers.py[39m[22m [686:2 - 702:5] (16 lines, 119 tokens)
   [1m[32mtests/test_repo_helpers.py[39m[22m [664:2 - 680:9]

Clone found (python):
 - [1m[32mtests/test_narrative_only_prompt.py[39m[22m [84:6 - 94:15] (10 lines, 88 tokens)
   [1m[32mtests/test_narrative_only_prompt.py[39m[22m [63:8 - 73:9]

Clone found (python):
 - [1m[32mtests/test_narrative_only_prompt.py[39m[22m [131:1 - 142:4] (11 lines, 96 tokens)
   [1m[32mtests/test_world_injection.py[39m[22m [55:1 - 66:6]

Clone found (python):
 - [1m[32mtests/test_narrative_only_prompt.py[39m[22m [210:49 - 220:5] (10 lines, 79 tokens)
   [1m[32mtests/test_narrative_only_prompt.py[39m[22m [171:59 - 182:20]

Clone found (python):
 - [1m[32mtests/test_slash_dispatch.py[39m[22m [38:5 - 48:8] (10 lines, 87 tokens)
   [1m[32mtests/test_roll.py[39m[22m [19:5 - 29:4]

Clone found (python):
 - [1m[32mtests/test_slash_dispatch.py[39m[22m [202:14 - 221:14] (19 lines, 152 tokens)
   [1m[32mtests/test_slash_dispatch.py[39m[22m [131:4 - 150:8]

Clone found (python):
 - [1m[32mtests/test_campaign_validation.py[39m[22m [51:47 - 61:10] (10 lines, 80 tokens)
   [1m[32mtests/test_campaign_validation.py[39m[22m [41:44 - 50:2]

Clone found (python):
 - [1m[32mtests/test_attack_tool.py[39m[22m [26:1 - 42:6] (16 lines, 97 tokens)
   [1m[32mtests/test_roll.py[39m[22m [13:1 - 29:4]

Clone found (python):
 - [1m[32mtests/test_character_wiring.py[39m[22m [25:5 - 41:2] (16 lines, 147 tokens)
   [1m[32mtests/test_world_injection.py[39m[22m [24:2 - 42:4]

Clone found (python):
 - [1m[32mtests/test_character_wiring.py[39m[22m [52:1 - 63:8] (11 lines, 96 tokens)
   [1m[32mtests/test_world_injection.py[39m[22m [55:1 - 66:6]

Clone found (python):
 - [1m[32mtests/test_character_wiring.py[39m[22m [63:1 - 77:7] (14 lines, 84 tokens)
   [1m[32mtests/test_world_injection.py[39m[22m [81:1 - 95:7]

Clone found (python):
 - [1m[32mtests/test_rules_hybrid_search.py[39m[22m [104:9 - 120:7] (16 lines, 102 tokens)
   [1m[32mtests/test_rules_hybrid_search.py[39m[22m [62:9 - 78:9]

Clone found (python):
 - [1m[32mtests/test_action_economy_resolutions.py[39m[22m [132:5 - 143:10] (11 lines, 88 tokens)
   [1m[32mtests/test_action_economy_resolutions.py[39m[22m [106:5 - 117:5]

Clone found (python):
 - [1m[32mtests/test_ws_session.py[39m[22m [201:19 - 211:5] (10 lines, 80 tokens)
   [1m[32mtests/test_ws_session.py[39m[22m [185:4 - 195:90]

Clone found (python):
 - [1m[32mtests/test_ws_session.py[39m[22m [236:6 - 248:13] (12 lines, 130 tokens)
   [1m[32mtests/test_ws_session.py[39m[22m [214:2 - 226:12]

Clone found (python):
 - [1m[32mtests/test_ws_session.py[39m[22m [662:1 - 687:61] (25 lines, 197 tokens)
   [1m[32mtests/test_message_corrections_api.py[39m[22m [204:1 - 229:58]

Clone found (python):
 - [1m[32mtests/test_action_economy_attack.py[39m[22m [5:1 - 15:10] (10 lines, 99 tokens)
   [1m[32mtests/test_action_economy_store.py[39m[22m [4:1 - 14:6]

Clone found (python):
 - [1m[32mtests/test_action_economy_attack.py[39m[22m [14:11 - 48:6] (34 lines, 223 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [85:5 - 48:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_attack.py[39m[22m [187:12 - 220:18] (33 lines, 228 tokens)
   [1m[32mtests/test_action_economy_attack.py[39m[22m [13:2 - 47:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_attack.py[39m[22m [218:17 - 235:2] (17 lines, 114 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [208:15 - 226:9]

Clone found (python):
 - [1m[32mtests/test_action_economy_resources.py[39m[22m [20:1 - 30:8] (10 lines, 84 tokens)
   [1m[32mtests/test_action_economy_resolutions.py[39m[22m [9:1 - 19:4]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [1:1 - 11:6] (10 lines, 86 tokens)
   [1m[32mtests/test_action_economy_attack.py[39m[22m [3:1 - 12:4]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [8:2 - 21:19] (13 lines, 92 tokens)
   [1m[32mtests/test_action_economy_resources.py[39m[22m [17:2 - 19:68]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [45:3 - 69:12] (24 lines, 168 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [298:3 - 322:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [70:2 - 88:12] (18 lines, 117 tokens)
   [1m[32mtests/test_action_economy_attack.py[39m[22m [236:17 - 254:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [127:2 - 151:3] (24 lines, 165 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [86:2 - 432:3]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [159:3 - 173:11] (14 lines, 90 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [212:3 - 226:9]

Clone found (python):
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [179:2 - 199:3] (20 lines, 143 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [302:3 - 69:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_legacy.py[39m[22m [118:2 - 138:2] (20 lines, 129 tokens)
   [1m[32mtests/test_session_character_api.py[39m[22m [27:2 - 48:2]

Clone found (python):
 - [1m[32mtests/test_canon_prompt.py[39m[22m [16:1 - 34:7] (18 lines, 135 tokens)
   [1m[32mtests/test_narrative_only_prompt.py[39m[22m [124:1 - 66:6]

Clone found (python):
 - [1m[32mtests/test_code_habits_inventory.py[39m[22m [109:5 - 121:7] (12 lines, 86 tokens)
   [1m[32mtests/test_code_habits_inventory.py[39m[22m [86:5 - 99:5]

Clone found (python):
 - [1m[32mtests/test_campaign_setup_narrator.py[39m[22m [22:5 - 40:4] (18 lines, 106 tokens)
   [1m[32mtests/test_character_wiring.py[39m[22m [59:5 - 95:7]

Clone found (python):
 - [1m[32mtests/test_campaign_setup_narrator.py[39m[22m [117:56 - 127:17] (10 lines, 98 tokens)
   [1m[32mtests/test_campaign_setup_narrator.py[39m[22m [40:63 - 50:12]

Clone found (python):
 - [1m[32mtests/test_reference_species_loader.py[39m[22m [126:12 - 138:68] (12 lines, 113 tokens)
   [1m[32mtests/test_reference_species_loader.py[39m[22m [113:4 - 125:64]

Clone found (python):
 - [1m[32mtests/test_roll_character.py[39m[22m [28:1 - 42:84] (14 lines, 103 tokens)
   [1m[32mtests/test_slash_dispatch.py[39m[22m [35:1 - 43:66]

Clone found (python):
 - [1m[32mtests/test_narrate_last_turn.py[39m[22m [54:1 - 67:10] (13 lines, 102 tokens)
   [1m[32mtests/test_tool_calling.py[39m[22m [456:1 - 469:14]

Clone found (python):
 - [1m[32mtests/test_narrate_last_turn.py[39m[22m [258:2 - 268:5] (10 lines, 97 tokens)
   [1m[32mtests/test_narrate_last_turn.py[39m[22m [197:2 - 208:7]

Clone found (python):
 - [1m[32mtests/test_message_kind.py[39m[22m [25:5 - 44:6] (19 lines, 225 tokens)
   [1m[32mtests/test_slash_dispatch.py[39m[22m [51:5 - 70:4]

Clone found (python):
 - [1m[32mtests/test_turn_draft_service.py[39m[22m [191:8 - 209:9] (18 lines, 96 tokens)
   [1m[32mtests/test_turn_draft_service.py[39m[22m [150:2 - 168:7]

Clone found (python):
 - [1m[32mtests/test_prompt_pipeline.py[39m[22m [34:5 - 44:15] (10 lines, 75 tokens)
   [1m[32mtests/test_narrative_only_prompt.py[39m[22m [132:5 - 142:32]

Clone found (python):
 - [1m[32mtests/test_prompt_pipeline.py[39m[22m [361:5 - 371:7] (10 lines, 113 tokens)
   [1m[32mtests/test_prompt_pipeline.py[39m[22m [339:5 - 349:7]

Clone found (python):
 - [1m[32mtests/test_action_economy_service.py[39m[22m [61:12 - 77:12] (16 lines, 98 tokens)
   [1m[32mtests/test_action_economy_service.py[39m[22m [20:2 - 36:15]

Clone found (python):
 - [1m[32mtests/test_action_economy_executor.py[39m[22m [9:1 - 22:10] (13 lines, 102 tokens)
   [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [8:1 - 19:68]

Clone found (python):
 - [1m[32mtests/test_action_economy_executor.py[39m[22m [22:10 - 46:3] (24 lines, 163 tokens)
   [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [126:2 - 39:3]

Clone found (python):
 - [1m[32mtests/test_action_economy_executor.py[39m[22m [56:3 - 86:2] (30 lines, 203 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [175:3 - 204:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_executor.py[39m[22m [99:17 - 118:5] (19 lines, 120 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [206:2 - 224:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_executor.py[39m[22m [154:2 - 208:2] (54 lines, 367 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [295:2 - 174:2]

Clone found (python):
 - [1m[32mtests/test_character_dice_dispatch.py[39m[22m [29:7 - 45:16] (16 lines, 101 tokens)
   [1m[32mtests/test_roll_character.py[39m[22m [25:1 - 29:4]

Clone found (python):
 - [1m[32mtests/test_character_dice_dispatch.py[39m[22m [52:7 - 64:4] (12 lines, 110 tokens)
   [1m[32mtests/test_slash_dispatch.py[39m[22m [586:2 - 597:11]

Clone found (python):
 - [1m[32mtests/test_ingest_rules.py[39m[22m [66:11 - 81:15] (15 lines, 129 tokens)
   [1m[32mtests/test_open5e_attribution.py[39m[22m [47:53 - 51:18]

Clone found (python):
 - [1m[32mtests/test_mutation_store.py[39m[22m [157:13 - 173:29] (16 lines, 112 tokens)
   [1m[32mtests/test_session_character_store.py[39m[22m [216:11 - 231:33]

Clone found (python):
 - [1m[32mtests/test_action_economy_reset.py[39m[22m [15:5 - 37:14] (22 lines, 147 tokens)
   [1m[32mtests/test_action_economy_cleanup.py[39m[22m [94:7 - 438:16]

Clone found (python):
 - [1m[32mtests/test_action_economy_reset.py[39m[22m [29:9 - 66:2] (37 lines, 255 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [296:13 - 210:18]

Clone found (python):
 - [1m[32mtests/test_action_economy_reset.py[39m[22m [70:2 - 127:4] (57 lines, 368 tokens)
   [1m[32mtests/test_action_economy_package.py[39m[22m [295:2 - 237:2]

Clone found (python):
 - [1m[32mtests/test_action_economy_reset.py[39m[22m [198:5 - 212:2] (14 lines, 87 tokens)
   [1m[32mtests/test_action_economy_attack.py[39m[22m [52:5 - 66:3]

Clone found (python):
 - [1m[32mtests/test_req0079_ws_generation_fence.py[39m[22m [89:14 - 101:20] (12 lines, 114 tokens)
   [1m[32mtests/test_req0079_ws_generation_fence.py[39m[22m [62:14 - 74:13]

Clone found (python):
 - [1m[32mtests/test_encounter_tool_service.py[39m[22m [8:1 - 18:70] (10 lines, 97 tokens)
   [1m[32mtests/test_encounter_tool.py[39m[22m [38:1 - 48:20]

Clone found (python):
 - [1m[32mtests/test_adjudication_pipeline.py[39m[22m [36:5 - 48:4] (12 lines, 94 tokens)
   [1m[32mtests/test_tool_calling.py[39m[22m [457:5 - 469:6]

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
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [58:2 - 74:8] (16 lines, 166 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [154:2 - 170:4]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [93:2 - 104:2] (11 lines, 162 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [186:2 - 197:2]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [104:2 - 121:8] (17 lines, 178 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [197:11 - 214:8]

Clone found (python):
 - [1m[32mscripts/ingestion/rules_conditions.py[39m[22m [125:2 - 142:7] (17 lines, 161 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [218:2 - 235:16]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [29:11 - 42:9] (13 lines, 142 tokens)
   [1m[32mscripts/ingestion/core.py[39m[22m [35:15 - 48:13]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [38:2 - 68:75] (30 lines, 270 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [150:2 - 180:77]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [72:10 - 103:57] (31 lines, 374 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [184:12 - 215:75]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [105:5 - 124:13] (19 lines, 191 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [217:5 - 143:8]

Clone found (python):
 - [1m[32mscripts/ingestion/weapons.py[39m[22m [145:10 - 162:2] (17 lines, 189 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [327:12 - 344:2]

Clone found (python):
 - [1m[32mscripts/ingestion/config.py[39m[22m [30:2 - 63:2] (33 lines, 132 tokens)
   [1m[32mscripts/ingestion/creatures.py[39m[22m [9:2 - 44:26]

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
 - [1m[32mapp/api/v1/session.py[39m[22m [321:15 - 332:3] (11 lines, 122 tokens)
   [1m[32mapp/api/v1/session.py[39m[22m [239:15 - 251:6]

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
 - [1m[32mapp/repos/__init__.py[39m[22m [67:9 - 77:7] (10 lines, 97 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [339:7 - 349:12]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [82:9 - 94:7] (12 lines, 115 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [366:7 - 378:3]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [121:5 - 133:7] (12 lines, 121 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [436:5 - 448:32]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [149:14 - 162:20] (13 lines, 189 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [687:9 - 700:15]

Clone found (python):
 - [1m[32mapp/repos/__init__.py[39m[22m [169:12 - 186:4] (17 lines, 89 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [707:21 - 723:5]

Clone found (python):
 - [1m[32mapp/repos/messages.py[39m[22m [213:13 - 225:25] (12 lines, 109 tokens)
   [1m[32mapp/repos/__init__.py[39m[22m [269:5 - 281:7]

Clone found (python):
 - [1m[32mapp/repos/world.py[39m[22m [45:2 - 58:10] (13 lines, 127 tokens)
   [1m[32mapp/repos/__init__.py[39m[22m [288:9 - 301:7]

Clone found (python):
 - [1m[32mapp/reference/rules.py[39m[22m [11:5 - 21:12] (10 lines, 85 tokens)
   [1m[32mapp/reference/creatures.py[39m[22m [32:9 - 42:5]

Clone found (python):
 - [1m[32mapp/reference/weapons.py[39m[22m [12:7 - 22:12] (10 lines, 85 tokens)
   [1m[32mapp/reference/creatures.py[39m[22m [32:9 - 42:5]

Clone found (python):
 - [1m[32mapp/services/game_mutation_service.py[39m[22m [256:9 - 266:11] (10 lines, 103 tokens)
   [1m[32mapp/services/game_mutation_service.py[39m[22m [92:9 - 102:8]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [55:5 - 65:2] (10 lines, 122 tokens)
   [1m[32mapp/repos/__init__.py[39m[22m [290:5 - 301:7]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [145:5 - 156:2] (11 lines, 185 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [689:5 - 700:15]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [169:5 - 180:2] (11 lines, 120 tokens)
   [1m[32mapp/repos/turns.py[39m[22m [436:5 - 448:32]

Clone found (python):
 - [1m[32mapp/type_defs.py[39m[22m [213:5 - 228:6] (15 lines, 133 tokens)
   [1m[32mapp/type_defs.py[39m[22m [168:2 - 181:4]

[90m┌────────────[39m[90m┬────────────────[39m[90m┬─────────────[39m[90m┬──────────────[39m[90m┬──────────────[39m[90m┬──────────────────[39m[90m┬───────────────────┐[39m
[90m│[39m[31m Format     [39m[90m│[39m[31m Files analyzed [39m[90m│[39m[31m Total lines [39m[90m│[39m[31m Total tokens [39m[90m│[39m[31m Clones found [39m[90m│[39m[31m Duplicated lines [39m[90m│[39m[31m Duplicated tokens [39m[90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m css        [90m│[39m 33             [90m│[39m 3694        [90m│[39m 21724        [90m│[39m 1            [90m│[39m 11 (0.3%)        [90m│[39m 95 (0.44%)        [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m javascript [90m│[39m 48             [90m│[39m 4729        [90m│[39m 55685        [90m│[39m 3            [90m│[39m 218 (4.61%)      [90m│[39m 2438 (4.38%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m tsx        [90m│[39m 50             [90m│[39m 10208       [90m│[39m 112803       [90m│[39m 22           [90m│[39m 366 (3.59%)      [90m│[39m 3056 (2.71%)      [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m typescript [90m│[39m 29             [90m│[39m 4512        [90m│[39m 40218        [90m│[39m 1            [90m│[39m 28 (0.62%)       [90m│[39m 217 (0.54%)       [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m python     [90m│[39m 351            [90m│[39m 62014       [90m│[39m 546383       [90m│[39m 119          [90m│[39m 2080 (3.35%)     [90m│[39m 16486 (3.02%)     [90m│[39m
[90m├────────────[39m[90m┼────────────────[39m[90m┼─────────────[39m[90m┼──────────────[39m[90m┼──────────────[39m[90m┼──────────────────[39m[90m┼───────────────────┤[39m
[90m│[39m [1mTotal:[22m     [90m│[39m 511            [90m│[39m 85157       [90m│[39m 776813       [90m│[39m 146          [90m│[39m 2703 (3.17%)     [90m│[39m 22292 (2.87%)     [90m│[39m
[90m└────────────[39m[90m┴────────────────[39m[90m┴─────────────[39m[90m┴──────────────[39m[90m┴──────────────[39m[90m┴──────────────────[39m[90m┴───────────────────┘[39m
[90mFound 146 clones.[39m
[3m[90mDetection time:[39m[23m: 9.018s
Classification: analyzer-complete
```
