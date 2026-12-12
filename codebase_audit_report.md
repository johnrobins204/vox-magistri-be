# Deterministic Codebase Audit Report
- **Generated:** 2026-12-12 16:02:44 UTC
- **Root:** vox-magistri-be

## 0. Repository Topology & Stack Inventory

```text
=== File Counts & Line Counts by Extension ===
Extension       Files        Lines
.tsx               30         7371
.css               32         3426
.ts                23         2285
.py              3465      1587547
.js                 2          888
.scss               1          848
TOTAL            3553      1602365

=== Directory Structure (Depth 3) ===
.
./.mypy_cache
./.mypy_cache/3.13
./.pytest_cache
./.pytest_cache/v
./.pytest_cache/v/cache
./.ruff_cache
./.ruff_cache/0.12.11
./.ruff_cache/0.17.7
./.ruff_cache/0.9.3
./.vscode
./app
./app/api
./app/api/v1
./app/intelligence
./app/intelligence/prompts
./app/intelligence/tools
./app/intelligence/voice_configs
./app/models
./app/models/action_economy
./app/models/campaign
./app/models/character
./app/models/inventory
./app/models/monster
./app/models/npc
./app/models/party
./app/models/quest
./app/models/session
./app/models/world
./app/reference
./app/repos
./app/rules
./app/schemas
./app/services
./app/services/action_economy
./app/services/turn
./dnd_data
./docs
./docs/adr
./docs/api
./docs/design
./docs/evaluations
./docs/evaluations/agent-configuration
./docs/from_consultant
./docs/patterns
./docs/patterns/architecture
./docs/patterns/code
./docs/patterns/spec
./docs/playtests
./docs/requirements
./docs/reviews
./docs/specs
./frontend
./frontend/public
./frontend/src
./frontend/src/assets
./frontend/src/components
./frontend/src/lib
./frontend/src/styles
./logs
./mutants
./mutants/.pytest_cache
./mutants/.pytest_cache/v
./mutants/app
./mutants/app/api
./mutants/app/intelligence
./mutants/app/models
./mutants/app/reference
./mutants/app/repos
./mutants/app/rules
./mutants/app/schemas
./mutants/app/services
./mutants/frontend
./mutants/scripts
./mutants/scripts/licenses
./mutants/tests
./scripts
./scripts/licenses
./tests

=== Detected Config & Manifest Files ===
./frontend/package.json
./frontend/tsconfig.app.json
./frontend/tsconfig.json
./frontend/tsconfig.node.json
./frontend/vite.config.ts
./mutants/frontend/package.json
./mutants/pyproject.toml
./mutants/requirements.txt
./pyproject.toml
./requirements-dev.txt
./requirements.txt
```


## 1. Python Architecture & Implementation

```text
=== Python Internal Module Coupling (Top 20 by Total Degree) ===
Module                                              Fan-In  Fan-Out
app                                                    513        0
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy     242        7
app.services                                           220        0
app.models                                             179        6
venv-dnd-server.lib.python3.13.site-packages.pip       170        0
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy.sql     142       10
venv-dnd-server.lib.python3.13.site-packages.pip._vendor     151        0
venv-dnd-server.lib.python3.13.site-packages.setuptools     144        6
app.intelligence                                       146        1
app.repos                                              118        8
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy.engine     110       12
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy.util     114        8
app.models.character                                   107       12
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy.sql.elements      70       22
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy.engine.interfaces      69       20
app.type_defs                                           74       14
app.models.character.character                          70       18
tests                                                   84        0
venv-dnd-server.lib.python3.13.site-packages.pydantic      60       21
venv-dnd-server.lib.python3.13.site-packages.sqlalchemy.orm      55       26

=== Python Circular Import Cycles (1221 detected) ===
CYCLE: app.models -> app.models.campaign -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models
CYCLE: app.models.campaign -> app.models.campaign.campaign -> app.models.campaign
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models
CYCLE: app.models.action_economy -> app.models.action_economy.actors -> app.models.action_economy
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.action_economy.resources -> app.models
CYCLE: app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.ability -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models
CYCLE: app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.action_economy
CYCLE: app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.hit_points -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.identity -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.proficiencies -> app.models
CYCLE: app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.proficiencies -> app.models.character
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.progression -> app.models
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.skills -> app.models
CYCLE: app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.skills -> app.models.character
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.spellcasting -> app.models
CYCLE: app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.character.spellcasting -> app.models.character
CYCLE: app.models -> app.models.campaign -> app.models.campaign.campaign -> app.models.campaign.campaign_npc -> app.type_defs -> app.intelligence.prompts -> app.intelligence.prompts.chat -> app.models.character -> app.models.action_economy -> app.models.action_economy.actors -> app.models.character.character -> app.models.inventory -> app.models
```

