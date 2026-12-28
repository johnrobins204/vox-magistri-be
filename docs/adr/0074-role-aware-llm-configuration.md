---
id: ADR-0074
status: accepted
date: 2026-12-18
requirement: REQ-0105
supersedes: null
superseded_by: null
---

# Central role-aware LLM profiles

## ## Acceptance Amendment

Accepted on 2026-12-18 with the human amendment that `settings.json` MUST remain
standard JSON. Comments are not part of the configuration format and MUST be
rejected rather than supported through a JSON-with-comments parser.

## Context

REQ-0105 in `docs/requirements/LOG.md` requires one current configuration shape for
backend and notebook inference. `settings.json` already declares
`ollama.active_model`, `ollama.verifier_model`, and `llm_models`, but it is invalid
JSON because of comments; `app/config.py` catches parsing failures and returns
defaults. `OllamaSettings` still defines `model/default_options`, while
`app/services/inference_service.py` merges only those global options. Streamed
calls, workflow calls and notebook calls therefore do not share one role-specific
model/options resolver. The service protocol also has no inference role.

This is a cross-cutting settings-convention and service-boundary change. It fires
the settings-schema and multiple-viable-approaches ADR triggers. It uses
PAT-ARCH-003, PAT-ARCH-004, PAT-ARCH-015 and PAT-ARCH-028. It refines PAT-ARCH-029:
that accepted pattern's fixed `llama3.1:8b` statement cannot remain authoritative
after REQ-0105.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | High (3) | A single service already owns every production Ollama client call. |
| Reversibility | High (3) | Model/profile experiments should remain configuration changes. |
| Maintainability for one part-time person | High (3) | Six-plus inference callers currently risk divergent option wiring. |
| Reuse of existing patterns/dependencies | Medium (2) | Pydantic, `ChatRequestOptions`, the lock and workflow registry already exist. |
| Fun / learning value | Medium (2) | A clear role/profile boundary supports model experimentation. |
| Performance / scalability | Low (1) | Profile resolution is trivial compared with Ollama generation latency. |
| Security beyond sane defaults | Low (1) | No external trust boundary is added; fail-fast parsing is the relevant hygiene. |
| Role/profile consistency | High (3) | Streaming, workflows and the notebook must select the same effective model/options. |
| Clean-shape completeness | High (3) | REQ-0105 forbids legacy field aliases and requires protocol/metadata/tests to agree. |

## Considered Options

1. Centralize typed profile resolution in `OllamaInferenceService`; callers identify
   an `adjudication` or `narration` role before entering the model boundary.
2. Resolve configured profiles independently in each workflow, direct stream and
   notebook, passing explicit model and `ChatRequestOptions`.
3. Keep the global `model/default_options` behavior and only adapt `settings.json`.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); weighted total uses 1/2/3 for Low/Medium/High.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Consistency | Clean shape | Weighted Total |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Central resolver | 4 — one resolver beside the existing client/lock in `inference_service.py` | 5 — changing selected profiles remains data-only | 5 — `_stream_chat`, `submit_workflow` and notebook share one contract | 5 — reuses Pydantic and current option payloads | 4 — enables small model experiments | 5 — resolution adds no model call | 4 — invalid JSON/schema propagates at startup | 5 — role is mandatory at the sole transport boundary | 5 — removes old fields and updates public shape | **99** |
| 2. Call-site resolution | 2 — duplicates logic across stream, workflow steps and notebook | 3 — configuration remains reversible but mappings are spread out | 2 — six-plus callers can drift | 4 — still uses current option classes | 3 — exposes details to each caller | 5 — no material overhead | 4 — loaders can fail fast | 2 — each caller can interpret roles/options differently | 4 — old fields can be removed, but contracts are duplicated | **62** |
| 3. Status quo | 5 — smallest local edit initially | 2 — role experiments require call-specific overrides | 1 — current global merge and bypassed stream calls remain divergent | 5 — retains existing classes | 1 — no new useful boundary | 5 — unchanged | 1 — `_load_json` still silently discards malformed settings | 1 — `_stream_chat` sends no configured options | 1 — keeps fields/metadata aliases contrary to REQ-0105 | **48** |

## Decision Outcome

Choose option 1. The service will validate `active_model`, optional
`verifier_model`, `llm_models.defaults`, and `llm_models.models`; derive one
effective profile per role; and apply it to both `chat` and `chat_stream`.
`adjudication` selects the verifier model when configured (otherwise active) and
the adjudication temperature. `narration` selects the active model and narration
temperature. `num_ctx`, `think`, and optional sampler settings come from the
typed shared/model profile, with the role temperature applied last. No old
`model`, `default_options`, or other compatibility aliases remain.

The workflow provider contract carries role as explicit data. The adjudicator
step passes `adjudication`; the narrator step passes `narration`. Plain/direct
callers must classify their role before submission, including the worker stream
and notebook writer/verifier. Provider/model overrides that could bypass the
configured effective profile are not part of the new service protocol; format,
message content and cancellation remain per-call concerns.

Invalid existing `settings.json`, JSON comments, unknown selected model ids,
invalid profiles and Pydantic validation errors fail explicitly. The checked-in
file becomes strict JSON. About metadata and its public schema replace the single
legacy model field with effective active/verifier model names; checked-in OpenAPI,
frontend readers and tests move to that current shape. The trade-off is a wider
but bounded one-time contract update across config, service, workflow, notebook,
metadata and tests rather than local compatibility glue.

## Consequences

- Positive:
  - One role-to-model/options interpretation governs every production path.
  - The notebook stops owning model and temperature defaults.
  - Strict settings make configuration mistakes visible at startup.
  - The service remains the sole locked Ollama provider.
- Negative:
  - Protocol doubles and tests across several bounded modules must move together.
  - Changing profile semantics requires a deliberate ADR/pattern update.
- Follow-up work or risks accepted:
  - Specification work MUST be test-first and split into small backend and
    notebook work packages, with integration coverage for direct stream and
    workflow-backed generation.
  - PAT-ARCH-029's accepted fixed-model wording needs explicit human sign-off to
    change; implementation remains blocked until that sign-off and this ADR are
    accepted.

## Pattern Impact

- Create PAT-ARCH-033, proposed: role-aware profile resolution at the
  service-owned Ollama boundary.
- PAT-ARCH-029 remains `accepted` and unchanged until human sign-off; its
  “configured for `llama3.1:8b` / fixed model” statements require refinement.
- PAT-ARCH-003, PAT-ARCH-004, PAT-ARCH-015 and PAT-ARCH-028 continue to apply
  without semantic mutation.
