---
id: ADR-0064
status: accepted
date: 2026-12-15
requirement: REQ-0094
supersedes: ADR-0024 (SSE transport portion only)
superseded_by: null
---

# WebSocket-only live streaming transport

## Context

The current system has one worker-owned inference stream, but exposes it through
both REST SSE and WebSocket. `app/api/v1/session.py` registers
`GET /sessions/{session_id}/messages/{message_id}/stream`, frames
`text/event-stream` responses, and defines `_frame`; the browser already uses the
WebSocket contract in `docs/api/websocket.md`. Accepted PAT-ARCH-015 and current
docs describe both subscribers, so retaining one producer is still required while
removing the SSE transport is a semantic pattern change.

Evidence includes SSE-specific coverage in `tests/test_rest_streaming.py` and
REST `/stream` assertions in `tests/test_inference_streaming.py` and
`tests/test_inference_reply.py`; SSE claims also appear in
`.github/copilot-instructions.md`, `README.md`,
`docs/vox-magistri-enterprise-architecture-overview.md`,
`docs/api/openapi.json`, `docs/patterns/INDEX.md`, and PAT-ARCH-015. No frontend
SSE client was found. This ADR changes no application code.

**Triggers:** REQ-0094 supersedes the SSE transport decision in accepted
PAT-ARCH-015, and there are multiple viable transport-removal approaches.

## Decision Drivers

Scores are 1-5; weighted totals are normalized to 100.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 18 | The project favors deleting one obsolete adapter over broader transport work. |
| Reversibility | 10 | The repository is pre-launch, but public route and test changes should remain easy to reason about. |
| One-person maintainability | 18 | One live adapter leaves fewer framing, subscription and test lifecycles to debug. |
| Existing patterns/dependencies | 12 | The worker, subscription channel and WebSocket adapter already exist. |
| Fun / learning | 3 | Focused cleanup is preferable to an unrelated protocol framework. |
| Performance / scalability | 1 | Local single-user delivery is sufficient; scale is not a driver. |
| Security hardening | 2 | No new trust boundary or production hardening is requested. |
| Transport correctness | 24 | The codebase must have no SSE and must expose exactly one live transport. |
| Mechanical enforceability | 12 | Route, MIME type, test and documentation residue must be detectable after cleanup. |

## Considered Options

1. **Remove the REST SSE adapter and keep the existing WebSocket as the sole live
   transport.** Preserve the worker-owned stream and durable REST status/recovery
   reads.
2. **Remove SSE but add/formalize a REST terminal-status polling fallback.**
   WebSocket remains the sole live transport; REST gains explicit recovery
   semantics rather than token delivery.
3. **Status quo: retain SSE and WebSocket subscribers.**

## Rubric Scoring

| Option | Simp 18 | Rev 10 | Maint 18 | Reuse 12 | Fun 3 | Perf 1 | Sec 2 | Correct 24 | Enforce 12 | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Delete SSE, retain WS | 5: removes one route, frame helper and its tests | 4: pre-launch route removal has one clear rollback point | 5: one adapter owns live subscription behavior | 5: uses the existing worker channel and WS in `app/api/v1/ws.py` | 2: focused cleanup | 5: avoids duplicate live connections | 4: removes an exposed streaming surface | 5: exactly satisfies WS-only live transport | 5: text/OpenAPI tests can prohibit the route and MIME type | **96** |
| 2. Delete SSE, formalize REST polling | 3: extra status contract/tests beyond deletion | 5: durable polling is independently reversible | 3: two delivery models still require explanation | 4: reuses an existing status route but adds semantics | 3: exposes a small recovery design | 2: polling adds local request traffic | 4: uses existing authenticated REST boundary | 5: polling is non-live, so WS remains sole live transport | 3: requires a new negative distinction between polling and streaming | **76** |
| 3. Retain both | 5: no edit | 2: dual public transports remain entrenched | 1: duplicate framing and lifecycle tests remain in two files | 5: no dependency or worker change | 1: preserves known duality | 4: low local overhead but duplicate subscriptions are possible | 3: no new boundary, but the SSE surface remains | 1: directly violates REQ-0094; **disqualified** | 1: continued SSE tests preserve forbidden residue | **47** |

## Decision Outcome

Choose **Option 1 (96/100)**. Remove the REST SSE route and framing code, remove or
rewrite SSE-specific tests, regenerate the current OpenAPI document, and revise
current documentation so WebSocket is the sole live transport. Keep the worker's
thread-safe subscription mechanism because `app/api/v1/ws.py` is a live consumer;
this is transport removal, not removal of worker-owned streaming. Existing REST
submission and durable status/recovery operations remain non-live.

The required implementation scope is inventory-driven:

| Scope | Required cleanup evidence |
|---|---|
| Runtime | Remove the `/stream` endpoint, `StreamingResponse` use and `_frame` from `app/api/v1/session.py`; retain REST cancellation because it is not streaming. |
| Tests | Remove `tests/test_rest_streaming.py` SSE assertions; rewrite `/stream` cases in `test_inference_streaming.py`, `test_inference_reply.py`, and `test_inference_architecture.py` around WebSocket coverage. |
| Current docs/contracts | Remove SSE claims from copilot instructions, README, enterprise overview, OpenAPI, PAT-ARCH-015, and the pattern index; retain `docs/api/websocket.md` as the live event contract. |
| Governance | Add a test-first structural check for `text/event-stream`, SSE route/framing, and current-doc claims, with historical files explicitly excluded. |

Historical `SPEC-0029`, `SPEC-0052`, and `SPEC-0075`, and the transport portions of
ADR-0024/ADR-0044, are not implementation authority and must not be edited. The
new decision supersedes only the SSE transport portion; the worker ownership,
pooled-client, wakeable subscription and cancellation rules remain applicable.

## Consequences

- Positive: one live transport, one framing contract and fewer duplicate tests.
- Negative: non-browser or REST-only clients lose live token delivery and must use
  durable REST reads rather than streaming.
- Trade-off: a smaller protocol surface is favored over a presently unused
  second browser-reachable transport.
- Live historical references identified: accepted PAT-ARCH-015/INDEX live-link
  ADR-0024; accepted PAT-ARCH-003/004 cite ADR-0024 for the retained model
  boundary; `tests/test_ws_session.py` references SPEC-0052; accepted ADR-0057
  references SPEC-0075. These references are evidence to preserve or reconcile,
  not permission to edit historical artifacts.
- Implementation may start only in a test-first work package after human
  acceptance of this ADR and the PAT-ARCH-015 change.

## Pattern Impact

- **PAT-ARCH-015 requires a semantic revision:** change “REST SSE and WebSocket
  are subscribers” to “WebSocket is the sole live subscriber,” and update its
  `docs/patterns/INDEX.md` summary and ADR reference. It is accepted, so neither
  file is changed by this planning action and human sign-off is required.
- No new pattern is needed; PAT-ARCH-001's thin-adapter rule and PAT-ARCH-015's
  worker-owned stream remain the governing architecture.
- PAT-ARCH-003 and PAT-ARCH-004 need no semantic change; their ADR-0024 citations
  describe the retained single-provider/model-ownership boundary.