```text
=== Radon Cyclomatic Complexity (Grade C or worse + Average) ===
app/services/tool_service.py
    M 169:4 ToolService.invoke - C (17)
app/services/inference_service.py
    M 312:4 OllamaInferenceService._worker_loop - F (56)
    M 856:4 OllamaInferenceService.embed - C (11)
app/services/encounter_transitions.py
    F 92:0 remove_participant - C (14)
    F 140:0 apply_combat_outcome - C (13)
    F 43:0 advance_turn - C (12)
app/services/game_mutation_service.py
    M 102:4 GameMutationService.prepare - D (30)
    C 64:0 GameMutationService - C (12)
app/services/adjudication_pipeline.py
    M 80:4 AdjudicationPipeline._fallback_outcome - C (18)
    M 145:4 AdjudicationPipeline.run - C (12)
app/services/encounter_service.py
    M 118:4 EncounterService.advance - C (11)
app/services/game_mutation_workflow.py
    M 50:4 GameMutationWorkflow.execute_attack - D (30)
    C 19:0 GameMutationWorkflow - C (13)
app/services/turn/turn_workflow_display.py
    F 7:0 build_commit_payload - C (11)
app/services/turn/turn_draft_service.py
    M 66:4 TurnDraftService.start_turn - C (19)
    M 517:4 TurnDraftService._preview_whole_plan - C (14)
    M 346:4 TurnDraftService._record_interview - C (12)
app/services/turn/turn_workflow_projection.py
    F 49:0 committed_display_result - C (15)
    F 102:0 replay_committed_result - C (12)
app/services/turn/turn_workflow_service.py
    M 49:4 TurnWorkflowService.commit_draft - F (61)
    C 35:0 TurnWorkflowService - E (32)
app/services/turn/turn_plan_guide.py
    M 29:4 TurnPlanGuide.plan - C (12)
app/services/action_economy/action_economy_effects.py
    F 128:0 validate_pending_damage - C (11)
app/services/action_economy/action_economy_resolutions.py
    F 72:0 resolve_check - C (13)
    F 112:0 resolve_save - C (12)
    F 149:0 resolve_spell - C (12)
    F 194:0 resolve_resource - C (12)
app/services/action_economy/action_economy_executor.py
    M 254:4 ActionEconomyExecutor._execute_step - E (33)
    M 156:4 ActionEconomyExecutor._execute_once - E (31)
    C 81:0 ActionEconomyExecutor - C (17)
    M 95:4 ActionEconomyExecutor.execute - C (16)
app/api/v1/turn.py
    F 86:0 _open_session_locked - D (22)
    F 198:0 turn_workflow - C (12)
app/api/v1/ws.py
    F 252:0 ws_session - D (22)
    F 155:0 _await_reply - C (20)
app/models/encounter.py
    C 46:0 EncounterState - C (15)
    M 58:4 EncounterState._validate_participants - C (14)
app/models/character/character.py
    M 167:4 Character.from_portable_document - C (12)
app/repos/repo_helpers.py
    F 350:0 prepare_commit_message_bundle - E (35)
    F 284:0 validate_audit_target - C (14)
app/schemas/action_economy.py
    F 95:0 adapt_draft_plan - C (12)
app/intelligence/embeddings.py
    F 4:0 cosine_similarity - C (11)
app/intelligence/world_mentions.py
    F 219:0 detect_mentions - E (38)
    F 139:0 _runs - C (11)
app/intelligence/client.py
    M 261:4 OllamaClient._stream_chat - C (19)
    M 232:4 OllamaClient.embed - C (15)
app/intelligence/adjudication.py
    F 68:0 assemble_adjudication_state - C (17)
    F 46:0 _reject_non_json - C (12)
app/intelligence/monster_blocks.py
    F 33:0 render_stat_block - D (25)
    F 135:0 find_creature - C (14)
app/intelligence/tools/encounter.py
    F 189:0 _parse_args - D (23)
    F 161:0 _spec_from_mapped - C (12)
    F 321:0 _match_region - C (11)
app/intelligence/tools/attack.py
    F 215:0 _preflight_combat - D (21)
    F 45:0 run - C (15)
    F 179:0 _lookup - C (12)
app/intelligence/tools/rules.py
    F 78:0 select_rules - E (39)
    F 185:0 run - E (33)
app/intelligence/tools/narrate.py
    F 113:0 _run_last_turn - D (29)
    F 50:0 run - C (18)
    F 364:0 _build_adjudication_state - C (11)
app/intelligence/prompts/workflow.py
    F 22:0 build_opening_narration_prompt - C (18)
app/intelligence/prompts/chat.py
    F 85:0 build_bounded_canon_narrative_context - C (17)
    F 224:0 select_recap_turns - C (17)
    F 290:0 build_encounter_section - C (17)
    F 157:0 build_character_section - C (15)
    F 255:0 pack_recap_turns - C (11)
    F 383:0 select_world_entities - C (11)
Traceback (most recent call last):
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/__init__.py", line 15, in main
    program()
    ~~~~~~~^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/mando/core.py", line 208, in __call__
    return self.execute(sys.argv[1:])
           ~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/mando/core.py", line 204, in execute
    return command(*a)
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 168, in cc
    log_result(
    ~~~~~~~~~~^
        harvester,
        ^^^^^^^^^^
    ...<4 lines>...
        stream=stream,
        ^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 394, in log_result
    log_list(msg, *h_args, **kw)
    ~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 418, in log_list
    log(line, *args, **kwargs)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 410, in log
    stream.write(' ' * indent + m + delimiter)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 47, in write
    self.__convertor.write(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 177, in write
    self.write_and_convert(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 205, in write_and_convert
    self.write_plain_text(text, cursor, len(text))
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 211, in write_plain_text
    self.wrapped.flush()
    ~~~~~~~~~~~~~~~~~~^^
BrokenPipeError: [Errno 32] Broken pipe

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/tmp.EGF98bhsPS/pyvenv/bin/radon", line 10, in <module>
    sys.exit(main())
             ~~~~^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/__init__.py", line 17, in main
    log_error(e)
    ~~~~~~~~~^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 423, in log_error
    log('{0}{1}ERROR{2}: {3}'.format(BRIGHT, RED, RESET, msg), *args, **kwargs)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 410, in log
    stream.write(' ' * indent + m + delimiter)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 47, in write
    self.__convertor.write(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 177, in write
    self.write_and_convert(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 202, in write_and_convert
    self.write_plain_text(text, cursor, start)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 211, in write_plain_text
    self.wrapped.flush()
    ~~~~~~~~~~~~~~~~~~^^
BrokenPipeError: [Errno 32] Broken pipe
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe

=== Radon Maintainability Index (Grade B/C: Score < 20) ===
app/services/inference_service.py - B (14.29)
app/services/turn/turn_draft_service.py - B (9.99)
app/services/action_economy/action_economy_executor.py - B (18.11)
app/repos/repo_helpers.py - B (10.37)
app/repos/turns.py - B (9.82)
app/schemas/turn.py - B (17.37)
app/intelligence/prompts/chat.py - C (8.64)
venv-dnd-server/lib/python3.13/site-packages/typing_extensions.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/httpx/_models.py - C (1.02)
venv-dnd-server/lib/python3.13/site-packages/httpx/_client.py - B (13.62)
venv-dnd-server/lib/python3.13/site-packages/fastapi/routing.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/fastapi/openapi/utils.py - B (15.41)
venv-dnd-server/lib/python3.13/site-packages/fastapi/dependencies/utils.py - C (1.62)
venv-dnd-server/lib/python3.13/site-packages/pytest_asyncio/plugin.py - B (18.49)
venv-dnd-server/lib/python3.13/site-packages/yaml_ft/scanner.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/yaml_ft/constructor.py - B (10.92)
venv-dnd-server/lib/python3.13/site-packages/yaml_ft/emitter.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pydantic/json_schema.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pydantic/mypy.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pydantic/types.py - C (8.86)
venv-dnd-server/lib/python3.13/site-packages/pydantic/fields.py - B (15.98)
venv-dnd-server/lib/python3.13/site-packages/pydantic/main.py - B (12.35)
venv-dnd-server/lib/python3.13/site-packages/pydantic/v1/mypy.py - B (15.26)
venv-dnd-server/lib/python3.13/site-packages/pydantic/v1/types.py - C (8.56)
venv-dnd-server/lib/python3.13/site-packages/pydantic/v1/validators.py - B (15.11)
venv-dnd-server/lib/python3.13/site-packages/pydantic/v1/fields.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pydantic/v1/main.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pydantic/_internal/_generate_schema.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pydantic/experimental/pipeline.py - B (14.58)
venv-dnd-server/lib/python3.13/site-packages/mutmut/__main__.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/mutmut/mutation/file_mutation.py - B (17.59)
venv-dnd-server/lib/python3.13/site-packages/mutmut/workers/isolation.py - B (12.66)
venv-dnd-server/lib/python3.13/site-packages/click/types.py - B (16.93)
venv-dnd-server/lib/python3.13/site-packages/click/core.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/anyio/itertools.py - C (7.19)
venv-dnd-server/lib/python3.13/site-packages/anyio/_backends/_trio.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/anyio/_backends/_asyncio.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/pygments/lexers/robotframework.py - B (15.36)
venv-dnd-server/lib/python3.13/site-packages/pygments/lexers/templates.py - B (15.12)
venv-dnd-server/lib/python3.13/site-packages/_pytest/terminal.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/_pytest/capture.py - B (14.17)
venv-dnd-server/lib/python3.13/site-packages/_pytest/fixtures.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/_pytest/pytester.py - C (6.40)
venv-dnd-server/lib/python3.13/site-packages/_pytest/raises.py - B (11.11)
venv-dnd-server/lib/python3.13/site-packages/_pytest/python.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/_pytest/main.py - B (13.77)
venv-dnd-server/lib/python3.13/site-packages/_pytest/config/__init__.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/_pytest/_code/code.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/_pytest/assertion/rewrite.py - B (11.88)
venv-dnd-server/lib/python3.13/site-packages/_pytest/_py/path.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/app.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/geometry.py - B (15.94)
venv-dnd-server/lib/python3.13/site-packages/textual/_compositor.py - B (13.34)
venv-dnd-server/lib/python3.13/site-packages/textual/widget.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/dom.py - C (3.91)
venv-dnd-server/lib/python3.13/site-packages/textual/content.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/screen.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/widgets/_data_table.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/widgets/_tree.py - C (7.57)
venv-dnd-server/lib/python3.13/site-packages/textual/widgets/_text_area.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/widgets/_markdown.py - B (9.37)
venv-dnd-server/lib/python3.13/site-packages/textual/css/styles.py - C (3.75)
venv-dnd-server/lib/python3.13/site-packages/textual/css/_styles_builder.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/textual/css/_style_properties.py - B (17.25)
venv-dnd-server/lib/python3.13/site-packages/libcst/metadata/scope_provider.py - C (7.36)
venv-dnd-server/lib/python3.13/site-packages/libcst/metadata/tests/test_scope_provider.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/libcst/_nodes/expression.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/libcst/_nodes/statement.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/libcst/_parser/parso/python/tokenize.py - C (4.02)
venv-dnd-server/lib/python3.13/site-packages/libcst/matchers/_matcher_base.py - B (15.30)
venv-dnd-server/lib/python3.13/site-packages/libcst/codemod/visitors/_apply_type_annotations.py - B (12.76)
venv-dnd-server/lib/python3.13/site-packages/blib2to3/pytree.py - B (15.61)
venv-dnd-server/lib/python3.13/site-packages/blib2to3/pgen2/tokenize.py - B (9.86)
venv-dnd-server/lib/python3.13/site-packages/setuptools/dist.py - B (13.06)
venv-dnd-server/lib/python3.13/site-packages/setuptools/msvc.py - B (12.27)
venv-dnd-server/lib/python3.13/site-packages/setuptools/config/_validate_pyproject/fastjsonschema_validations.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/setuptools/_vendor/more_itertools/more.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/setuptools/_vendor/tomli/_parser.py - B (16.65)
venv-dnd-server/lib/python3.13/site-packages/setuptools/_vendor/backports/tarfile/__init__.py - C (0.00)
venv-dnd-server/lib/python3.13/site-packages/setuptools/_distutils/dist.py - B (9.55)
Traceback (most recent call last):
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/__init__.py", line 15, in main
    program()
    ~~~~~~~^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/mando/core.py", line 208, in __call__
    return self.execute(sys.argv[1:])
           ~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/mando/core.py", line 204, in execute
    return command(*a)
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 273, in mi
    log_result(harvester, json=json, stream=stream)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 394, in log_result
    log_list(msg, *h_args, **kw)
    ~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 418, in log_list
    log(line, *args, **kwargs)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 410, in log
    stream.write(' ' * indent + m + delimiter)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 47, in write
    self.__convertor.write(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 177, in write
    self.write_and_convert(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 202, in write_and_convert
    self.write_plain_text(text, cursor, start)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 211, in write_plain_text
    self.wrapped.flush()
    ~~~~~~~~~~~~~~~~~~^^
BrokenPipeError: [Errno 32] Broken pipe

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/tmp.EGF98bhsPS/pyvenv/bin/radon", line 10, in <module>
    sys.exit(main())
             ~~~~^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/__init__.py", line 17, in main
    log_error(e)
    ~~~~~~~~~^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 423, in log_error
    log('{0}{1}ERROR{2}: {3}'.format(BRIGHT, RED, RESET, msg), *args, **kwargs)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/radon/cli/__init__.py", line 410, in log
    stream.write(' ' * indent + m + delimiter)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 47, in write
    self.__convertor.write(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 177, in write
    self.write_and_convert(text)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 202, in write_and_convert
    self.write_plain_text(text, cursor, start)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/colorama/ansitowin32.py", line 211, in write_plain_text
    self.wrapped.flush()
    ~~~~~~~~~~~~~~~~~~^^
BrokenPipeError: [Errno 32] Broken pipe
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
```

