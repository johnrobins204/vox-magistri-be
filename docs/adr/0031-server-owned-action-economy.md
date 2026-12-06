---
id: ADR-0031
status: proposed
date: 2026-12-05
requirement: REQ-0049
supersedes: null
superseded_by: null
---

# Server-Owned Action-Economy Aggregate

## Context

[REQ-0049](../requirements/LOG.md) deliberately follows REQ-0047:
[ADR-0030](./0030-player-turn-workflow-orchestrator.md) and
[SPEC-0036](../specs/SPEC-0036-player-turn-workflow-orchestrator.md) make
`TurnWorkflowService` a dispatcher and defer rule-state ownership. Today
`EncounterState` stores only ordering, active participant and round
(`app/models/encounter.py`), `advance_turn` only rotates the participant
(`app/services/encounter_transitions.py`), and `TurnWorkflowService` calls one
tool then optionally advances. `commit_mutation` can already write character,
encounter and audit together (`app/services/repos.py`); spell, feature, skill and
save models exist but are not in the persisted session character.

ADR triggers: the persisted state is costly to change, it crosses workflow,
encounter, mutation and store boundaries, and two viable data models exist. No
new dependency or accepted-pattern deviation is required.

## Decision Drivers

Scores are 1–5; total = sum(weight × score / 5).

| Dimension | Weight | Why it matters |
|---|---:|---|
| Simplicity / smallest edit | 12 | Extend existing JSON state rather than add a subsystem. |
| Reversibility | 10 | REQ-0047 is still in progress and ADR-0030 remains proposed. |
| Maintainability | 10 | Legality needs one owner, not tool/route/prompt copies. |
| Existing patterns/dependencies | 8 | Pydantic, SQLite, SessionStore and mutation registry exist. |
| Fun / learning | 4 | Bounded rules-state learning has value. |
| Performance / scale | 2 | PAT-ARCH-002 makes household use, not scale, the target. |
| Security hardening | 2 | Keep existing token/model boundaries only. |
| Rule completeness / authority | 24 | All required budgets and outcomes must be server-enforced. |
| Atomic state integrity | 12 | Spent state and its outcome must not drift. |
| TurnWorkflow integration | 16 | Extend, do not compete with, REQ-0047's coordinator. |

## Considered Options

1. **Encounter aggregate + action-economy service.** Add typed transient state
   to `EncounterState`, persistent spell/feature/check data to the character, and
   all transitions behind one service. No new SQL table.
2. **Normalized action-economy table/event ledger.** Add participant budget,
   resource and action-step rows at the next PAT-ARCH-008 migration, then derive
   remaining state in a separate service.
3. **Status quo / prompt-adjudicated budgets.** Keep `/roll`, `/attack` and
   encounter rotation as they are; narration or the client tracks legality.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 12 | 4 — extends existing encounter/character JSON; no v9 table | 2 — adds schema, Protocol methods and row mapping | 5 — zero edit |
| Reversibility 10 | 4 — additive fields and no destructive migration | 3 — additive tables remain after rollback | 5 — no persisted change |
| Maintainability 10 | 5 — one service owns budgets/resets | 3 — link rows can drift from initiative state | 2 — prompts/callers accumulate rules |
| Reuse 8 | 5 — PAT-001/002/005/008/018 plus existing commit/tools | 3 — SQLite patterns, but a new repository surface | 3 — tools reused; state patterns ignored |
| Fun 4 | 4 — bounded pure state-machine work | 4 — useful event-ledger learning | 2 — only prompt tuning |
| Performance 2 | 4 — one copied document/write; LLM dominates | 3 — several local queries | 5 — current lookup/rotation only |
| Security 2 | 4 — existing token plus closed models | 4 — same boundary, more write paths | 4 — no new exposure |
| Rule coverage 24 | 5 — typed state represents all required categories fail-closed | 5 — event model can, with more machinery | 1 — current state has no budget |
| Atomicity 12 | 5 — `commit_mutation` already couples state/audit | 4 — needs a new multi-table commit | 1 — no shared state/effect commit |
| Workflow integration 16 | 5 — `TurnWorkflowService` can inject it as one ordered gate | 3 — coordinator must merge a second subsystem | 1 — ADR-0030 cannot enforce absent state |

| Option | Weighted total |
|---|---:|
| 1 | **94.0** |
| 2 | 70.8 |
| 3 | 46.4 |

## Decision Outcome

Choose option 1. `EncounterState` owns transient ruleset, per-participant
movement, action/bonus-action/reaction and plan progress. Persistent spell-slot,
feature, charge, proficiency and skill/save state lives on the character;
NPC-only resources live on the participant. A resource is never duplicated.

Add `ActionEconomyService` behind PAT-ARCH-020. It accepts a closed ordered
Pydantic plan (move, action, bonus/reaction, check/save, cast/resource use,
end-turn), derives costs from server definitions keyed by immutable `ruleset_id`,
and never trusts client costs, modifiers, budgets or resets. `TurnWorkflowService`
previews the plan on copies, then dispatches only legal steps to existing `/roll`
and `/attack` mechanics and PAT-ARCH-018 mutators. Encounter-affecting `/attack`
must receive the same validated step; raw no-effect `/roll` remains a utility.
The current attack adapter needs deferred commit so the outcome and economy
change can share one transaction without reimplementing attack math.

Each committed mechanical step atomically persists economy, character/encounter
effects and audit. A dynamic later rejection reports completed/rejected steps;
it does not invent rollback. Narration follows legal mechanics, and encounter
advancement delegates turn-boundary reset to this service. Reactions may be spent
off-turn and reset on that actor's next turn. The service returns typed remaining
state and owns neither narration, rolls, attack math nor initiative ordering.

Use an explicit ruleset, with 5.5e as the current implementation default because
`attack.py` already prefers that edition. Canonical action/spell metadata follows
PAT-ARCH-006; a missing definition fails closed rather than consulting the model
or client. Trade-off: larger documents and deferred attack commit, in exchange
for no second persistence subsystem.

## Consequences

- Positive: one owner, reused roll/attack logic, no dependency/table; old JSON can
  default new fields.
- Negative: persisted `Character` must compose detached spell/proficiency/
  skill/progression types; old code cannot read future extra fields after rollback.
- Test-first gates: pure limits/reset tests; resource/check/save and compound-plan
  service tests; atomic rollback + legacy-document store tests; TurnWorkflow no-bypass
  ordering tests; API/OpenAPI tests. This stage executes no tests or code.
- Dependency: implement only after ADR-0030/PAT-ARCH-020 and REQ-0047 are
  accepted/delivered; widen SPEC-0036's one action to an ordered plan without
  changing free chat or opening narration.
- Follow-up: the spec must supply versioned action/spell definitions and recharge
  triggers; absent metadata is a blocker, not an LLM fallback.

## Pattern Impact

Uses accepted PAT-ARCH-001/002/005/006/008/018 and proposed PAT-ARCH-020 unchanged.
Creates PAT-ARCH-021 at `status: proposed`; no accepted pattern is changed and no
mechanical rule is added before implementation paths exist.
