---
id: ADR-0049
status: accepted
date: 2026-12-11
requirement: REQ-0071
supersedes: null
superseded_by: null
---

# Canonical prompt-building package

## Context

[REQ-0071](../requirements/LOG.md) requires one prompt-building owner without changing
existing LLM outputs or contracts. Today the active implementation is spread across
`prompt_builders.py`, `query_expansion.py`, `turn_plan_guide.py` and
`opening_narration.py`; `prompting.py`, `prompts.py`, `world_guide.py` and
`intent_prompt_builder.py` add unused, duplicate or differently formatted public
surfaces. `prompt_builders.py` is already about 29 KB. PAT-ARCH-003 requires pure
dict-based chat builders, while ADR-0045 already selects canonical prompt ownership
as part of proposed dependency cleanup. The requirement is cross-cutting and has
multiple viable package layouts.

| Evidence | Finding |
|---|---|
| `prompt_builders.py` | Most pure production builders are centralized here; the file is about 29 KB. |
| `opening_narration.py`; `query_expansion.py`; `turn_plan_guide.py` | Three active paths still own prompt text; opening narration reads global settings. |
| `prompting.py`; `prompts.py` | A long-form builder and compatibility re-export have no production caller. |
| `world_guide.py` | A different compact world format must be characterized before retirement. |
| `intent_prompt_builder.py`; `test_prompt_cleanup.py` | An unused builder and tests protect the old inventory rather than one canonical owner. |

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 20 | Eight prompt-owning or adapter surfaces exist, and a part-time maintainer must be able to migrate them incrementally. |
| Reversibility | 15 | Moving modules must not commit the pre-launch app to compatibility shims or irreversible prompt semantics. |
| Maintainability for one part-time person | 20 | A roughly 29 KB prompt module already mixes chat, tool, world and workflow concerns. |
| Reuse of existing patterns and dependencies | 10 | Python packages, PAT-ARCH-003 pure builders and the existing inference boundary suffice; no dependency is needed. |
| Prompt behavior and contract preservation | 15 | The compact and long-form world formats, exact tool prompts and fenced-output contracts have observable tests and callers. |
| Determinism and purity | 15 | PAT-ARCH-003 requires the chat builders to use explicit inputs with no store, transport or I/O. |
| Fun / learning value | 3 | A focused package layout is useful cleanup without framework work. |
| Performance / scalability | 1 | Prompt construction is negligible beside model calls. |
| Security hardening | 1 | No new trust or isolation boundary is in scope. |

## Considered Options

1. Create `app/intelligence/prompts/` as the only prompt owner, split by stable concern
   and expose a narrow package facade; migrate production callers and retire duplicate
   or compatibility modules after characterization coverage.
2. Keep the single `prompt_builders.py` module as canonical and move every remaining
   builder into it, retaining thin adapters only during migration.
3. Keep the current surfaces and document their ownership as historical exceptions.

## Rubric Scoring

Scores are 1–5 (5 best); totals are normalized to 100.

| Option | Simplicity 20 | Reversibility 15 | Maintainability 20 | Reuse 10 | Behavior 15 | Purity 15 | Fun 3 | Perf. 1 | Security 1 | Weighted Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Focused package | 3: changes eight named surfaces but can move them in small, tested batches | 4: explicit facade boundaries can change internally without semantic migration | 5: separates the already-29-KB file by chat, tool, world and workflow concern | 5: uses stdlib packages, existing builders and the inference boundary | 5: characterization tests can pin distinct world and fenced-output formats before moves | 5: all construction receives plain data; settings I/O and model calls remain outside | 4: focused package design is useful without ceremony | 3: negligible | 3: unchanged | **88** |
| 2. One large module | 4: fewer file moves and no package initialization | 5: the established `prompt_builders.py` path remains stable | 2: grows an already-29-KB mixed-responsibility module | 5: exactly follows the current PAT-ARCH-003 location and imports | 4: exact movement is testable, but one large file increases blast radius | 4: functions can be pure, although the voice-file loader still shares the module | 3: low learning value | 3: negligible | 3: unchanged | **76** |
| 3. Status quo | 5: no migration edit | 1: ownership remains ambiguous across multiple surfaces | 1: active and inactive prompt homes continue to drift | 4: current stack is unchanged but established canonical ownership is not used | 1: distinct world formats and private builders remain ungoverned | 2: most chat builders are pure, but opening narration reads global settings | 1: no cleanup value | 5: no change | 3: unchanged | **46** |

## Decision Outcome

Choose **Option 1: focused canonical package**. It wins on maintainability and the
requirement-specific purity and preservation dimensions. The trade-off is a larger
file-layout migration than Option 2, which remains bounded to known prompt surfaces.

Detailed direction:

| Surface | Decision |
|---|---|
| Canonical API | `app.intelligence.prompts` owns and exports every supported builder; production callers use its facade. |
| Chat pipeline | Preserve PAT-ARCH-003 ordering, bounds and all context sections with explicit plain inputs. |
| Active outliers | Move opening, query-expansion and turn-plan text into pure builders; callers retain execution and failure handling. |
| Duplicate APIs | Characterize existing world formats, then remove old and unused prompt surfaces without new aliases. |
| Config / migration | Keep file I/O outside builders and expand exact-output and `test_patterns.py` inventory coverage during moves. |

## Consequences

- Positive: one inspectable owner, smaller prompt modules, explicit inputs and a durable
  duplication guard.
- Negative: imports and tests move across concerns; accepted PAT-ARCH-003 path wording
  requires human approval.
- Follow-up: preserve both world formats until a separately accepted ADR changes one;
  obsolete internal modules may disappear without deprecation shims.

## Pattern Impact

Creates accepted PAT-ARCH-028. Uses PAT-SPEC-001 for bounded migration linters.
Refines the proposed PAT-ARCH-025 prompt rule and the prompt portion of ADR-0045.
Human approval was received on 2026-12-11 for this decision and the resulting
PAT-ARCH-003 amendment: prompt builders live in the canonical package, and one-shot
prompts are governed by its preservation and purity rule.