```text
=== Ruff Structural & Complexity Diagnostics (C901, PLR, B, F401, F841) ===
app/api/v1/campaign.py:23:45: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/campaign.py:32:25: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/campaign.py:33:15: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/campaign.py:53:36: PLR2004 Magic value used in comparison, consider replacing `8000` with a constant variable
app/api/v1/intelligence.py:48:29: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/intelligence.py:65:18: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/intelligence.py:86:34: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/intelligence.py:105:19: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/reference.py:16:28: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/reference.py:23:28: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/reference.py:30:26: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/reference.py:37:30: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/session.py:231:11: C901 `stream_message` is too complex (14 > 10)
app/api/v1/session.py:243:15: C901 `events` is too complex (11 > 10)
app/api/v1/turn.py:86:11: C901 `_open_session_locked` is too complex (13 > 10)
app/api/v1/turn.py:86:11: PLR0912 Too many branches (14 > 12)
app/api/v1/ws.py:59:11: PLR0911 Too many return statements (7 > 6)
app/api/v1/ws.py:155:11: C901 `_await_reply` is too complex (20 > 10)
app/api/v1/ws.py:155:11: PLR0912 Too many branches (16 > 12)
app/api/v1/ws.py:252:11: C901 `ws_session` is too complex (20 > 10)
app/api/v1/ws.py:252:11: PLR0912 Too many branches (21 > 12)
app/api/v1/ws.py:252:11: PLR0915 Too many statements (54 > 50)
app/api/v1/ws.py:256:19: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/api/v1/ws.py:257:15: B008 Do not perform function call `Depends` in parameter defaults; instead, perform the call within the function, or read the default from a module-level singleton variable
app/factory.py:25:5: C901 `create_app` is too complex (18 > 10)
app/factory.py:25:5: PLR0915 Too many statements (60 > 50)
app/intelligence/adjudication.py:68:5: C901 `assemble_adjudication_state` is too complex (13 > 10)
app/intelligence/adjudication.py:68:5: PLR0912 Too many branches (15 > 12)
app/intelligence/adjudication.py:68:5: PLR0913 Too many parameters in function definition (6 > 5)
app/intelligence/adjudication.py:118:29: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/client.py:206:44: PLR2004 Magic value used in comparison, consider replacing `404` with a constant variable
app/intelligence/client.py:261:15: C901 `_stream_chat` is too complex (18 > 10)
app/intelligence/client.py:261:15: PLR0912 Too many branches (18 > 12)
app/intelligence/client.py:261:15: PLR0915 Too many statements (52 > 50)
app/intelligence/monster_blocks.py:33:5: C901 `render_stat_block` is too complex (13 > 10)
app/intelligence/prompts/chat.py:85:5: C901 `build_bounded_canon_narrative_context` is too complex (12 > 10)
app/intelligence/prompts/chat.py:267:25: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
app/intelligence/prompts/chat.py:338:5: PLR0913 Too many parameters in function definition (7 > 5)
app/intelligence/prompts/chat.py:364:26: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/prompts/chat.py:432:5: PLR0913 Too many parameters in function definition (15 > 5)
app/intelligence/prompts/formats.py:21:5: PLR0913 Too many parameters in function definition (6 > 5)
app/intelligence/prompts/one_shot.py:30:9: PLR0911 Too many return statements (9 > 6)
app/intelligence/prompts/workflow.py:17:91: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/tools/attack.py:61:23: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/tools/attack.py:165:23: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
app/intelligence/tools/attack.py:215:5: C901 `_preflight_combat` is too complex (13 > 10)
app/intelligence/tools/attack.py:268:15: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/tools/encounter.py:189:5: C901 `_parse_args` is too complex (20 > 10)
app/intelligence/tools/encounter.py:189:5: PLR0912 Too many branches (21 > 12)
app/intelligence/tools/encounter.py:261:26: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/intelligence/tools/narrate.py:50:5: C901 `run` is too complex (11 > 10)
app/intelligence/tools/narrate.py:113:5: C901 `_run_last_turn` is too complex (18 > 10)
app/intelligence/tools/narrate.py:113:5: PLR0912 Too many branches (15 > 12)
app/intelligence/tools/narrate.py:113:5: PLR0915 Too many statements (70 > 50)
app/intelligence/tools/narrate.py:330:33: PLR2004 Magic value used in comparison, consider replacing `6` with a constant variable
app/intelligence/tools/rules.py:62:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/tools/rules.py:64:21: PLR2004 Magic value used in comparison, consider replacing `3` with a constant variable
app/intelligence/tools/rules.py:71:59: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
app/intelligence/tools/rules.py:78:5: C901 `select_rules` is too complex (15 > 10)
app/intelligence/tools/rules.py:78:5: PLR0912 Too many branches (14 > 12)
app/intelligence/tools/rules.py:151:28: PLR2004 Magic value used in comparison, consider replacing `0.3` with a constant variable
app/intelligence/tools/rules.py:185:5: C901 `run` is too complex (12 > 10)
app/intelligence/turn_plan.py:49:24: PLR2004 Magic value used in comparison, consider replacing `2` with a constant variable
app/intelligence/world_mentions.py:219:5: C901 `detect_mentions` is too complex (14 > 10)
app/intelligence/world_mentions.py:219:5: PLR0912 Too many branches (13 > 12)
app/models/character/character.py:53:9: PLR1730 [*] Replace `if` statement with `min` call
app/models/character/progression.py:71:21: PLR2004 Magic value used in comparison, consider replacing `20` with a constant variable
app/models/conditions.py:16:24: PLR2004 Magic value used in comparison, consider replacing `40` with a constant variable
app/models/inventory/equipment.py:52:99: PLR2004 Magic value used in comparison, consider replacing `15` with a constant variable
app/repos/__init__.py:76:9: PLR0913 Too many parameters in function definition (6 > 5)
app/repos/__init__.py:113:9: PLR0913 Too many parameters in function definition (8 > 5)
app/repos/__init__.py:143:9: PLR0913 Too many parameters in function definition (14 > 5)
app/repos/__init__.py:246:9: PLR0913 Too many parameters in function definition (6 > 5)
app/repos/__init__.py:265:9: PLR0913 Too many parameters in function definition (7 > 5)
app/repos/messages.py:126:9: PLR0913 Too many parameters in function definition (6 > 5)
app/repos/repo_helpers.py:175:33: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:231:5: PLR0913 Too many parameters in function definition (8 > 5)
app/repos/repo_helpers.py:254:5: PLR0913 Too many parameters in function definition (6 > 5)
app/repos/repo_helpers.py:284:5: PLR0913 Too many parameters in function definition (9 > 5)
app/repos/repo_helpers.py:350:5: C901 `prepare_commit_message_bundle` is too complex (18 > 10)
app/repos/repo_helpers.py:350:5: PLR0912 Too many branches (19 > 12)
app/repos/repo_helpers.py:350:5: PLR0913 Too many parameters in function definition (14 > 5)
app/repos/repo_helpers.py:381:70: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:395:97: PLR2004 Magic value used in comparison, consider replacing `128` with a constant variable
app/repos/repo_helpers.py:446:28: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:454:31: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:495:86: PLR2004 Magic value used in comparison, consider replacing `65536` with a constant variable
app/repos/repo_helpers.py:498:68: PLR2004 Magic value used in comparison, consider replacing `2000` with a constant variable
app/repos/sessions.py:44:79: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/repos/sessions.py:319:87: PLR2004 Magic value used in comparison, consider replacing `1000` with a constant variable
app/repos/turns.py:131:79: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/repos/turns.py:133:73: PLR2004 Magic value used in comparison, consider replacing `64` with a constant variable
app/repos/turns.py:148:77: PLR2004 Magic value used in comparison, consider replacing `128` with a constant variable
app/repos/turns.py:157:5: PLR0913 Too many parameters in function definition (14 > 5)
app/repos/turns.py:362:9: PLR0913 Too many parameters in function definition (6 > 5)
app/repos/turns.py:430:9: PLR0913 Too many parameters in function definition (8 > 5)
app/repos/turns.py:494:9: PLR0913 Too many parameters in function definition (7 > 5)
app/repos/turns.py:626:9: PLR0913 Too many parameters in function definition (6 > 5)
app/repos/turns.py:626:9: PLR0917 Too many positional parameters (6 > 5)
app/repos/turns.py:677:9: PLR0913 Too many parameters in function definition (14 > 5)
app/repos/world.py:47:9: PLR0913 Too many parameters in function definition (7 > 5)
app/services/action_economy/action_economy_effects.py:139:86: PLR2004 Magic value used in comparison, consider replacing `999` with a constant variable
app/services/action_economy/action_economy_executor.py:95:9: PLR0913 Too many parameters in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:156:9: C901 `_execute_once` is too complex (17 > 10)
app/services/action_economy/action_economy_executor.py:156:9: PLR0912 Too many branches (16 > 12)
app/services/action_economy/action_economy_executor.py:156:9: PLR0913 Too many parameters in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:254:9: C901 `_execute_step` is too complex (20 > 10)
app/services/action_economy/action_economy_executor.py:254:9: PLR0912 Too many branches (19 > 12)
app/services/action_economy/action_economy_executor.py:254:9: PLR0913 Too many parameters in function definition (11 > 5)
app/services/action_economy/action_economy_executor.py:254:9: PLR0915 Too many statements (53 > 50)
app/services/action_economy/action_economy_executor.py:397:5: PLR0913 Too many parameters in function definition (12 > 5)
app/services/action_economy/action_economy_resolutions.py:72:5: PLR0913 Too many parameters in function definition (6 > 5)
app/services/action_economy/action_economy_resolutions.py:72:5: PLR0917 Too many positional parameters (6 > 5)
app/services/action_economy/action_economy_resolutions.py:82:74: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
app/services/action_economy/action_economy_resolutions.py:112:5: PLR0913 Too many parameters in function definition (6 > 5)
app/services/action_economy/action_economy_resolutions.py:112:5: PLR0917 Too many positional parameters (6 > 5)
app/services/action_economy/action_economy_resolutions.py:122:74: PLR2004 Magic value used in comparison, consider replacing `30` with a constant variable
app/services/action_economy/action_economy_resolutions.py:162:47: PLR2004 Magic value used in comparison, consider replacing `9` with a constant variable
app/services/action_economy/action_economy_service.py:73:9: PLR0913 Too many parameters in function definition (7 > 5)
app/services/action_economy/action_economy_service.py:158:9: PLR0913 Too many parameters in function definition (7 > 5)
```

