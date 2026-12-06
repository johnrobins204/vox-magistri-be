---
id: SPEC-0041
requirement: REQ-0053
adr: ADR-0035
status: draft
date: 2026-12-06
---

# Hybrid rules search and adjudicator-narrator contracts

## 1. Requirement

[REQ-0053](../requirements/LOG.md#req-0053). ADR:
[ADR-0035](../adr/0035-hybrid-rules-search-and-adjudicator-narrator-contracts.md)
(proposed, option A / P1).

- Ollama embedding is optional; lexical rules retrieval and its flagged training
  fallback remain available when no model, response, or compatible vector exists.
- Hybrid retrieval uses a query vector only for the initial rules selection;
  dimension mismatches are treated as absent semantic scores, not as errors.
- Adjudication consumes copied post-commit turn state. Its proposed character
  consequences are metadata only and MUST NOT mutate a character.
- Both model stages use closed Pydantic results carried in one fenced `json`
  object; failed parsing or inference has a deterministic, typed fallback.
- Narration remains post-commit display state under PAT-ARCH-022, and model
  transport remains owned by the inference service under PAT-ARCH-003 and ADR-0019.

## 2. Test Spec

All model-facing tests use fakes; no test requires Ollama or a network. Python
tests use `pytest`; write each package's tests before its production edits.

### WP-1

All tests in `tests/test_ollama_embeddings.py` and `tests/test_rules_hybrid_search.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-1.1 | Empty and populated optional Ollama embedding settings | `embedding_model`/`embedding_dimensions` default to `None`; a positive configured dimension is accepted and an invalid value is rejected |
| T-1.2 | `OllamaClient.embed` and the service-owned locked wrapper | The Ollama embed endpoint is reached with the configured model/input; `InferenceService.embed` returns `list[float]` and the shared lock is used |
| T-1.3 | `/rules` with an embedding-capable fake and vector-bearing catalog | Exactly one question embedding precedes the first `select_rules` call, and that call receives the query vector; selected ids still obey budget/edition/dedupe rules |
| T-1.4 | Embedding failure, no model, mismatched configured dimension, or a rule vector of another length | Retrieval continues lexically without raising and may use the existing query-expansion/final-answer path; mismatched vectors contribute no semantic score |
| T-1.5 | Hybrid ranking where a lexical match ties but semantic scores differ | The compatible semantic vector changes only the hybrid ranking, while no-vector callers preserve the established deterministic lexical order |

### WP-2

All tests in `tests/test_adjudication_contracts.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-2.1 | Valid adjudicator and narrator fenced JSON | Each value validates to the corresponding frozen, `extra="forbid"` Pydantic model, including proposed character consequences |
| T-2.2 | Raw JSON, prose outside the fence, multiple fences, wrong fence language, wrong types, or unknown fields | Parsing raises one typed contract error; no partial/coerced object is returned |
| T-2.3 | Pure state assembly from prompt, committed turn, evidence, encounter, and character snapshots | The returned `AdjudicationState` is complete and deterministic; deep copies differ from the caller's mutable inputs and the inputs remain unchanged |
| T-2.4 | Missing optional character/encounter data | Assembly succeeds with explicit empty values rather than store reads or invented entities |
| T-2.5 | A proposed character consequence | The proposal is serializable metadata and `assemble_adjudication_state` performs no mutation method, store call, or I/O |

### WP-3

All tests in `tests/test_adjudication_pipeline.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-3.1 | Successful pipeline with a strict-state stub | Inference is called exactly twice in adjudicator-then-narrator order; each output is parsed as fenced JSON and the result contains narration plus validated adjudication metadata |
| T-3.2 | Adjudicator transport error or invalid fenced result | The pipeline emits a deterministic Pydantic `AdjudicationOutcome`, records `adjudicator` in `fallbacks`, still calls the narrator once, and does not raise |
| T-3.3 | Narrator transport error or invalid fenced result | The pipeline returns deterministic text derived from the validated adjudication outcome and records `narrator` in `fallbacks` |
| T-3.4 | Adjudication setting disabled | No adjudicator call occurs; the narrator receives the same deterministic fallback outcome and metadata and the run remains valid |
| T-3.5 | Prompts and returned metadata | Prompts contain closed-schema/fenced-JSON directives without uncaught caller objects; metadata includes `adjudication`, `fallbacks`, and `proposed_character_consequences`, with no prompt or model response logged |

### WP-4

All tests in `tests/test_turn_commit_adjudication.py`; existing
`tests/test_turn_commit_workflow.py` remains passing.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-4.1 | Production service construction and structured `commit_turn` wiring | `build_services()` creates one pipeline from the public inference service and injects it into `TurnWorkflowService`; no route or service accesses `OllamaClient` directly |
| T-4.2 | A committed turn with action evidence and player prompt | The pipeline receives a copied state snapshot after the authoritative store commit; the snapshot includes the committed turn, evidence, encounter, and current character |
| T-4.3 | Pipeline success or fallback narration | The assistant reply and API result expose `narration`, adjudication metadata, fallback markers, and proposed character consequences; narrative `meta.kind` and reply linkage remain intact |
| T-4.4 | Proposed consequence attempts to name a character field | No character/mutation/session-state write is performed; pre/post character data are equal and the committed mechanics are unchanged |
| T-4.5 | Pipeline display failure after commit | Commit remains authoritative, `display_failed` remains retryable, and no second mechanics/tool commit occurs; the response still exposes action evidence |
| T-4.6 | Direct `/narrate` invocation | It retains its existing one-stage tool behavior and is not silently converted into the commit pipeline |

### WP-5

All tests in `tests/test_adjudication_cleanup.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-5.1 | Repository source scan | `app/models/system/` and imports of `app.models.system` are absent |
| T-5.2 | Adjudication imports | All adjudication request/result contracts import from `app.schemas/`, and `app/schemas/adjudication.py` remains importable without a model-side dependency |

## 3. Work Packages

### WP-1: Optional embedding transport and hybrid first-pass rules retrieval

- **Files:** `app/config.py`, `settings.json`, `app/intelligence/client.py`,
  `app/type_defs.py`, `app/services/inference_service.py`,
  `app/intelligence/tools/rules.py`, `app/intelligence/embeddings.py`,
  `tests/test_ollama_embeddings.py` (new),
  `tests/test_rules_hybrid_search.py` (new).
- **Inputs:** `Rule.vector` is the cached `list[float]`; `select_rules(question,
  rules, budget_chars, query_vector=None)` and `cosine_similarity` already
  provide pure selection; `/rules` reads only the in-memory catalog and may
  query-expand only through `context["inference"].generate`.
- **Outputs:** `OllamaSettings.embedding_model: str | None` and
  `embedding_dimensions: int | None` (positive when set), represented as
  `null` in checked-in `settings.json`; an `embed(text, model=None)` client
  method and `InferenceService.embed(text)` locked by the service; `/rules`
  embeds the non-empty question once when an embedding model is configured,
  catches embed/shape failures fail-soft, and supplies the compatible vector to
  only its initial `select_rules` call. Selection treats unequal/non-finite
  vectors and configured-dimension mismatches as no semantic score.
- **Acceptance criteria:** T-1.1-T-1.5 pass. With configuration absent or an
  embedding failure, observable grounding, source metadata, disclaimer, budget,
  dedupe, query expansion, and final generation behavior is unchanged from
  PAT-ARCH-009. `app/intelligence/embeddings.py` stays pure and contains no
  transport. All Ollama HTTP remains inside `OllamaClient`, reached through the
  service-owned lock, and logs contain no question, prompt, or vector values.
- **Patterns used/created:** PAT-ARCH-003, PAT-ARCH-004, PAT-ARCH-009, and
  PAT-CODE-001 apply. No pattern created.

### WP-2: Closed adjudication schemas, fenced JSON parser, and pure state assembly

- **Files:** `app/schemas/adjudication.py` (new),
  `app/intelligence/adjudication.py` (new),
  `tests/test_adjudication_contracts.py` (new).
- **Inputs:** callers provide plain JSON-compatible values for `player_intent`,
  an immutable/copyable committed-turn dict, `action_evidence: list[dict]`,
  `encounter: dict | None`, and `character: dict | None`; the current prompt
  builder's outcome vocabulary is `success | fail | partial`.
- **Outputs:** frozen `extra="forbid"` Pydantic models `MechanicalConsequence`,
  `ProposedCharacterConsequence`, `AdjudicationOutcome`,
  `NarratorOutcome`, `AdjudicationState`, and `PipelineResult`. The consequence
  proposal carries `character_id: str` and `detail: str` plus no mutation
  command/patch. `AdjudicationOutcome` retains bounded `reason`, `targets`,
  mechanical `consequences`, `proposed_character_consequences`, and `notes`;
  `NarratorOutcome` has non-empty `narration`. A parser accepts exactly one
  ```json ... ``` fence with only whitespace outside it, decodes one object,
  validates in strict mode, and raises a dedicated `AdjudicationContractError`.
  `assemble_adjudication_state(...)` deep-copies the supplied values, rejects
  non-JSON state, and performs no store access, model call, mutation, logging,
  or I/O.
- **Acceptance criteria:** T-2.1-T-2.5 pass. Pydantic does not coerce strings to
  booleans/numbers, extra fields fail, every frozen output supports
  `model_dump(mode="json")`, and the assembly function is deterministic and
  referentially pure. Contract classes live only under `app/schemas/`; no
  `app.models.system` import is introduced.
- **Patterns used/created:** PAT-ARCH-003's pure-builder boundary applies.
  PAT-ARCH-005's closed Pydantic conventions apply. No pattern created.

### WP-3: Strict two-stage adjudicator-to-narrator service with fallbacks

- **Files:** `app/intelligence/prompt_builders.py`,
  `app/services/adjudication_pipeline.py` (new),
  `tests/test_adjudication_pipeline.py` (new).
- **Inputs:** `assemble_adjudication_state` and the closed models/parser in
  `app/intelligence/adjudication.py` and `app/schemas/adjudication.py`;
  `InferenceService.generate(prompt: str) -> str`; configured
  `prompts.enable_adjudication`, voice fields, and `NarratorVoiceParams`.
- **Outputs:** pure `build_adjudication_prompt(state)` and
  `build_adjudication_narrator_prompt(outcome, state, voice)` builders, each
  requiring exactly one fenced JSON response. `AdjudicationPipeline.run(state,
  voice)` calls the adjudicator first, validates its fence, calls the narrator
  with only the validated outcome/state, and returns a `PipelineResult`.
  Adjudicator failure or `enable_adjudication=False` selects deterministic
  `AdjudicationOutcome` derived solely from bounded state/action evidence.
  Narrator failure selects bounded deterministic narration derived from that
  validated outcome. `PipelineResult` metadata exposes `adjudication`,
  `fallbacks: list[Literal["adjudicator","narrator"]]`, and
  `proposed_character_consequences`, never prompts or raw model text. The
  pipeline never reads a store or invokes a mutation/tool.
- **Acceptance criteria:** T-3.1-T-3.5 pass. One normal run means exactly two
  locked public inference calls; one adjudicator fallback means one narrator
  call; all model failures terminate with a typed, serializable result. The
  standalone `/narrate` tool and opening-narration endpoint are unchanged.
  Count/type-only logging uses `get_logger`, and proposal data is copied rather
  than mutated or applied.
- **Patterns used/created:** PAT-ARCH-003 prompt purity, PAT-ARCH-004 service
  boundary, PAT-ARCH-022 display-state separation, and PAT-CODE-001 apply. No
  pattern created.

### WP-4: Post-commit pipeline wiring, metadata, and non-mutation guarantee

- **Files:** `app/services/build_services.py`,
  `app/services/turn_workflow_service.py`, `app/schemas/turn.py`,
  `tests/test_turn_commit_adjudication.py` (new).
- **Inputs:** `AdjudicationPipeline.run` accepts an `AdjudicationState` and
  narrator voice and returns `PipelineResult`; `assemble_adjudication_state`
  is pure; `SessionStore.commit_turn` is the authoritative atomic mechanics
  commit; existing `save_committed_turn_display` stores retryable display state;
  `/turn-workflow` returns `TurnCommitResultResp`.
- **Outputs:** `build_services()` constructs one pipeline with the existing
  public inference service and injects it into `TurnWorkflowService`. After
  `commit_turn` succeeds, the workflow copies the committed turn, action
  evidence/outcomes, encounter, current character, and player prompt into a
  state model, runs the pipeline, and uses its narration instead of invoking
  the narrate tool for committed-turn display. Reply metadata and the
  `TurnCommitResultResp.narration` object include the pipeline's adjudication,
  fallbacks, and proposed consequences. A pipeline exception that escapes after
  commit is display-only and follows the existing retryable `display_failed`
  behavior; it MUST NOT rerun tools or mechanics.
- **Acceptance criteria:** T-4.1-T-4.6 and existing turn commit workflow tests
  pass. The state snapshot is assembled after the one authoritative commit and
  before any display write. No adjudication code or turn workflow calls a
  character setter, mutation service, action-economy commit, or store commit
  to apply a proposal. Message kind/reply linkage, action evidence, committed
  turn identity, and idempotent display semantics are preserved.
- **Patterns used/created:** PAT-ARCH-001/002 keep store access at the service
  boundary; PAT-ARCH-003 owns transport; PAT-ARCH-013 preserves message kind;
  PAT-ARCH-018/021 own real mutations; PAT-ARCH-020/022 keep narration after
  commit. No pattern created.

### WP-5: Remove unused C#-port placeholder models

- **Files:** `app/models/system/rule.py`, `app/models/system/combat.py`,
  `app/models/system/concept.py`, and then the `app/models/system/` directory;
  `tests/test_adjudication_cleanup.py` (new).
- **Inputs:** those three files are empty, have no imports/callers, and the
  retained live contracts are `app/schemas/adjudication.py`,
  `app/schemas/turn.py`, and the existing reference `Rule` in
  `app/reference/rules.py`.
- **Outputs:** deletion of all three placeholder files and the empty
  directory; source-level cleanup tests that forbid `app.models.system` and
  verify adjudication contracts remain under `app/schemas/`.
- **Acceptance criteria:** T-5.1-T-5.2 pass. No replacement model package is
  created under `app/models/system/`, and no adjudication class moves from
  `app/schemas/` to `app/models/`.
- **Patterns used/created:** PAT-ARCH-005's explicit schema placement applies.
  No pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** local Ollama may lack the configured embed model, and small models may violate JSON fences; both are fail-soft by design and vector/fallback behavior is tested.
- **Rollback plan:** disable `ollama.embedding_model` for lexical-only rules and remove pipeline injection to retain existing display behavior; deletions are isolated empty placeholders with no migration.
- **Patterns applied/created:** PAT-ARCH-001/002/003/004/005/009/013/018/019/020/021/022 and PAT-CODE-001 applied; no new pattern created.
- **Non-goals:** generating or committing rule-dataset vectors, vector databases, alternate providers, automatic character mutations, replay/repair UI, or production scaling.
