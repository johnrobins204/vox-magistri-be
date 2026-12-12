---
id: SPEC-0059
requirement: REQ-0071
adr: ADR-0049
status: accepted
date: 2026-12-11
---

# Canonical prompt-building package

## 1. Requirement
[REQ-0071](../requirements/LOG.md#req-0071). Governing architecture: [ADR-0049](../adr/0049-canonical-prompt-building-package.md) (accepted).

- `app.intelligence.prompts` owns all prompt text/assembly; callers use its facade.
- Builders are pure/deterministic and accept explicit values; callers retain I/O, state selection, model calls, parsing, logging and failures.
- Preserve exact bytes, ordering, bounds, fences and distinct world/session formats unless a later ADR changes them.
- Characterize before retiring duplicate/compatibility surfaces; add no deprecation shims.
- Design gate: human acceptance of ADR-0049, PAT-ARCH-028 and the PAT-ARCH-003 amendment is satisfied.

## 2. Test Spec
Run tests offline with literals/fakes. Characterization precedes edits and pins contractual bytes/shape; caller tests pin unchanged passage to the inference boundary. Structural checks cover only the named inventory, not ordinary `prompt` arguments.

### WP-1
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-1.1 | Every supported builder family; chat, side-chat, recap, encounter, world, adjudicator/narrator, rules, monster, campaign, opening, expansion, turn-plan, session and both world-guidance bytes match baseline | `tests/test_prompt_canonical_package.py`, `tests/test_prompt_builders.py`, `tests/test_adjudication_pipeline.py`, `tests/test_opening_narration.py`, `tests/test_query_expansion.py`, `tests/test_turn_plan_guide.py` |
| T-1.2 | Pure/non-mutating inputs; equivalent calls are deterministic, inputs stay equal, and builders perform no store, settings-file, model or network access | `tests/test_prompt_canonical_package.py`, `tests/test_prompt_builders.py` |
| T-1.3 | Production imports/construction; every builder import and inline owner is classified as migrating, retained orchestration or retiring duplicate | `tests/test_prompt_canonical_package.py`, `tests/test_prompt_cleanup.py`, `tests/test_patterns.py` |

### WP-2
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-2.1 | Facade chat imports; exports resolve once and prior chat behavior is available from `app.intelligence.prompts` | `tests/test_prompt_canonical_package.py` |
| T-2.2 | System/side-chat/chat lists; characterized ordering, filtering/truncation, narrative-only, voice, character, world, campaign, recap and encounter behavior survives | `tests/test_prompt_builders.py`, `tests/test_prompt_pipeline.py`, `tests/test_character_section.py`, `tests/test_sidechat_prompt.py`, `tests/test_recap_builder.py`, `tests/test_encounter_prompt.py`, `tests/test_campaign_setup_narrator.py` |
| T-2.3 | Chat worker/narrator/tool paths; they use only the facade and pass characterized prompts unchanged to the service-owned model boundary | `tests/test_prompt_pipeline.py`, `tests/test_world_injection.py`, `tests/test_slash_dispatch.py` |
| T-2.4 | Migrated chat/package scan; builders are pure, callers retain state/config selection, and no caller imports a legacy prompt module | `tests/test_patterns.py`, `tests/test_prompt_canonical_package.py` |

### WP-3
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-3.1 | Facade one-shots; exact adjudication/narrator/rules/monster/campaign strings, JSON fences and `last-turn` branches survive | `tests/test_adjudication_pipeline.py`, `tests/test_rules_prompt.py`, `tests/test_monster_tool.py`, `tests/test_campaign_prompt.py` |
| T-3.2 | One-shot callers; each uses the facade, invokes the same inference API once at the same point, and preserves parsing, fallback and errors | `tests/test_adjudication_pipeline.py`, `tests/test_campaign_prompt_api.py`, `tests/test_rules_tool.py`, `tests/test_monster_tool.py` |
| T-3.3 | Typed serialization; Pydantic/mapping inputs serialize deterministically with bounded/safe JSON and remain unmodified | `tests/test_prompt_canonical_package.py`, `tests/test_adjudication_pipeline.py` |
| T-3.4 | Migrated one-shot scan; callers contain no prompt text while retaining invocation and result interpretation | `tests/test_patterns.py`, `tests/test_prompt_canonical_package.py` |

### WP-4
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-4.1 | Opening from explicit inputs; canon matching, entity order/budget, optional scenario and narrator bytes match baseline without settings-global reads | `tests/test_opening_narration.py`, `tests/test_prompt_canonical_package.py` |
| T-4.2 | Expansion/turn-plan prompts; exact bytes, truncation and rules context survive with existing model-call/failure contracts | `tests/test_query_expansion.py`, `tests/test_turn_plan_guide.py` |
| T-4.3 | Outliers end to end; callers select/load state, invoke builder and existing collaborator once, and preserve replies, fallbacks and log redaction | `tests/test_opening_narration.py`, `tests/test_rules_tool.py`, `tests/test_turn_plan_guide.py` |
| T-4.4 | Active-outlier scan; `opening_narration.py`, `query_expansion.py` and `turn_plan_guide.py` retain orchestration but no assembled LLM text | `tests/test_patterns.py`, `tests/test_prompt_canonical_package.py` |

### WP-5
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-5.1 | Preserved public formats; session, long/compact world guidance and tool-intent formats are byte-compatible and intentionally named on the facade | `tests/test_prompt_canonical_package.py`, `tests/test_prompt_cleanup.py` |
| T-5.2 | Retired legacy paths; `prompt_builders.py`, `prompting.py`, `world_guide.py`, `intent_prompt_builder.py` and legacy `prompts.py` are not importable | `tests/test_prompt_cleanup.py` |
| T-5.3 | Final ownership; every model prompt is below `app/intelligence/prompts/`, old allowlist/inventory are empty, and callers import facade symbols | `tests/test_patterns.py`, `tests/test_prompt_canonical_package.py` |
| T-5.4 | Focused/full Python suites; characterization, integrations and full `pytest` show no REQ-0071 regression | `tests/test_prompt_canonical_package.py`, `tests/test_patterns.py`; `pytest` |
| T-5.5 | Architecture docs; PAT-ARCH-003 names the canonical package, preserves chat ordering/purity and governs one-shots through PAT-ARCH-028 | `tests/test_patterns.py`, `docs/patterns/architecture/PAT-ARCH-003-prompt-pipeline-in-worker.md`, `docs/patterns/INDEX.md` |

### WP-6
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-6.1 | Final chat list from selected state; campaign, encounter, character, recap and canon-world ordering/bounds remain byte-compatible, leaving only service selection/invocation | `tests/test_prompt_canonical_package.py`, `tests/test_prompt_pipeline.py` |
| T-6.2 | Adversarial adjudication state; both views cap lists/mappings, replace non-finite numbers deterministically, preserve inputs and retain the complete prompt contract | `tests/test_prompt_canonical_package.py`, `tests/test_adjudication_pipeline.py` |
| T-6.3 | Export/assembly ownership; no private helper is public, production uses the facade, and external system/message concatenation or mutation is rejected | `tests/test_patterns.py`, `tests/test_prompt_canonical_package.py` |

### WP-7
| ID | Exercise; expected observable outcome | Target |
|---|---|---|
| T-7.1 | Generic `Mapping` adjudication state/outcome; adjudicator/narrator accept Pydantic or any `collections.abc.Mapping`, preserve characterized prompts and do not mutate inputs | `tests/test_prompt_canonical_package.py`, `tests/test_adjudication_pipeline.py` |
| T-7.2 | Nested/cyclic/non-finite narrator inputs; one deterministic bounded serializer handles recursion, repeated/cyclic references and non-finite numbers in both stages without exception, expansion or mutation; over-depth/cycles become `null`, collection cap stays 20 | `tests/test_prompt_canonical_package.py`, `tests/test_adjudication_pipeline.py` |
| T-7.3 | Production-wide assembly ratchet; every `app/**/*.py` owner outside `app/intelligence/prompts/` is checked, and concatenation, mutation or inline inference text is rejected except by explicit narrow allowlist | `tests/test_patterns.py` |
| T-7.4 | Public facade allowlist; `app.intelligence.prompts.__all__` exactly matches the named supported-export set, with no helper/private, wildcard or accidental export | `tests/test_patterns.py`, `tests/test_prompt_canonical_package.py` |

## 3. Work Packages

### WP-1: Characterize prompt behavior and migration ownership
- **Code-writer:** Python Developer
- **Files:** `tests/test_prompt_canonical_package.py` (new), `tests/test_prompt_cleanup.py`, `tests/test_patterns.py`, `tests/test_prompt_builders.py`, `tests/test_adjudication_pipeline.py`, `tests/test_opening_narration.py`, `tests/test_query_expansion.py`, `tests/test_turn_plan_guide.py`.
- **Inputs:** Accepted ADR-0049/PAT-ARCH-028 and PAT-ARCH-003 gate. Baseline modules: `app/intelligence/prompt_builders.py`, `prompting.py`, `prompts.py`, `world_guide.py`, `intent_prompt_builder.py`, `query_expansion.py`, `app/services/opening_narration.py`, `turn_plan_guide.py`.
- **Outputs:** Exact-output characterization for every live/duplicate format, purity/non-mutation checks, production construction inventory, and no production edit.
- **Acceptance criteria:** T-1.1–T-1.3 pass before migration. No format is normalized/discarded; ambiguous bytes stay pinned. Missing sign-off blocks later work.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-028; none created.

### WP-2: Create the canonical facade and migrate chat construction
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/__init__.py` (new), `app/intelligence/prompts/chat.py` (new), `app/intelligence/voice_config.py` (new), `app/intelligence/prompts.py` (remove), `app/services/inference_service.py`, `app/services/tool_service.py`, `app/intelligence/tools/narrate.py`, `app/type_defs.py`; tests `tests/test_prompt_canonical_package.py`, `tests/test_prompt_builders.py`, `tests/test_prompt_pipeline.py`, `tests/test_world_injection.py`, `tests/test_slash_dispatch.py`, `tests/test_character_section.py`, `tests/test_character_wiring.py`, `tests/test_sidechat_prompt.py`, `tests/test_world_prompt.py`, `tests/test_recap_builder.py`, `tests/test_encounter_prompt.py`, `tests/test_campaign_setup_narrator.py`, `tests/test_narrative_only_prompt.py`, `tests/test_messages_corrections.py`, `tests/test_canon_prompt.py`.
- **Inputs:** Passing characterization/design gate; characterized system, side-chat, tool-guide, character, world, recap, encounter, campaign and history builders. Inference loads voice once; callers select state. `prompt_builders.py` may temporarily retain other formats.
- **Outputs:** Narrow facade, pure `prompts/chat.py` builders, separate voice loader, migrated imports and removal of conflicting legacy `prompts.py`.
- **Acceptance criteria:** T-2.1–T-2.4 pass. Preserve PAT-ARCH-003 ordering/filtering/bounds, voice fallback/logging and service-owned transport. Chat builders use no I/O/globals/stores/services; add no alias.
- **Patterns used/created:** PAT-ARCH-003, PAT-ARCH-025, PAT-ARCH-028, PAT-SPEC-001; none created.

### WP-3: Migrate adjudication and one-shot tool prompts
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/__init__.py`, `app/intelligence/prompts/one_shot.py` (new), `app/services/adjudication_pipeline.py`, `app/api/v1/campaign.py`, `app/intelligence/tools/rules.py`, `app/intelligence/tools/monster.py`; tests `tests/test_prompt_canonical_package.py`, `tests/test_adjudication_pipeline.py`, `tests/test_rules_prompt.py`, `tests/test_rules_tool.py`, `tests/test_monster_tool.py`, `tests/test_campaign_prompt.py`, `tests/test_campaign_prompt_api.py`.
- **Inputs:** Passing facade/chat migration and characterization of adjudicator, adjudication narrator, narrator, rules, monster and campaign-premise construction; services own inference/parsing/exceptions.
- **Outputs:** Pure one-shot builders under the package and exported by the facade; callers pass serialized mappings/models or selected plain data.
- **Acceptance criteria:** T-3.1–T-3.4 pass. Preserve exact directives, JSON serialization, fences, bounded values, `last-turn` branch and public results. Parsing/invocation remain outside; callers reconstruct no prompt strings and other orchestration is unchanged.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-023, PAT-ARCH-028; none created.

### WP-4: Extract active service and tool prompt outliers
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/__init__.py`, `app/intelligence/prompts/workflow.py` (new), `app/services/opening_narration.py`, `app/intelligence/query_expansion.py`, `app/services/turn_plan_guide.py`, `app/intelligence/tools/rules.py`; tests `tests/test_prompt_canonical_package.py`, `tests/test_opening_narration.py`, `tests/test_query_expansion.py`, `tests/test_rules_tool.py`, `tests/test_turn_plan_guide.py`, `tests/test_patterns.py`.
- **Inputs:** Existing facade and characterized opening/expansion/planner behavior. Opening service retains settings/state selection; expansion retains injected generation and fail-soft logging; `TurnPlanGuide` retains validation, lookup, parsing and fallback.
- **Outputs:** Pure `prompts/workflow.py` builders on the facade and used by active modules; I/O, lookup, invocation and response/error handling remain outside.
- **Acceptance criteria:** T-4.1–T-4.4 pass. Preserve exact prompt text, query normalization, lookup limits, exception redaction, output contracts and call counts. Builders read no config/collaborators; outliers assemble no inline prompt.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-025, PAT-ARCH-028; none created.

### WP-5: Preserve named formats, retire old surfaces and close the ratchet
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/__init__.py`, `app/intelligence/prompts/formats.py` (new), `app/intelligence/prompt_builders.py`, `app/intelligence/prompting.py`, `app/intelligence/world_guide.py`, `app/intelligence/intent_prompt_builder.py`, `app/intelligence/__init__.py`, `docs/patterns/architecture/PAT-ARCH-003-prompt-pipeline-in-worker.md`, `docs/patterns/INDEX.md`; tests `tests/test_prompt_canonical_package.py`, `tests/test_prompt_cleanup.py`, `tests/test_patterns.py`, `tests/test_prompt_builders.py`, `tests/test_adjudication_pipeline.py`, `tests/test_rules_prompt.py`, `tests/test_rules_tool.py`, `tests/test_monster_tool.py`, `tests/test_campaign_prompt.py`, `tests/test_character_section.py`, `tests/test_character_wiring.py`, `tests/test_sidechat_prompt.py`, `tests/test_recap_builder.py`, `tests/test_encounter_prompt.py`, `tests/test_world_prompt.py`, `tests/test_narrative_only_prompt.py`, `tests/test_messages_corrections.py`, `tests/test_campaign_setup_narrator.py`, `tests/test_prompt_pipeline.py`.
- **Inputs:** Characterization/focused suites pass; ADR-0049 authorizes PAT-ARCH-003 amendment. Session, both world-guidance forms and intent extraction remain intentional named builders even if old modules become unused.
- **Outputs:** Supported formats move below `prompts/` onto the facade; old files disappear; imports/exports change; inventory linter permits construction only there. PAT-ARCH-003 names ownership without changing chat semantics.
- **Acceptance criteria:** T-5.1–T-5.5 pass. No old alias module or unlisted owner survives; behavior remains exact; full suite has no regression; accepted architecture docs reflect ownership.
- **Patterns used/created:** PAT-ARCH-003, PAT-SPEC-001, PAT-ARCH-028; none created.

### WP-6: Close final assembly and cleanup ratchets
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/__init__.py`, `app/intelligence/prompts/chat.py`, `app/intelligence/prompts/one_shot.py`, `app/services/inference_service.py`; tests `tests/test_prompt_canonical_package.py`, `tests/test_prompt_pipeline.py`, `tests/test_prompt_builders.py`, `tests/test_world_prompt.py`, `tests/test_adjudication_pipeline.py`, `tests/test_patterns.py`.
- **Inputs:** Accepted facade/migrated builders and characterized chat/adjudication formats. Service retains state/config selection, fail-soft reads, logging and model calls; package receives explicit selected values.
- **Outputs:** Facade-owned pure final chat assembly including canon world; one bounded finite-safe deterministic serializer for both adjudication views; intentional exports and linters rejecting local assembly/private exports.
- **Acceptance criteria:** T-6.1–T-6.3 pass. Preserve ordering, filtering, budgets, bytes and call/error contracts. `inference_service.py` concatenates, injects or mutates no prompt content; facade ownership cannot be bypassed. Prompts show list/mapping bounds and `NaN`/`Infinity` handling. Focused/full prompt suites pass without unrelated inventory relaxation.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-003, PAT-ARCH-028; none created.

### WP-7: Close adjudication serializer and ownership loopholes
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/prompts/one_shot.py`, `app/intelligence/prompts/__init__.py`, `tests/test_prompt_canonical_package.py`, `tests/test_adjudication_pipeline.py`, `tests/test_patterns.py`.
- **Inputs:** Canonical facade and WP-6 migration exist; adjudication bytes, inference call points, parsing/fallback contracts and the 20-entry collection bound are characterized.
- **Outputs:** One pure adjudicator/narrator serializer with generic `Mapping` normalization, cycle/depth termination and finite-safe output; exact facade export allowlist and repository-wide prompt-assembly ratchet.
- **Acceptance criteria:** T-7.1–T-7.4 pass. Pydantic or `Mapping` state/outcome is accepted consistently; supported keys stay string-only and inputs unmodified; narrator compatibility/`last-turn` sections use the same bounded finite-safe policy. Cycles/nesting beyond the explicit depth become deterministic `null`; unsupported values expose no representations/addresses. The ratchet covers all production Python outside the package with only explicit justified exceptions and no new prompt owner. `__all__` exactly equals the test allowlist, with no private/accidental exports. Ordinary finite-input bytes and parsing, fallback, calls and errors remain unchanged; focused suites and `tests/test_patterns.py` pass.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-028; none created.

## 4. Other Details
- **Risks:** Whitespace/order drift, conflated world formats, AST false positives, or test imports hiding a caller.
- **Rollback plan:** Reverse one package at a time to exact characterization; retain old surfaces until caller/facade tests pass.
- **Patterns applied/created:** PAT-ARCH-003, PAT-ARCH-023, PAT-ARCH-025, PAT-ARCH-028, PAT-SPEC-001; none created.
- **Sign-off:** Human acceptance of ADR-0049, PAT-ARCH-028 and PAT-ARCH-003 is recorded; proceed package by package.
- **Non-goals:** Semantic/model/API/transport changes, prompt features, frontend, hardening, or unapproved requirement/ADR/pattern creation.