```text
=== Vulture Dead Code (>= 80% confidence) ===
app/services/turn/turn_draft_service.py:199: unused variable 'collaborator' (100% confidence)
mutants/app/intelligence/adjudication.py:336: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:353: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/adjudication.py:2849: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:2914: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/adjudication.py:3240: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:3305: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/adjudication.py:3631: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:3696: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/adjudication.py:7210: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:7234: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/adjudication.py:7356: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:7380: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/adjudication.py:7598: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/adjudication.py:7622: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/character_mods.py:370: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/character_mods.py:381: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/monster_blocks.py:5838: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/monster_blocks.py:5843: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/monster_blocks.py:5865: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/monster_blocks.py:5869: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/monster_blocks.py:6002: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/monster_blocks.py:6006: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/monster_blocks.py:6342: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/monster_blocks.py:6348: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/attack.py:12345: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/attack.py:12413: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/attack.py:15169: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/attack.py:15178: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/attack.py:15258: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/attack.py:15262: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/encounter.py:3694: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/encounter.py:3722: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/encounter.py:4962: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/encounter.py:4990: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/encounter.py:5075: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/encounter.py:5103: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/roll.py:2273: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/roll.py:2302: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/roll.py:2536: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/roll.py:2565: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/roll.py:7363: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/roll.py:7407: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/roll.py:13462: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/roll.py:13507: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/roll.py:13916: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/roll.py:13961: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:6061: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:6168: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:6811: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:6918: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:7777: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:7884: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:8527: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:8634: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:10998: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:11107: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:11856: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:11963: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:12818: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:12927: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:13676: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:13783: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:21945: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:22027: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:27545: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:27627: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/tools/rules.py:32156: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/tools/rules.py:32238: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/world_mentions.py:155: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/world_mentions.py:160: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/world_mentions.py:994: unsatisfiable 'while' condition (100% confidence)
mutants/app/intelligence/world_mentions.py:2004: unreachable code after 'while' (100% confidence)
mutants/app/intelligence/world_mentions.py:2998: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/world_mentions.py:3017: unreachable 'else' expression (100% confidence)
mutants/app/intelligence/world_mentions.py:14761: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/intelligence/world_mentions.py:14840: unreachable 'else' expression (100% confidence)
mutants/app/models/action_economy/resources.py:428: unsatisfiable 'ternary' condition (100% confidence)
mutants/app/models/action_economy/resources.py:436: unreachable 'else' expression (100% confidence)
mutants/app/models/inventory/equipment.py:1212: unsatisfiable 'ternary' condition (100% confidence)
Traceback (most recent call last):
  File "/tmp/tmp.EGF98bhsPS/pyvenv/bin/vulture", line 10, in <module>
    sys.exit(main())
             ~~~~^^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/vulture/core.py", line 678, in main
    vulture.report(
    ~~~~~~~~~~~~~~^
        min_confidence=config["min_confidence"],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        sort_by_size=config["sort_by_size"],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        make_whitelist=config["make_whitelist"],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/vulture/core.py", line 358, in report
    self._log(
    ~~~~~~~~~^
        item.get_whitelist_string()
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<2 lines>...
        force=True,
        ^^^^^^^^^^^
    )
    ^
  File "/tmp/tmp.EGF98bhsPS/pyvenv/lib/python3.13/site-packages/vulture/core.py", line 399, in _log
    print(*args, file=file)
    ~~~~~^^^^^^^^^^^^^^^^^^
BrokenPipeError: [Errno 32] Broken pipe
```


