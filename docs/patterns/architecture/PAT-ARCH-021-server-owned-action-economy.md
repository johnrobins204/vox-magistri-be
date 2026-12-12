---
id: PAT-ARCH-021
category: architecture
status: proposed
supersedes: null
superseded_by: null
---

# Server-owned action-economy aggregate

## Problem

Turn ordering alone cannot prevent movement, action, bonus-action, reaction or
resource overuse. If legality is split across the client, narrator and tools,
compound turns can consume inconsistent state and bypass the server.

## Context

Apply to a structured player/NPC turn with an `EncounterState`. It complements
PAT-ARCH-018's typed atomic mutations and PAT-ARCH-020's `TurnWorkflowService`;
the workflow dispatches, but this pattern owns legality. Do not use it for free
chat or raw, no-effect dice utility, and do not create a parallel public route or
store for action-economy commands.

## Solution

1. The encounter JSON aggregate owns only transient per-participant turn state:
   explicit ruleset, remaining movement by mode, action/bonus-action/reaction,
   and ordered plan progress. Persistent spell slots, features, charges,
   proficiencies and skill/save profiles live on the character (or, for NPCs,
   on that encounter participant), never in both places. Resolve one typed
   actor from the participant: `character_link=True` requires the session
   `Character`; otherwise use that participant's `NPCProfile`. Never use a
   character-first fallback for an unlinked actor.
2. One `ActionEconomyService` loads fresh copies and validates a closed ordered
   plan before any roll, mutation or narration. Costs and reset rules come from
   server-owned definitions keyed by ruleset and action/resource id; clients
   cannot submit them. Missing definitions or a missing linked actor profile
   fail closed. Session loading/actor resolution is distinct from pure typed
   plan execution, which is copy-first and store-free.
3. `TurnWorkflowService` remains the orchestrator: after legality succeeds it
   reuses `/roll` mechanics, `/attack` mechanics and registered PAT-ARCH-018
   mutators. A combat effect cannot commit without a validated action step;
   direct tool invocation must produce or obtain that step server-side.
4. Checks and saves use server character modifiers/proficiencies and the
   existing deterministic dice evaluator. Resource use is validated and spent
   in the same copied state as the action it enables.
5. A standalone mechanical step commits economy, coupled effects and audit in
   one transaction. Inside PAT-ARCH-022's explicit `commit_turn`, all ordered
   steps use copied/prepared state and join the immutable turn commit and one
   durable admin mechanical receipt in one transaction, so no draft step
   becomes partially committed. Narration is a separate post-commit request and
   is never triggered by this service; `EncounterService` advancement performs
   the next-turn reset.
   Reactions may be spent off-turn and reset on the owning actor's next turn.
   Canonical character mechanics remain in `Character` submodels. NPC profiles
   compose the typed subset needed for resolution, and both actor kinds use one
   explicit persistent-resource model. Legacy resource dictionaries are decoded
   and projected only at the persistence boundary; resolvers do not interpret
   competing current/legacy shapes.
6. Add pure transition tests first, then store atomicity/legacy-document tests,
   then workflow integration tests proving no tool runs before legality and no
   duplicate/bypass path exists.

## Consequences

- One authoritative rule boundary and no extra table or runtime dependency.
- The encounter and character Pydantic documents become larger and must default
  new fields for old stored JSON.
- Compound plans are validated in order. Turn-draft commit reports failure and
  rolls the whole player turn back; standalone step operations retain their
  existing one-step atomic boundary.
- Exact action/spell definitions remain versioned server data and are a
  prerequisite for claiming rule support.

## Examples

Introduced by ADR-0031/REQ-0049 and refined by ADR-0034/PAT-ARCH-022 for the
explicit draft commit boundary and ADR-0037/REQ-0055 for the atomic receipt and
non-narrating commit boundary. Refined by ADR-0047/REQ-0068 for explicit actor
ownership, canonical mechanics, boundary resource migration and pure execution.
Existing anchors are `EncounterState` in
`app/models/encounter.py`, `TurnWorkflowService` in
`app/services/turn_workflow_service.py`, and atomic character/encounter/audit
storage in `app/services/repos.py::commit_mutation`.
