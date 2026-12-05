---
id: ADR-0028
status: proposed
date: 2026-12-05
requirement: REQ-0044
supersedes: ADR-0013 (new-candidate note population only)
superseded_by: null
---

# First-capture lore context reuses deterministic mention extraction

## Context
REQ-0044 clarifies that a candidate first captured from a `/narrate` reply receives a
three-sentence lore context, while canonical kind mapping, approval, and existing rows
remain unchanged. This extends the new-row behavior in
[ADR-0013](0013-world-mention-detection-approval-queue.md) and uses
[PAT-ARCH-012](../patterns/architecture/PAT-ARCH-012-post-reply-world-mining.md).

| Fact | Where |
|---|---|
| Detection is a pure stdlib pass and already finds sentence boundaries for a candidate-local snippet | `app/intelligence/world_mentions.py::_snippet`, PAT-ARCH-012 rule 4 |
| `Candidate` carries `snippet`; mining writes it only to evidence and creates notes as the store default `""` | `world_mentions.py::Candidate`, `app/services/world_mining.py::mine_reply` |
| Existing pending rows are matched by name and only evidence `message_ids` may be bumped | `app/services/world_mining.py` |
| `notes` is an existing persisted string with a 1,000-character API boundary | `app/schemas/world.py::Notes`, `app/services/repos.py` |
| This reply mining is already `/narrate`-only, fail-soft, and keeps detected kind mapping deterministic | PAT-ARCH-012; ADR-0013 D1/D5 |

The clarification also says that no existing lore/evidence or previously captured
entity is overwritten or backfilled.

## Decision Drivers

Weights: High 3, Medium 2, Low 1 from `docs/constraints.md`.

| Dimension | Weight | Why |
|---|---|---|
| Simplicity / smallest-edit fit | 3 | A small pure-function and create-row change should suffice |
| Reversibility | 3 | First-capture behavior must be removable without rewriting stored data |
| Maintainability for one person | 3 | One extraction contract is easier to test and change |
| Reuse of existing patterns/dependencies | 2 | PAT-ARCH-012 and the existing evidence snippet should remain authoritative |
| Fun / learning value | 2 | Standing project criterion |
| Performance / scalability | 1 | This remains one reply-local deterministic pass |
| Security beyond sane defaults | 1 | No external input boundary or dependency changes are introduced |
| Three-sentence context fidelity | 3 | The excerpt must contain the contiguous before/mention/after window where available |
| Non-destructive first-capture behavior | 3 | Existing notes, evidence, and existing entities are explicitly protected |

## Considered Options

1. **A — Extend the existing pure detector candidate:** preserve `snippet` and add one
   three-sentence context field computed with the same sentence model; on create only,
   write that field to notes and retain `snippet` in evidence.
2. **B — Redefine `snippet` as the three-sentence excerpt:** use it for both notes and
   evidence.
3. **C — Derive context in `world_mining.py`:** keep the candidate unchanged and add a
   separate sentence extractor at the store-write boundary.
4. **D — Do nothing:** keep first-captured notes empty and evidence's one-sentence snippet.

## Rubric Scoring

Scores are 1-5; every cell gives the code-grounded reason. Dimensions are in the table
order above.

| Option | Simp | Rev | Maint | Reuse | Fun | Perf | Sec | Fidelity | Non-destructive | Weighted Total |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 5: one pure field | 5: create-only default | 4: detector owns both outputs | 5: existing snippet retained | 3: neutral | 4: same local pass | 5: no boundary change | 5: explicit three-sentence field | 5: no update/backfill path | **97** |
| B | 4: less shape | 3: evidence semantics change | 3: callers lose one-sentence contract | 3: reuses field but changes it | 3: neutral | 4: same pass | 5 | 3: 3 sentences may exceed 160-char truncation | 5: create-only still possible | **75** |
| C | 2: second extractor and offset logic | 4: reversible | 2: sentence behavior duplicated | 1: bypasses pure detector | 2: little learning value | 4: same CPU order | 5 | 4: possible but separate contract | 4: create-only if careful | **63** |
| D | 5: no edit | 5: reversible | 5: stable | 1: ignores clarified use | 1 | 5 | 5 | 1: no required lore | 5: no writes | **77** |

## Decision Outcome

Choose **A (97/105)**. The detector remains the sole deterministic extraction model:
it will expose the existing bounded one-sentence snippet unchanged for evidence and a
separate contiguous context containing the sentence before, the mention sentence, and
the sentence after where available. `mine_reply` will copy that context into `notes`
only when creating a new pending row.

The context is bounded structurally to those three sentences; sentence splitting and
whitespace normalization use the detector's existing model. The existing API's
1,000-character notes bound remains the persistence target, so extraction must cap the
whole contiguous result without adding partial duplicate snippets. Existing rows,
including pending rows, receive no note or evidence rewrite; only the existing
`message_ids` bump remains allowed. Candidate kind remains the current title-to-`npc`,
otherwise-`other` mapping, and manual categorization remains unchanged.

This trades away the smaller data shape of option B to keep established evidence
snippet semantics and avoid a second extractor.

## Consequences

- Positive: first approval starts with useful, bounded provenance as editable lore.
- Positive: evidence JSON, snippets, kind mapping, and manual PATCH behavior remain stable.
- Negative: `Candidate` and its tests gain one field and sentence-window assertions.
- Risk accepted: especially long sentences are constrained by the existing notes limit,
  but no backfill or migration is performed.

## Pattern Impact

PAT-ARCH-012 remains structurally applicable and accepted: it already requires pure
detection, pending rows, evidence provenance, and fail-soft first-capture mining.
No pattern is created or changed. `SPEC-0019` documents REQ-0028's baseline; `SPEC-0033`
should carry REQ-0044's clarification and link this proposed ADR.