## 2. React / TypeScript / JavaScript Architecture & Health

```text
=== Madge Circular Dependencies (frontend/src) ===
- Finding files
Processed 82 files (630ms) 

✖ Found 1 circular dependency!

1) lib/character.ts > types.ts


=== Madge Orphan Modules (frontend/src) ===
- Finding files
Processed 82 files (709ms) 

App.newCampaign.test.tsx
App.turnLifecycle.test.tsx
components/AboutModel.test.tsx
components/AdminCard.test.tsx
components/Composer.test.tsx
components/EntityCard.test.tsx
components/NarrationEntityCards.test.tsx
components/NarrativeLog.test.tsx
components/NewCampaignModal.test.tsx
lib/api.test.ts
lib/campaignApi.test.ts
lib/config.test.ts
lib/kind.test.ts
lib/manualWorldPin.test.ts
lib/preferences.ts
lib/sessionCharacter.ts
main.tsx

```

```text
=== Dependency-Cruiser Boundary & Graph Check (frontend/src) ===

✔ no dependency violations found (0 modules, 0 dependencies cruised)

```

```text
=== Biome Cognitive Complexity & React Hooks Audit (frontend/src) ===
/tmp/tmp.EGF98bhsPS/biome.json:2:14 deserialize ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  i The configuration schema version does not match the CLI version 2.6.11
  
    1 │ {
  > 2 │   "$schema": "https://biomejs.dev/schemas/1.9.4/schema.json",
      │              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3 │   "files": {
    4 │     "ignore": ["node_modules/**", "dist/**", "build/**", ".next/**", ".venv/**", "venv/**", "env/**", "htmlcov/**"]
  
  i   Expected:                     2.6.11
      Found:                        1.9.4
  
  
  i Run the command biome migrate to migrate the configuration file.
  

/tmp/tmp.EGF98bhsPS/biome.json:4:5 deserialize ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × Found an unknown key `ignore`.
  
    2 │   "$schema": "https://biomejs.dev/schemas/1.9.4/schema.json",
    3 │   "files": {
  > 4 │     "ignore": ["node_modules/**", "dist/**", "build/**", ".next/**", ".venv/**", "venv/**", "env/**", "htmlcov/**"]
      │     ^^^^^^^^
    5 │   },
    6 │   "linter": {
  
  i Known keys:
  
  - maxSize
  - ignoreUnknown
  - includes
  - experimentalScannerIgnores
  

/tmp/tmp.EGF98bhsPS/biome.json:6:13 deserialize  DEPRECATED  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  i The use of the recommended field has been deprecated, and will removed in the next major version of Biome. Use preset instead.
  
     4 │     "ignore": ["node_modules/**", "dist/**", "build/**", ".next/**", ".venv/**", "venv/**", "env/**", "htmlcov/**"]
     5 │   },
   > 6 │   "linter": {
       │             ^
   > 7 │     "enabled": true,
        ...
  > 17 │     }
  > 18 │   }
       │   ^
    19 │ }
    20 │ 
  
  i Migrate the configuration with the proper command
  
  $ biome migrate
  

configuration ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  × Biome exited because the configuration resulted in errors. Please fix them.
  

```


