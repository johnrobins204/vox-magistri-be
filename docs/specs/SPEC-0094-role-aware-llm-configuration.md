---
id: SPEC-0094
requirement: REQ-0105
adr: ADR-0074
status: draft
date: 2026-12-18
---

# Role-aware LLM configuration

## 1. Requirement

[REQ-0105](../requirements/LOG.md#req-0105). Proposed
[ADR-0074](../adr/0074-role-aware-llm-configuration.md) selects a
service-owned role/profile resolver.

- **Acceptance gate G0 — complete:** human acceptance of ADR-0074 and
  PAT-ARCH-033, plus explicit sign-off to refine PAT-ARCH-029's fixed-model rule,
  was recorded on 2026-12-18. The accepted amendment requires standard JSON;
  comments are rejected and no JSON-with-comments parser is introduced.
- One strict typed shape owns `ollama.active_model`, optional
  `ollama.verifier_model`, `llm_models.defaults` and `llm_models.models`; the
  pre-launch `model`/`default_options` names are not aliases.
- Inference declares `adjudication` or `narration` before transport. The service
  resolves model, `think`, `num_ctx`, role temperature and optional samplers for
  both chat and streaming without permitting caller model/profile bypasses.
- Adjudication prefers `verifier_model` and otherwise uses `active_model`;
  narration uses `active_model`. Invalid JSON, comments, schema errors and
  unknown selected model IDs fail visibly.
- The notebook, About/OpenAPI contract and tests consume the same current shape;
  no legacy metadata or compatibility field remains.

## 2. Test Spec

All implementation is test-first. **G0 means explicit human acceptance of
ADR-0074 and proposed PAT-ARCH-033 plus sign-off to refine PAT-ARCH-029's
fixed-model rule.** After that evidence is recorded, each writer adds the listed
tests first, runs them to observe the expected red failure, then implements only
that package and runs its named focused gate. Python tests use the repository
venv; frontend tests run from `frontend/`.

### WP-1

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-CFG-01 | Valid active/verifier IDs, defaults and per-model overrides produce typed settings; omitted verifier remains `None` | `tests/inference/test_llm_settings.py` |
| LLM-CFG-02 | Unknown active/verifier IDs, invalid profile values and unknown fields fail validation | same |
| LLM-CFG-03 | A strict settings JSON fixture loads; malformed JSON or JSON comments raise the configuration error rather than defaults | same |
| LLM-CFG-04 | Legacy `ollama.model` and `ollama.default_options` are rejected, including environment override attempts, and checked-in `settings.json` parses as strict JSON | same and `tests/architecture/test_inference_architecture.py` |

### WP-2

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-PROFILE-01 | Adjudication resolves verifier when present and active otherwise; narration resolves active; profile metadata reports the chosen role/model without transport calls | `tests/inference/test_llm_profiles.py` |
| LLM-PROFILE-02 | Defaults merge with the selected model profile, then the role temperature is applied last; `think`, `num_ctx` and optional samplers reach `ChatRequestOptions` and absent values are omitted | same |
| LLM-PROFILE-03 | Caller model/options cannot replace the effective profile; per-call format and cancellation remain allowable while profile/model overrides fail explicitly | same |
| LLM-PROFILE-04 | The public inference protocol carries a closed role and exposes the same resolver for direct and streamed calls | `tests/architecture/test_inference_architecture.py` |

### WP-3

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-WORKFLOW-01 | Registered adjudication/narration steps identify distinct `adjudication` and `narration` roles per provider call, and a verifier/active split is observable in recorded calls | `tests/inference/test_inference_workflows.py` |
| LLM-WORKFLOW-02 | Registered rules and plain-chat provider calls carry an explicit role; missing or unknown roles fail before an Ollama call | same |
| LLM-WORKFLOW-03 | Retries preserve the step's role/profile, traces remain redacted and one final commit still occurs | `tests/inference/test_inference_workflows.py` |
| LLM-WORKFLOW-04 | Structural inventory finds no production workflow provider signature that omits role or allows a caller-selected model | `tests/architecture/test_inference_architecture.py` |

### WP-4

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-RUNTIME-01 | Worker `chat_stream` receives the narration profile's exact model, temperature, `think`, `num_ctx` and configured samplers | `tests/inference/test_inference_streaming.py` |
| LLM-RUNTIME-02 | Direct service-backed chat receives the declared role profile, with identical resolved values for the same role as streaming | `tests/inference/test_llm_profiles.py` |
| LLM-RUNTIME-03 | Cancellation, queue serialization, token publication, final persistence and provider-error redaction remain unchanged while profiles are applied | `tests/inference/test_inference_streaming.py` |

### WP-5

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-CALL-01 | Opening narration and campaign suggestion declare narration; turn-plan generation declares adjudication; no direct route calls a raw client | `tests/api/test_turn_api.py`, `tests/api/test_campaign_prompt_api.py`, `tests/turn/test_turn_plan_guide.py` |
| LLM-CALL-02 | Plain-chat tool submissions distinguish narration from mechanical/adjudication intent and cannot omit the role | `tests/tools/test_slash_dispatch.py`, `tests/reference/test_rules_tool.py` |
| LLM-CALL-03 | Structural inventory finds every production inference submission role-labeled before entry | `tests/architecture/test_inference_architecture.py` |

### WP-6

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-META-01 | `/api/v1/about` exposes effective `ollama_active_model` and `ollama_verifier_model` strings, never `ollama_model`, and OpenAPI matches checked-in JSON | `tests/api/test_about_api.py` |
| LLM-META-02 | Missing/legacy About fields fail the response model; current active/verifier names are the only model metadata returned | same |

### WP-7

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-UI-01 | About UI validates and displays effective active/verifier names and rejects missing or legacy fields as incomplete metadata | `frontend/src/shared/shell/AboutModal.test.tsx` |
| LLM-UI-02 | The TypeScript metadata contract contains the two current fields and no legacy model field | same and `frontend/src/types.ts` |

### WP-8

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| LLM-NOTE-01 | Notebook configuration derives writer/narrator and verifier/adjudicator profiles from `get_settings()` rather than hardcoded model/temperature/context defaults | `tests/inference/test_compendium_notebook.py` |
| LLM-NOTE-02 | Writer calls declare narration and verifier calls declare adjudication through `OllamaInferenceService`; neither passes model/profile overrides | same |
| LLM-NOTE-03 | Existing notebook self-tests still execute with mocked inference, preserving retry/metadata behavior while recording both current effective model names | same |
| LLM-NOTE-04 | Structural notebook inspection rejects legacy model/temperature environment defaults and direct profile construction | same |

## 3. Work Packages

### WP-1: Establish the strict LLM settings shape

- **Code-writer:** Python Developer
- **Priority:** 1 (first after G0).
- **Files:** `app/config.py`; `settings.json`; `tests/inference/test_llm_settings.py`; `tests/architecture/test_inference_architecture.py`.
- **Inputs:** G0 is accepted. The current clean data names exist in
  `settings.json`, but the file contains comments and `app/config.py` still
  accepts/supplies legacy model fields and silences JSON failures.
- **Outputs:** Typed Ollama and LLM-model settings; cross-field model-ID
  validation; strict JSON parsing and explicit loader/schema errors; clean
  checked-in `settings.json`; no `ollama.model` or `ollama.default_options`.
- **Acceptance criteria:** Run LLM-CFG-01..04 first and name the focused
  settings/architecture test command as the acceptance gate. Valid strict JSON
  MUST build typed defaults and named model profiles. `active_model` and a
  present `verifier_model` MUST exist in `llm_models.models`; invalid values,
  unknown selected IDs, comments/malformed JSON and legacy fields MUST raise
  visibly at load/validation. Optional sampler keys MUST be closed and typed.
  Environment overrides MUST not recreate a rejected legacy field. The
  package MUST not implement inference resolution.
- **Patterns used/created:** PAT-ARCH-033 (proposed, gated); PAT-CODE-001
  (accepted); none created.

### WP-2: Add service-owned role/profile resolution

- **Code-writer:** Python Developer
- **Priority:** 2.
- **Files:** `app/services/inference_service.py`;
  `app/intelligence/client/options.py`; `app/intelligence/client/contracts.py`;
  `app/type_defs.py`; `tests/inference/test_llm_profiles.py`;
  `tests/architecture/test_inference_architecture.py`.
- **Inputs:** G0 is accepted and the root settings object supplies validated
  `active_model`, optional `verifier_model`, defaults and a closed model catalog
  with no legacy names.
- **Outputs:** A closed inference-role protocol and one immutable effective
  profile result; service resolver and request-option construction; transport
  signatures that receive role-derived model/options from the service only.
- **Acceptance criteria:** Run LLM-PROFILE-01..04 first and name the focused
  profile/architecture gate. Resolution MUST validate the role, choose verifier
  only for adjudication and active for narration, merge the defaults and selected
  model profile, apply the selected role temperature last, and omit unspecified
  `think`/sampler values. `format`, keep-alive and cancellation remain per-call
  concerns, but public callers MUST NOT override model or role-derived options.
  The one client and serialization lock remain owned by
  `OllamaInferenceService`; no new transport owner is created.
- **Patterns used/created:** PAT-ARCH-004 and PAT-ARCH-015 (accepted);
  PAT-ARCH-033 (proposed, gated); none created.

### WP-3: Label every registered workflow step by inference role

- **Code-writer:** Python Developer
- **Priority:** 3.
- **Files:** `app/intelligence/workflows/contracts.py`;
  `app/intelligence/workflows/registry.py`; `app/intelligence/workflows/rules.py`;
  `app/intelligence/workflows/executor.py`; `app/services/adjudication_pipeline.py`;
  `app/services/inference_service.py`;
  `tests/inference/test_inference_workflows.py`;
  `tests/adjudication/test_adjudication_pipeline.py`;
  `tests/architecture/test_inference_architecture.py`.
- **Inputs:** G0 is accepted; the settings shape validates; the service exposes
  a closed `adjudication`/`narration` resolver and transport contract.
- **Outputs:** Role-bearing workflow/provider contracts and registered role
  declarations; adjudicator, narrator and registered rules calls that identify
  their role before provider entry; structural guards.
- **Acceptance criteria:** Run LLM-WORKFLOW-01..04 first and use focused workflow,
  adjudication and architecture tests as the named gate. The two-step
  adjudication workflow MUST label adjudication and narration separately.
  Rules expansion MUST use adjudication; narrative steps MUST use narration.
  A missing/unknown role MUST fail before client entry. Retries, bounds, trace
  redaction, cancellation and single atomic commit semantics MUST remain intact.
- **Patterns used/created:** PAT-ARCH-029 (accepted, refinement gated by G0);
  PAT-ARCH-033 (proposed, gated); none created.

### WP-4: Apply profiles to streaming and direct production paths

- **Code-writer:** Python Developer
- **Priority:** 4.
- **Files:** `app/services/inference_service.py`;
  `tests/inference/test_inference_streaming.py`;
  `tests/inference/test_llm_profiles.py`.
- **Inputs:** G0 is accepted; role-bearing workflow/provider contracts and the
  central resolver exist; direct and worker paths both enter
  `OllamaInferenceService`.
- **Outputs:** Role-resolved model/options on worker `chat_stream` and direct
  service-backed calls; integration coverage for equivalent role resolution
  across both transport modes.
- **Acceptance criteria:** Run LLM-RUNTIME-01..03 first and name the focused
  inference gate. The worker stream and direct call for the same role MUST
  resolve identical effective values. All values MUST cross the client boundary
  once from the service resolver. Queue order, one active client call,
  cancellation cleanup, provisional tokens, final reply persistence and
  sanitized failures MUST remain observable.
- **Patterns used/created:** PAT-ARCH-004 and PAT-ARCH-015 (accepted);
  PAT-ARCH-033 (proposed, gated); none created.

### WP-5: Label direct routes, tools and planner submissions

- **Code-writer:** Python Developer
- **Priority:** 5.
- **Files:** `app/api/v1/turn.py`; `app/api/v1/campaign.py`;
  `app/services/turn/turn_plan_guide.py`;
  `app/intelligence/tools/monster.py`; `app/intelligence/tools/rules.py`;
  `tests/api/test_turn_api.py`; `tests/api/test_campaign_prompt_api.py`;
  `tests/turn/test_turn_plan_guide.py`; `tests/tools/test_slash_dispatch.py`;
  `tests/reference/test_rules_tool.py`;
  `tests/architecture/test_inference_architecture.py`.
- **Inputs:** G0 is accepted; workflow and service interfaces require a closed
  role and resolve effective profiles centrally.
- **Outputs:** Explicit role labels at every remaining direct route, tool and
  planner entry plus focused behavior and structural coverage.
- **Acceptance criteria:** Run LLM-CALL-01..03 first and name focused route,
  tool, planner and architecture tests as the gate. Opening narration, chat
  narration, monster narrative output and campaign suggestions MUST be
  narration; turn planning, rules and mechanical-generation entry points MUST be
  adjudication. Every submission MUST state its role rather than infer it from
  prompt text. No route/tool may select a model, construct profile options or
  call a raw client. Missing roles MUST fail before provider entry.
- **Patterns used/created:** PAT-ARCH-004 and PAT-ARCH-029 (accepted, PAT-ARCH-029
  refinement gated by G0); PAT-ARCH-033 (proposed, gated); none created.

### WP-6: Replace the backend legacy About model contract

- **Code-writer:** Python Developer
- **Priority:** 6.
- **Files:** `app/schemas/v1.py`; `app/metadata.py`; `docs/api/openapi.json`;
  `tests/api/test_about_api.py`.
- **Inputs:** G0 is accepted and settings expose the validated active and
  optional verifier model names plus a resolver-equivalent fallback. The
  existing `/api/v1/about` is the backend metadata boundary.
- **Outputs:** Current active/verifier response schema and metadata, checked-in
  OpenAPI drift update and focused contract tests.
- **Acceptance criteria:** Run LLM-META-01..02 first and name focused About
  pytest as the gate. JSON MUST contain
  `ollama_active_model` and `ollama_verifier_model` and MUST NOT contain
  `ollama_model`. Both fields MUST be effective name strings: a null configured
  verifier therefore reports the active-model name as the effective verifier.
  Runtime and checked-in OpenAPI MUST match, and the response model MUST reject
  the legacy field. No frontend source is edited in this package.
- **Patterns used/created:** PAT-ARCH-005 (accepted); PAT-ARCH-033 (proposed,
  gated); none created.

### WP-7: Display the current model metadata

- **Code-writer:** React Developer
- **Priority:** 7.
- **Files:** `frontend/src/types.ts`;
  `frontend/src/shared/shell/AboutModal.tsx`;
  `frontend/src/shared/shell/AboutModal.test.tsx`.
- **Inputs:** G0 is accepted. `/api/v1/about` is validated to return
  `ollama_active_model` and `ollama_verifier_model` effective name strings with
  no legacy `ollama_model` key.
- **Outputs:** Current TypeScript metadata type, modal validation and active/
  verifier presentation tests.
- **Acceptance criteria:** Run LLM-UI-01..02 first and name focused About Vitest
  as the gate. The modal MUST display both the active and effective verifier
  names (which may be the same when no verifier is configured), and treat a
  legacy-shaped or incomplete response as unavailable. The TypeScript contract
  MUST contain no `ollama_model` field. Pass focused and full frontend tests and
  the build; do not change CSS or backend sources.
- **Patterns used/created:** PAT-ARCH-005 (accepted); PAT-ARCH-033 (proposed,
  gated); none created.

### WP-8: Consume central profiles in the compendium notebook

- **Code-writer:** Python Developer
- **Priority:** 8.
- **Files:** `compendium_prompts.ipynb`;
  `tests/inference/test_compendium_notebook.py`.
- **Inputs:** G0 is accepted; `OllamaInferenceService` exposes a role-bearing
  submission boundary and derives profiles from the strict root settings shape.
- **Outputs:** Notebook service/config setup based on `get_settings()`; writer and
  verifier role labels; current effective model names in generation metadata;
  structural and mocked notebook-behavior tests.
- **Acceptance criteria:** Run LLM-NOTE-01..04 first and name the notebook-focused
  pytest command as the gate. The notebook MUST NOT declare hardcoded model,
  temperature, `num_ctx`, sampler or legacy compatibility defaults, and writer
  calls MUST NOT pass model/profile overrides to the service. Writer/planning
  generation MUST use narration and verifier calls adjudication. Notebook
  retries, mocked self-tests, output metadata and run flags MUST remain usable;
  checked-in outputs MUST not encode a live model result.
- **Patterns used/created:** PAT-ARCH-004 (accepted); PAT-ARCH-033 (proposed,
  gated); none created.

## 4. Other Details (at most ten lines)
- **Risks:** PAT-ARCH-029 refinement and strict config changes are cross-cutting; test doubles may reveal hidden role omissions or model overrides.
- **Rollback plan:** Revert the eight package deltas together; restore strictness and metadata files from the same prior revision before rerunning focused gates.
- **Patterns applied/created:** PAT-ARCH-004, PAT-ARCH-005, PAT-ARCH-015 and PAT-ARCH-029 (accepted, unchanged pending G0); PAT-ARCH-033 proposed only; none created.
- **Non-goals:** No new Ollama provider, model download/install behavior, frontend redesign, migration alias, workflow-resume feature, or general notebook framework.
- **Order:** G0, then WP-1, WP-2, WP-3, WP-4, WP-5, WP-6, WP-7, WP-8; no implementation is authorized before recorded human acceptance.
