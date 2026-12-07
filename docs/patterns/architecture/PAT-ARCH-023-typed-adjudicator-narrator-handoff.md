---
id: PAT-ARCH-023
category: architecture
status: proposed
supersedes: null
superseded_by: null
---

# Typed, bounded and non-mutating adjudicator-to-narrator handoff

## Problem

A model can adjudicate an action and narrate it in one pass, but free-form
intermediate text makes it impossible to validate mechanical outcomes, preserve
display fallbacks or distinguish proposals from committed character changes.

## Context

Use when gameplay needs an optional LLM adjudication step before narration. Do
not use this pattern for authoritative deterministic mutations, which remain
owned by PAT-ARCH-018 and PAT-ARCH-021, or for a direct side-chat answer that
does not need mechanical adjudication. Invocation is explicit and post-commit;
committing a turn MUST NOT invoke this pattern automatically.

## Solution

- Keep closed adjudication input, output and consequence models in
  `app/schemas/` with Pydantic `extra="forbid"` and bounded fields.
- Put adjudication input assembly in
  `app/intelligence/adjudication.py`; its functions operate on copied plain
  snapshots and perform no I/O, logging or mutation. Include only bounded
  character, encounter, recent-turn and action evidence.
- Request one fenced JSON object. Parse the requested fence first, allow only a
  raw single-object fallback, and validate the result before passing it to the
  narrator. Never hand unvalidated model text onward as mechanics.
- If adjudication is disabled, unavailable or invalid, narrate from the original
  committed-turn input and bounded canon story context and emit explicit
  fallback metadata. A `/narrate last-turn` request resolves exactly one latest
  committed result; it does not mine normal admin chat.
- Emit bounded adjudication outcome metadata and proposed character
  consequences. Proposed consequences are display/audit proposals: they MUST NOT
  invoke a mutator or change stored character state.
- Follow PAT-ARCH-003 for pure prompt construction and PAT-ARCH-015 for the
  single service-owned Ollama transport.

## Consequences

- Positive: malformed output fails closed, fallback behavior is observable and
  mechanical authority does not drift into narration.
- Negative: the handoff needs schema and failure-path tests, and some useful
  model output is rejected by strict parsing.
- Known limitation: proposals require a separate PAT-ARCH-018 mutation flow
  before they can ever become authoritative state.

## Examples

Introduced for REQ-0053 by proposed ADR-0035. No implementation example exists
until the requirement is accepted and specified; refined by ADR-0037/REQ-0055
for explicit invocation and committed-result-only input.