## 3. CSS & Styling Architecture

```text
=== Project Wallace Stylesheet Complexity & Design Token Metrics ===
wallace: container_properties.union is not a function
```

```text
=== Stylelint Specificity, Nesting & !important Violations ===
/home/johnro/vox-magistri-be/frontend/src/styles/base.css: line 30, col 1, error - Too high specificity in "#root", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/motion.css: line 39, col 27, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/frontend/src/styles/motion.css: line 40, col 32, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/frontend/src/styles/motion.css: line 41, col 34, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/frontend/src/styles/motion.css: line 42, col 33, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/frontend/src/styles/playboard.css: line 31, col 17, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/frontend/src/styles/playboard.css: line 85, col 1, error - Too high specificity in ".game-tabs [role="tab"][aria-selected="true"]::after", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/playboard.css: line 154, col 17, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/frontend/src/styles/primitives.css: line 33, col 1, error - Expected selector ".button:disabled" to come before selector ".button:hover:enabled", at line 26 (no-descending-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/primitives.css: line 54, col 1, error - Too high specificity in "button.ghost:hover:enabled", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/responsive.css: line 6, col 3, error - Too high specificity in "#root", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/components/combat.css: line 86, col 1, error - Expected selector ".combat-setup-row > input" to come before selector ".combat-tracker li input", at line 75 (no-descending-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/components/menu.css: line 51, col 1, error - Too high specificity in ".menu-item.danger:hover:enabled", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/components/menu.css: line 75, col 1, error - Expected selector ".menu-label" to come before selector ".menu-item.danger .menu-label", at line 64 (no-descending-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/components/narrative-log.bubble.css: line 59, col 1, error - Expected selector ".bubble p" to come before selector ".bubble.dm p", at line 14 (no-descending-specificity)
/home/johnro/vox-magistri-be/frontend/src/styles/components/roster.css: line 23, col 1, error - Expected selector ".roster-main" to come before selector ".roster-row.active .roster-main", at line 18 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 23, col 33, error - Disallowed !important (declaration-no-important)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 25, col 1, error - Too high specificity in "p#no_rows", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 69, col 1, error - Too high specificity in "header.sticky ~ #source", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 75, col 1, error - Expected selector "footer .content" to come before selector "header.sticky .content", at line 65 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 79, col 1, error - Too high specificity in "#index", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 81, col 1, error - Expected selector "h1" to come before selector "header.sticky h1", at line 63 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 83, col 1, error - Too high specificity in "#filter_container", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 85, col 1, error - Too high specificity in "#filter_container #filter", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 87, col 39, error - Too high specificity in "#filter_container #filter", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 89, col 39, error - Too high specificity in "#filter_container #filter", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 91, col 39, error - Too high specificity in "#filter_container #filter", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 93, col 1, error - Too high specificity in "#filter_container #filter:focus", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 95, col 1, error - Too high specificity in "#filter_container :disabled ~ label", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 97, col 39, error - Too high specificity in "#filter_container :disabled ~ label", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 99, col 1, error - Expected selector "#filter_container label" to come before selector "#filter_container :disabled ~ label", at line 95 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 99, col 1, error - Too high specificity in "#filter_container label", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 101, col 39, error - Too high specificity in "#filter_container label", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 143, col 1, error - Too high specificity in "#help_panel", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 143, col 14, error - Too high specificity in "#source p .annotate.long", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 145, col 1, error - Too high specificity in "#source p .annotate.long", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 147, col 1, error - Too high specificity in "#help_panel_wrapper", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 149, col 1, error - Too high specificity in "#keyboard_icon", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 151, col 1, error - Too high specificity in "#help_panel_state", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 153, col 1, error - Too high specificity in "#help_panel", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 155, col 1, error - Too high specificity in "#help_panel .keyhelp p", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 157, col 1, error - Too high specificity in "#help_panel .legend", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 159, col 1, error - Too high specificity in ".indexfile #help_panel", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 161, col 1, error - Too high specificity in ".pyfile #help_panel", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 163, col 1, error - Too high specificity in "#help_panel_state:checked ~ #help_panel", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 169, col 1, error - Expected selector "#source" to come before selector "header.sticky ~ #source", at line 69 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 169, col 1, error - Too high specificity in "#source", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 171, col 1, error - Expected selector "#source p" to come before selector "#help_panel .keyhelp p", at line 155 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 171, col 1, error - Too high specificity in "#source p", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 173, col 1, error - Too high specificity in "#source p *", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 175, col 1, error - Too high specificity in "#source p .n", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 177, col 39, error - Too high specificity in "#source p .n", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 179, col 1, error - Too high specificity in "#source p .n.highlight", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 181, col 1, error - Too high specificity in "#source p .n a", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 183, col 39, error - Too high specificity in "#source p .n a", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 185, col 1, error - Too high specificity in "#source p .n a:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 187, col 39, error - Too high specificity in "#source p .n a:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 189, col 1, error - Too high specificity in "#source p .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 191, col 39, error - Too high specificity in "#source p .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 193, col 1, error - Too high specificity in "#source p .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 195, col 39, error - Too high specificity in "#source p .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 197, col 1, error - Too high specificity in "#source p .t:hover ~ .r .annotate.long", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 199, col 1, error - Too high specificity in "#source p .t .com", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 201, col 39, error - Too high specificity in "#source p .t .com", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 203, col 1, error - Too high specificity in "#source p .t .key", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 205, col 1, error - Too high specificity in "#source p .t .str", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 205, col 20, error - Too high specificity in "#source p .t .fst", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 207, col 39, error - Too high specificity in "#source p .t .str", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 207, col 58, error - Too high specificity in "#source p .t .fst", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 209, col 1, error - Too high specificity in "#source p.mis .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 211, col 1, error - Too high specificity in "#source p.mis.show_mis .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 213, col 39, error - Too high specificity in "#source p.mis.show_mis .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 215, col 1, error - Too high specificity in "#source p.mis.show_mis .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 217, col 39, error - Too high specificity in "#source p.mis.show_mis .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 219, col 1, error - Expected selector "#source p.mis.mis2 .t" to come before selector "#source p.mis.show_mis .t:hover", at line 215 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 219, col 1, error - Too high specificity in "#source p.mis.mis2 .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 221, col 1, error - Too high specificity in "#source p.mis.mis2.show_mis .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 223, col 39, error - Too high specificity in "#source p.mis.mis2.show_mis .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 225, col 1, error - Too high specificity in "#source p.mis.mis2.show_mis .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 227, col 39, error - Too high specificity in "#source p.mis.mis2.show_mis .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 229, col 1, error - Expected selector "#source p.run .t" to come before selector "#source p.mis.show_mis .t", at line 211 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 229, col 1, error - Too high specificity in "#source p.run .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 231, col 1, error - Expected selector "#source p.run.show_run .t" to come before selector "#source p.mis.show_mis .t:hover", at line 215 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 231, col 1, error - Too high specificity in "#source p.run.show_run .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 233, col 39, error - Too high specificity in "#source p.run.show_run .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 235, col 1, error - Expected selector "#source p.run.show_run .t:hover" to come before selector "#source p.mis.mis2.show_mis .t:hover", at line 225 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 235, col 1, error - Too high specificity in "#source p.run.show_run .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 237, col 39, error - Too high specificity in "#source p.run.show_run .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 239, col 1, error - Expected selector "#source p.run.run2 .t" to come before selector "#source p.mis.show_mis .t:hover", at line 215 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 239, col 1, error - Too high specificity in "#source p.run.run2 .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 241, col 1, error - Expected selector "#source p.run.run2.show_run .t" to come before selector "#source p.mis.mis2.show_mis .t:hover", at line 225 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 241, col 1, error - Too high specificity in "#source p.run.run2.show_run .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 243, col 39, error - Too high specificity in "#source p.run.run2.show_run .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 245, col 1, error - Too high specificity in "#source p.run.run2.show_run .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 247, col 39, error - Too high specificity in "#source p.run.run2.show_run .t:hover", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 249, col 1, error - Expected selector "#source p.exc .t" to come before selector "#source p.mis.show_mis .t", at line 211 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 249, col 1, error - Too high specificity in "#source p.exc .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 251, col 1, error - Expected selector "#source p.exc.show_exc .t" to come before selector "#source p.mis.show_mis .t:hover", at line 215 (no-descending-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 251, col 1, error - Too high specificity in "#source p.exc.show_exc .t", maximum "0,3,0" (selector-max-specificity)
/home/johnro/vox-magistri-be/venv-dnd-server/lib/python3.13/site-packages/coverage/htmlfiles/style.css: line 253, col 39, error - Too high specificity in "#source p.exc.show_exc .t", maximum "0,3,0" (selector-max-specificity)
```


