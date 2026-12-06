---
id: ADR-0035
status: proposed
date: 2026-12-06
requirement: REQ-0053
supersedes: null
superseded_by: null
---

# Hybrid Rules Search and Typed Adjudicator-to-Narrator Handoff

## Context

[`REQ-0053`](../requirements/LOG.md#req-0053) closes two partially implemented
paths. `select_rules` already accepts a query vector, `Rule` already permits an
in-memory `vector`, and `cosine_similarity` rejects dimension mismatches
(`app/intelligence/tools/rules.py`, `app/reference/rules.py`,
`app/intelligence/embeddings.py`), but `run` never embeds the question and the
catalog JSON contains no vectors. `app/config.py` and `settings.json` have no
embedding-model setting. `OllamaClient` has no embed entry point, while
`OllamaInferenceService` already owns the shared lock and transport.

Adjudication has prompt builders but no strict contracts or runtime handoff:
`app/intelligence/tools/narrate.py` sends one prompt directly to `generate`, and
`turn_workflow_service.py` treats narration as display after authoritative
mechanics. `app/models/system/{combat,concept,rule}.py` are empty, and
`app/schemas/` has no adjudication model.

**ADR triggers:** multiple viable retrieval designs; a second Ollama model role
and endpoint; a cross-cutting settings/tool/turn display path; and extensions to
accepted PAT-ARCH-003, PAT-ARCH-004 and PAT-ARCH-009.

## Decision Drivers

Scores are 1–5; weighted total is `sum(weight × score / 5)`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 15 | Solo, part-time work; extend existing services rather than add an index subsystem. |
| Reversibility | 10 | Empty embedding config must preserve the current lexical path. |
| Maintainability | 12 | Embedding, parsing and narration failure paths need stable owners. |
| Existing patterns/dependencies | 10 | Reuse Ollama, httpx, Pydantic, PAT-ARCH-003/004/009 and the locked service. |
| Fun / learning | 4 | Bounded local retrieval and typed LLM handoffs are useful learning. |
| Performance / scalability | 2 | One 283-entry local catalog; no scale goal. |
| Security beyond sane defaults | 2 | Closed models and no model-driven direct mutation are sufficient. |
| Hybrid retrieval quality | 18 | REQ-0053 requires vectors to participate in initial selection. |
| Adjudication integrity | 17 | Narration must consume validated outcomes without altering character state. |
| Graceful degradation | 10 | Missing Ollama model, bad dimensions or malformed model JSON must not stop narration/rules use. |

## Considered Options

1. **Service-owned, optional, lazy in-memory hybrid retrieval plus typed
   adjudication.** Add an `OllamaClient` embed operation behind the inference
   service lock; cache rule vectors only in memory when an embedding model is
   configured; validate dimensions; and fall back to lexical selection. Use
   strict schema models and a pure bounded state builder for adjudication.
2. **Ingest-time persisted vectors plus the same typed adjudication.** Generate
   and commit a vector for every canonical rule, then load it like reference
   data; query embedding remains service-owned. Dimension failure still falls
   back to lexical selection.
3. **Status quo.** Keep keyword-only `/rules` and direct player-text narration;
   retain the unused adjudication builders and empty model-system files.

## Rubric Scoring

| Option | Simplicity 15 | Reversibility 10 | Maintainability 12 | Reuse 10 | Fun 4 | Perf 2 | Security 2 | Retrieval 18 | Integrity 17 | Degrade 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1 | 4 — extends the current client/service/tool seam | 5 — empty config disables it; cache is process-local | 5 — transport, selector and parser keep distinct owners | 5 — Pydantic, existing client, lock and pure selector | 4 — local semantic retrieval plus schema handoff | 3 — lazy first-use catalog embedding costs once | 4 — only current local transport and closed models | 5 — query and catalog vectors affect the first ranking | 5 — strict parsing and non-mutating proposals | 5 — embedding and parse failures use explicit lexical/narration fallback | **95.0** |
| 2 | 2 — adds an embedding ingest artifact and refresh workflow | 2 — model changes invalidate committed numeric data | 3 — one more generated reference surface to review | 4 — fits canonical reference loading but changes PAT-ARCH-007 ingest | 3 — reproducible vectors are useful | 5 — no rule embedding in the request path | 4 — same local boundary; generated data is reviewable | 5 — vectors participate immediately after load | 5 — adjudication is equally safe | 4 — bad dimensions can fall back, but stale vectors survive restarts | **74.2** |
| 3 | 5 — no edit | 5 — no decision to undo | 2 — leaves two dead/partial paths | 4 — preserves today's boundaries | 1 — no new learning | 5 — no embedding work | 4 — existing local call boundary remains | 1 — `query_vector` is never supplied by `run` | 1 — adjudication contracts are unused | 5 — today's paths already run without embeddings | **59.2**; disqualified |

## Decision Outcome

Choose option 1. Add `ollama.embedding_model` as an optional string with default
empty. The existing `OllamaClient` owns the Ollama embed request, and the
inference service exposes it through the same non-reentrant lock used by chat
and generation. `/rules` lazily builds a process-local cache of rule-description
vectors only when configured, embeds the question, verifies one non-empty
dimension across usable catalog and query vectors, and supplies the query vector
to the first `select_rules` call. Empty configuration, transport errors, empty
responses and dimension inconsistency disable semantic scores for that call and
continue with the established lexical, expansion and training fallback.

Put closed adjudication contracts in `app/schemas/`; keep
`app/models/system/` empty-port cleanup by deleting those placeholder files. A
pure bounded assembler copies only required character, encounter, recent-turn
and action data from plain snapshots. The adjudicator prompt requests one
fenced JSON object; parsing accepts that fence first and a raw single-object
fallback, then validates with strict Pydantic `extra="forbid"` models. A
disabled adjudicator, model failure, malformed fence or validation failure uses
the existing narration input and emits fallback metadata. A validated outcome is
the only mechanical block passed to the narrator. Narration metadata records
adjudication status/outcome and bounded proposed character consequences; these
are proposals only and MUST NOT call mutation or character-write APIs. The
authoritative committed mechanics remain owned by PAT-ARCH-018/020/021/022.

Trade-off: the first embedded `/rules` request may perform a one-time batch and
be slower, and invalid semantic cache data adds no benefit; this is preferable
to committing model-specific vectors and a refresh workflow.

## Consequences

- Positive: hybrid selection is activated without a new dependency or durable
  index; model failures preserve today's behavior; narration and metadata gain a
  validated boundary; contracts stay in `app/schemas/`.
- Negative: cache warm-up adds one-time latency; embedding-model changes require
  process restart; malformed adjudicator output loses its semantic result.
- Follow-up: tests must use fake embedding/adjudication calls and cover empty,
  dimension-mismatch and malformed-output fallbacks. Keep logging to counts and
  exception types, never prompts, questions or state.

## Pattern Impact

- Creates proposed PAT-ARCH-023 for the strict, bounded, non-mutating
  adjudicator-to-narrator handoff.
- Uses PAT-ARCH-003/004/005/009/015/018/020/021/022.
- **Human sign-off required before acceptance:** extend accepted PAT-ARCH-003
  and PAT-ARCH-004 so the public service transport contract includes `embed`
  beside `generate` while retaining the one-lock/no-raw-client rule.
- **Human sign-off required before acceptance:** extend accepted PAT-ARCH-009 so
  deterministic selection may add optional vector scoring to its initial pass,
  while preserving in-memory selection, lexical/training fallback, budget,
  grounding metadata and counts-only logs.
