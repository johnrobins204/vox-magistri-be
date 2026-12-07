---
id: PAT-ARCH-020
category: architecture
status: proposed
supersedes: null
superseded_by: null
---

# Player Turn Workflow Orchestrator

## Problem
A player interacting during their turn may be doing several different
things — free talk, a dice roll, an attack, or an action that mutates game
state — and the draft/commit boundary needs one consistent way to route each
without re-implementing mechanics that already exist per tool and mutation.

## Context
Applies when a request needs to classify "what kind of player turn action is
this" and dispatch to the correct existing primitive. Does not apply to
plain narration/chat outside of a turn context (that stays on the ADR-0017
pipeline unchanged), and does not apply to encounter-level state owned
elsewhere (PAT-ARCH-016, PAT-ARCH-018) or to draft lifetime
(PAT-ARCH-022).

## Solution
A single backend `TurnWorkflowService` classifies an incoming player action
server-side (never in the frontend) and dispatches it to the existing
primitive that already owns that mechanic:
- deterministic rolls/attacks → existing `/roll` and `/attack` tools
  (PAT-ARCH-004), unchanged;
- encounter state changes → existing encounter-transition logic
  (PAT-ARCH-016), unchanged;
- game-state mutation → existing typed mutation endpoint and mutator
  registry (PAT-ARCH-018), unchanged;
- explicit post-commit narration → a separate call to existing narration
  primitives (ADR-0017 / PAT-ARCH-003), never part of the authoritative commit;
- free chat (not a turn action) → the existing ADR-0017 side-chat pipeline,
  reused verbatim with no new pipeline. REQ-0052 permits this within the same
  composer/output as gameplay; this pattern does not require a separate tab.

The service adds no new storage, no new LLM entry point, and no duplicate
dispatch logic: it is a thin router in front of primitives that already
exist. Classification output is a typed result the client can render in the
active composer/output. A draft owner such as PAT-ARCH-022 may hold editable
state and invoke this service only at commit.

Player turn start, guidance and interview entries are admin transcript work and
MUST NOT mutate authoritative state. Commit returns the mechanical result and a
durable admin receipt; display narration is a later explicit request. A guided
interview may update only the server-owned draft until the player locks and
commits the revision.

## Consequences
- Positive: one place to extend turn-action classification; no duplicated
  dice/attack/mutation/narration logic; free-chat tab has zero new pipeline
  risk.
- Negative: one more service to wire through the service-locator
  (`app/deps.py`, `app/services/build_services.py`); another seam that must
  stay thin or it risks becoming a second dispatcher competing with
  `tool_handler.py`.
- Known limitations: exact action classification and draft fields are
  spec-level details, not architectural concerns.

## Examples
None yet; this pattern is introduced by ADR-0030 (REQ-0047) ahead of
implementation. Once implemented, reference the `TurnWorkflowService` module
and its call sites in `app/services/build_services.py` and `app/deps.py`.
Refined by PAT-ARCH-022 for REQ-0052's single-prompt draft/commit lifecycle and
ADR-0037/REQ-0055's shared Admin/Story views, atomic receipt and explicit
post-commit narration boundary.