## 4. Cross-Language Duplication & Git Architecture Signals

```text
=== JSCPD Cross-Language Copy-Paste Duplication ===
   tests/test_type_defs.py [1:1 - 13:53]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_websocket.py[39m[22m [1:1 - 43:53] (43 lines, 297 tokens)
   tests/test_websocket.py [1:1 - 43:53]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_api.py[39m[22m [14:1 - 255:54] (242 lines, 2077 tokens)
   tests/test_world_api.py [14:1 - 255:54]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_detection_api.py[39m[22m [1:1 - 145:73] (145 lines, 1057 tokens)
   tests/test_world_detection_api.py [1:1 - 145:73]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_detection_worker.py[39m[22m [1:1 - 13:10] (13 lines, 65 tokens)
   tests/test_world_detection_worker.py [1:1 - 13:10]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_detection_worker.py[39m[22m [18:1 - 318:42] (301 lines, 2092 tokens)
   tests/test_world_detection_worker.py [18:1 - 318:42]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_injection.py[39m[22m [1:1 - 19:10] (19 lines, 70 tokens)
   tests/test_world_injection.py [1:1 - 19:10]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_injection.py[39m[22m [21:1 - 256:42] (236 lines, 1755 tokens)
   tests/test_world_injection.py [21:1 - 256:42]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_mentions.py[39m[22m [1:1 - 238:42] (238 lines, 1628 tokens)
   tests/test_world_mentions.py [1:1 - 238:42]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_mining.py[39m[22m [1:1 - 197:94] (197 lines, 1365 tokens)
   tests/test_world_mining.py [1:1 - 197:94]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_prompt.py[39m[22m [1:1 - 177:88] (177 lines, 1102 tokens)
   tests/test_world_prompt.py [1:1 - 177:88]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_store.py[39m[22m [1:1 - 195:33] (195 lines, 1424 tokens)
   tests/test_world_store.py [1:1 - 195:33]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_world_vocab.py[39m[22m [1:1 - 52:41] (52 lines, 346 tokens)
   tests/test_world_vocab.py [1:1 - 52:41]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_ws_session.py[39m[22m [1:1 - 747:68] (747 lines, 4898 tokens)
   tests/test_ws_session.py [1:1 - 747:68]
[1mClone found (python)[22m
 - [1m[32mmutants/tests/test_ws_session.py[39m[22m [211:59 - 223:11] (13 lines, 85 tokens)
   mutants/tests/test_ws_session.py [233:71 - 245:11]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [1772:42 - 1782:8] (11 lines, 57 tokens)
   output.txt [1782:35 - 1792:8]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [1838:44 - 1849:8] (12 lines, 60 tokens)
   output.txt [1849:35 - 1860:8]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [2015:45 - 2026:8] (12 lines, 51 tokens)
   output.txt [2026:35 - 2037:5]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [2037:45 - 2048:8] (12 lines, 51 tokens)
   output.txt [2048:35 - 2059:8]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [2080:39 - 2091:8] (12 lines, 53 tokens)
   output.txt [2091:35 - 2102:8]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [2113:46 - 2124:8] (12 lines, 62 tokens)
   output.txt [2124:35 - 2135:5]
[1mClone found (txt)[22m
 - [1m[32moutput.txt[39m[22m [2168:44 - 2179:8] (12 lines, 56 tokens)
   output.txt [2179:35 - 2190:8]
[1mClone found (python)[22m
 - [1m[32mtests/test_action_economy_actor_resolution.py[39m[22m [1:1 - 11:6] (11 lines, 56 tokens)
   tests/test_action_economy_attack.py [3:1 - 13:4]
[90m┌────────────┬────────────────┬─────────────┬──────────────┬──────────────┬──────────────────┬───────────────────┐[39m
[90m│[39m[31m Format     [39m[90m│[39m[31m Files analyzed [39m[90m│[39m[31m Total lines [39m[90m│[39m[31m Total tokens [39m[90m│[39m[31m Clones found [39m[90m│[39m[31m Duplicated lines [39m[90m│[39m[31m Duplicated tokens [39m[90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m bash       [90m│[39m 6              [90m│[39m 622         [90m│[39m 3503         [90m│[39m 1            [90m│[39m 33 (5.31%)       [90m│[39m 144 (4.11%)       [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m css        [90m│[39m 31             [90m│[39m 3032        [90m│[39m 18428        [90m│[39m 1            [90m│[39m 12 (0.40%)       [90m│[39m 91 (0.49%)        [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m json       [90m│[39m 27             [90m│[39m 19419       [90m│[39m 60970        [90m│[39m 87           [90m│[39m 5020 (25.85%)    [90m│[39m 16154 (26.49%)    [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m markdown   [90m│[39m 180            [90m│[39m 25678       [90m│[39m 481546       [90m│[39m 3            [90m│[39m 41 (0.16%)       [90m│[39m 341 (0.07%)       [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m markup     [90m│[39m 2              [90m│[39m 37          [90m│[39m 417          [90m│[39m 0            [90m│[39m 0 (0.00%)        [90m│[39m 0 (0.00%)         [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m mermaid    [90m│[39m 2              [90m│[39m 68          [90m│[39m 537          [90m│[39m 0            [90m│[39m 0 (0.00%)        [90m│[39m 0 (0.00%)         [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m python     [90m│[39m 613            [90m│[39m 283992      [90m│[39m 1736202      [90m│[39m 6658         [90m│[39m 205161 (72.24%)  [90m│[39m 1216413 (70.06%)  [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m text       [90m│[39m 6              [90m│[39m 906         [90m│[39m 20073        [90m│[39m 5            [90m│[39m 85 (9.38%)       [90m│[39m 1153 (5.74%)      [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m toml       [90m│[39m 2              [90m│[39m 286         [90m│[39m 848          [90m│[39m 1            [90m│[39m 143 (50.00%)     [90m│[39m 424 (50.00%)      [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m tsx        [90m│[39m 29             [90m│[39m 7362        [90m│[39m 51407        [90m│[39m 6            [90m│[39m 75 (1.02%)       [90m│[39m 525 (1.02%)       [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m txt        [90m│[39m 7              [90m│[39m 2770        [90m│[39m 18575        [90m│[39m 11           [90m│[39m 431 (15.56%)     [90m│[39m 4236 (22.80%)     [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m typescript [90m│[39m 23             [90m│[39m 2287        [90m│[39m 12089        [90m│[39m 1            [90m│[39m 13 (0.57%)       [90m│[39m 67 (0.55%)        [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m yaml       [90m│[39m 2              [90m│[39m 52          [90m│[39m 243          [90m│[39m 0            [90m│[39m 0 (0.00%)        [90m│[39m 0 (0.00%)         [90m│[39m
[90m├────────────┼────────────────┼─────────────┼──────────────┼──────────────┼──────────────────┼───────────────────┤[39m
[90m│[39m [1mTotal:[22m     [90m│[39m 930            [90m│[39m 346511      [90m│[39m 2404838      [90m│[39m 6774         [90m│[39m 211014 (60.90%)  [90m│[39m 1239548 (51.54%)  [90m│[39m
[90m└────────────┴────────────────┴─────────────┴──────────────┴──────────────┴──────────────────┴───────────────────┘[39m
[90mFound 6774 clones.[39m
[90mtime: 409.116ms[39m
```

