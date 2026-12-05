---
id: ADR-0025
status: accepted
date: 2026-12-05
requirement: REQ-0041
supersedes: null
superseded_by: null
---

# Stable three-zone playboard identity and Game Tools refactor

## Context
REQ-0041 (see [docs/requirements/LOG.md](../requirements/LOG.md)) fixes zone labels,
desktop positions, narrow priority, and a complete right-panel refactor.
`frontend/src/App.tsx` mounts `CharacterPanel`, the thread, `CombatTracker`, and
`DiceTray`; `Composer` and `SlashPicker` expose discovered tools. Every dice-tray
action wraps `/roll` or `/attack`, covered by `tests/test_roll.py`,
`tests/test_attack_tool.py`, and `tests/test_character_dice_dispatch.py`.
`CombatTracker` instead manages encounter participants, initiative, HP, conditions,
and turns through `frontend/src/lib/api.ts`; `/encounter` only selects a catalog
creature. The human approved this basis and PAT-ARCH-016's accepted revision.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 5 | Favor localized App/component/CSS/test edits. |
| Reversibility | 5 | Avoid changing published tool/backend contracts. |
| Maintainability | 5 | Avoid two owners for roll/attack behavior. |
| Existing patterns/dependencies | 3 | PAT-ARCH-004 and Composer already own slash discovery. |
| Fun / learning value | 3 | Semantic-grid and reachability tests fit the project. |
| Performance / scalability | 1 | Only local rendering and one frontend fetch change. |
| Security hardening | 1 | No trust boundary changes. |
| Stable identity / mobile priority | 5 | Labels, positions, and narrow order are fixed. |
| Slash parity / reachability | 5 | Removed UI behavior must remain tool-reachable. |
| Unique Game Tools | 5 | Direct tracker state is not duplicated by `/encounter`. |

Scores are 1 (poor) to 5 (strong); weighted totals are out of 190.

## Considered Options

1. Name and source-order the three regions as Game Table / Hero & Party / Game
   Tools, use desktop grid areas for left/center/right, keep the unique encounter
   tracker, and remove `DiceTray` plus its weapon fetch and roll/attack callbacks.
2. Name and reorder the regions, remove `DiceTray` and `CombatTracker`, and add
   slash tools for every encounter participant/turn operation.
3. Add labels and narrow ordering but retain `DiceTray` as a decorated quick-action
   facade over `/roll` and `/attack` (status quo for the right-panel behavior).

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Identity | Slash parity | Unique tools | Weighted total |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Tracker + slash tools | 5 — only App/component/CSS wiring changes | 5 — no tool/backend contract change | 5 — one owner per roll, attack, and encounter state | 5 — reuses Composer, PAT-ARCH-004, encounter API | 3 — focused layout/workflow tests | 5 — removes tray fetch/rendering | 5 — unchanged boundaries | 5 — grid areas plus table-first source meet both layouts | 5 — named backend tests prove both tools end to end | 5 — tracker survives because `/encounter` lacks its state | 184 |
| 2. Everything through slash | 2 — adds encounter tools, parsers, and tests | 3 — publishes new mutating tool contracts | 3 — encounter mutations enter worker/tool validation | 2 — bypasses existing encounter REST path | 4 — broader tool-learning scope | 4 — shifts mutations from UI REST to worker | 3 — expands mutating slash surface | 4 — identities work; Game Tools loses its state owner | 5 — behavior is reachable after backend expansion | 2 — discards useful direct tracker unnecessarily | 120 |
| 3. Keep DiceTray facade | 5 — smallest visual edit | 4 — frontend wrappers remain reversible | 3 — slash and tray continue duplicating validation | 5 — reuses all current wiring | 2 — mostly presentation work | 5 — unchanged behavior | 5 — unchanged boundaries | 4 — labels/order can be met | 1 — second `/roll`/`/attack` launch surface violates REQ-0041 | 4 — unique tracker remains among duplicates | 136 |

## Decision Outcome
Choose Option 1 (184/190). `Game Tools` retains the encounter tracker as its unique
stateful affordance; dice and attack use the intended `/roll` and `/attack` composer
workflows. Desktop grid areas place table-first DOM into left/center/right visual
areas; narrow screens expose that source order. The trade-off is replacing tray
shortcuts with one discoverable command path.

## Consequences
- Positive: explicit identities, no duplicate dice/attack UI or weapon fetch, unique
  encounter state retained, and no backend/schema change.
- Negative: dice and attacks require slash composition instead of tray buttons.
- Follow-up work or risks accepted:
  - Keep SPEC-0030 spec-lite: the refactor is localized and testable at source/DOM and build level.
  - Use existing backend tests for parity; add only frontend reachability assertions.
  - `/encounter` generates a creature and does not replace tracker state.
  - Hero & Party may initially show the existing active character; party expansion is out of scope.

## Pattern Impact
PAT-ARCH-016 is revised and accepted under the human's explicit approval of the
architecture basis. No new pattern is introduced and no mechanically checkable new
rule is added to `tests/test_patterns.py`.
