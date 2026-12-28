---
id: PAT-ARCH-033
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Role-aware model profiles at the service-owned inference boundary

## Problem

Model selection and request options can drift when streaming chat, registered
workflows, tools and notebooks independently combine model names, temperatures,
context sizes and sampler controls. A global default also cannot represent the
different verifier/adjudicator and narrator behavior required by REQ-0105.

## Context

Use for every Ollama generation that needs configuration from the backend
settings shape. Apply PAT-ARCH-003/PAT-ARCH-004/PAT-ARCH-015 ownership: production
callers enter only through the inference service and the service retains the one
locked client. This proposed pattern refines the fixed-model statement in
accepted PAT-ARCH-029; that accepted pattern is not changed without human
sign-off.

## Solution

1. Configuration has one typed current shape: `ollama.active_model`,
   optional `ollama.verifier_model`, plus `llm_models.defaults` and
   `llm_models.models`. No `ollama.model` or `ollama.default_options` alias.
2. Every generation declares an inference role (`adjudication` or `narration`)
   before it reaches the provider. A multi-step workflow declares the role for
   each step, not once for the whole workflow.
3. The inference service alone resolves the role to effective model, context,
   `think`, role temperature and optional samplers. It applies that result to
   both direct and streaming client calls under the existing lock.
4. Adjudication uses the verifier model when configured, otherwise the active
   model; narration uses the active model. Model/profile identifiers are
   validated at settings load, and request overrides cannot bypass role
   resolution.
5. Invalid or comment-containing settings fail explicitly because
   `settings.json` is standard JSON. Notebook generation
   consumes the same typed role/profile resolver through the service rather than
   maintaining independent model/temperature defaults.
6. Public protocol, metadata, OpenAPI and integration tests report this same
   current shape. No deprecated internal names are retained.

## Consequences

- Positive: streamed and non-streamed inference cannot silently disagree about
  model configuration; local model experiments remain data-driven.
- Negative: role classification becomes a required protocol decision at each
  inference caller.
- Human acceptance is required before this pattern can refine accepted
  PAT-ARCH-029 and before implementation proceeds.

## Examples

Introduced by ADR-0074 / REQ-0105. `settings.json`, `app/config.py`,
`OllamaInferenceService`, the adjudication workflow and
`compendium_prompts.ipynb` are intended consumers.