```text
=== Git Churn Hotspots (Top 25 Most Modified Files, Last 200 Commits) ===
     43 .github/BACKLOG.json
     40 docs/requirements/LOG.md
     31 docs/patterns/INDEX.md
     21 app/type_defs.py
     21 app/services/inference_service.py
     20 app/intelligence/prompt_builders.py
     19 app/services/build_services.py
     16 frontend/src/App.tsx
     16 app/services/repos.py
     14 tests/test_tool_calling.py
     14 app/services/tool_service.py
     14 app/schemas/v1.py
     14 app/api/v1/session.py
     14 .github/copilot-instructions.md
     13 frontend/src/lib/api.ts
     13 app/factory.py
     12 frontend/src/index.css
     11 tests/test_sqlite_store.py
     11 tests/test_slash_dispatch.py
     11 tests/test_patterns.py
     11 settings.json
     11 frontend/src/types.ts
     11 frontend/src/components/NarrativeLog.tsx
     11 docs/patterns/architecture/PAT-ARCH-003-prompt-pipeline-in-worker.md
     11 app/intelligence/tools/narrate.py

=== Git Temporal Coupling (Top 20 Co-Changing File Pairs, Last 200 Commits) ===
   9 commits: .github/BACKLOG.json  <-->  docs/requirements/LOG.md
   4 commits: docs/patterns/INDEX.md  <-->  docs/requirements/LOG.md
   4 commits: .github/BACKLOG.json  <-->  docs/patterns/INDEX.md
   3 commits: dupes.txt  <-->  keys.txt
   3 commits: app/factory.py  <-->  corpus.txt
   3 commits: all_files.txt  <-->  keys.txt
   3 commits: all_files.txt  <-->  dupes.txt
```

