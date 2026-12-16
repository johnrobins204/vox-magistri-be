---
id: SPEC-0083
requirement: REQ-0094
adr: ADR-0064
status: implemented
date: 2026-12-15
---

# WebSocket-only live streaming

## 1. Requirement

[REQ-0094](../requirements/LOG.md#req-0094); proposed
[ADR-0064](../adr/0064-websocket-only-live-streaming.md).

- WebSocket is the sole live inference transport; worker ownership, durable REST
  status/recovery reads, cancellation, and ordered terminal events remain.
- ADR-0064 is not accepted, and accepted PAT-ARCH-015 still contains the
  dual-transport rule. Explicit human acceptance of ADR-0064 and the stated
  PAT-ARCH-015 revision is a hard gate before any implementation edit or test.
- One test-first Python package removes the REST event-stream adapter and its
  transport tests, preserves WebSocket behavior, and updates current contracts/docs.
- Historical specs and ADRs remain untouched unless they are current authority;
  active links from PAT-ARCH-003/004, PAT-ARCH-015, current tests and ADR-0057 to
  ADR-0024, SPEC-0052 or SPEC-0075 must remain valid or be explicitly reconciled.
- The implementation is deletion-focused: no new transport, fallback protocol,
  dependency, compatibility alias or application abstraction is permitted.

## 2. Test Spec

Tests are written and run first inside WP-1, after the human acceptance gate.
A red result is acceptable before removal only when it reports an existing
event-stream route, assertion, implementation marker or current-document claim.
The negative governance check must describe forbidden signatures without
exercising or preserving a server-sent transport.

### WP-1

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| WSO-01 | Inventory the runtime route table and OpenAPI | The only WebSocket route is `/api/v1/ws/sessions/{session_id}`; no REST path ending in `/messages/{message_id}/stream` exists and no response advertises an event-stream MIME type | `tests/test_session_rest.py`, `tests/test_ws_session.py`, `tests/test_openapi.py` |
| WSO-02 | Inspect active implementation, tests and named current-doc inventory | No event-stream MIME, `StreamingResponse`, framing helper, retired route or transport-specific old assertions remain outside the governance check; historical-spec and historical-ADR trees are excluded by construction | `tests/test_patterns.py` |
| WSO-03 | Preserve live links to historical authority | PAT-ARCH-003/004 retain their ADR-0024 model-boundary citations, `tests/test_ws_session.py` retains a valid SPEC-0052 link, ADR-0057 retains a valid SPEC-0075 link, and every resolved target exists; PAT-ARCH-015 identifies ADR-0064 for the revised transport rule | `tests/test_patterns.py` |
| WSO-04 | Submit and complete plain chat through WebSocket | The production socket emits user `entry`, live `token`, durable assistant `entry`, then `done`; one model call is used and `done` is terminal after the committed reply | `tests/test_inference_reply.py` or `tests/test_inference_streaming.py` |
| WSO-05 | Deliver migrated tool/workflow traces through WebSocket | Token/trace ordering, redaction and durable terminal state remain observable for plain chat, `/monster` and the registered rules workflow without a retired REST subscriber | `tests/test_inference_streaming.py` |
| WSO-06 | Keep worker and socket cancellation behavior | REST cancellation remains a valid non-streaming operation, running/queued jobs terminate as `cancelled`, socket disconnect unsubscribes without cancelling the worker, and late attachment reads durable state rather than replay | `tests/test_session_rest.py`, `tests/test_inference_streaming.py`, `tests/test_ws_session.py` |
| WSO-07 | Verify WebSocket-only structure and API snapshot | The inference service still owns one event producer; only `app/api/v1/ws.py::_await_reply` is a live transport subscriber, `_await_reply` requests traces, and checked-in OpenAPI equals runtime with the retired route absent | `tests/test_inference_architecture.py`, `tests/test_openapi_snapshot.py` |

## 3. Work Packages

### WP-1: Remove event-stream transport under a WebSocket-only regression contract
- **Code-writer:** Python Developer
- **Files:** `app/api/v1/session.py`; `tests/test_rest_streaming.py` (delete after
  retaining its REST cancellation coverage in `tests/test_session_rest.py`);
  `tests/test_session_rest.py`; `tests/test_ws_session.py`;
  `tests/test_inference_streaming.py`; `tests/test_inference_reply.py`;
  `tests/test_inference_architecture.py`; `tests/test_patterns.py`;
  `tests/test_openapi.py`; `tests/test_openapi_snapshot.py`;
  `docs/api/openapi.json`; `docs/api/websocket.md`;
  `docs/patterns/architecture/PAT-ARCH-015-unified-ollama-streaming.md`;
  `docs/patterns/INDEX.md`; `.github/copilot-instructions.md`; `README.md`;
  `docs/vox-magistri-enterprise-architecture-overview.md`. No historical spec or
  ADR file may be edited.
- **Inputs:** The present REST route and `_frame` helper are in
  `app/api/v1/session.py`; transport assertions are concentrated in the listed
  inference and REST test files; `app/api/v1/ws.py` and `docs/api/websocket.md`
  already define the production socket contract. ADR-0064 and the PAT-ARCH-015
  revision are currently proposed.
- **Outputs:** (1) path-bounded regression checks for the active inventory and
  historical links; (2) WebSocket replacements for all live-stream delivery
  assertions, with non-streaming cancellation retained; (3) deletion of the REST
  event-stream route/framing/import and its obsolete test module; (4) a revised
  accepted-pattern text/index, current docs and regenerated OpenAPI that state
  WebSocket-only live delivery.
- **Acceptance criteria:**
  1. **Human gate — sequence 0:** stop unless a human explicitly records
     acceptance of ADR-0064 and explicitly approves changing accepted
     PAT-ARCH-015 to WebSocket-only. Acceptance must not be inferred from a
     proposed status, this draft spec, a test result, or implementation intent.
     No application file, including `app/api/v1/session.py`, may be changed
     before that acceptance.
  2. **Sequence 1 — red tests:** first edit only the listed test files. Run
     the negative route/source/current-doc checks and changed WebSocket tests;
     expected failures identify the existing retired route/framing, old
     assertions, or current claims. Do not edit application or authority files
     to make this step pass.
  3. **Sequence 2 — implementation:** after the red evidence, remove
     `StreamingResponse`, the retired route, `_frame`, and event-stream
     response metadata from `app/api/v1/session.py`; retain REST submit, status,
     correction, regeneration and cancellation. Remove
     `tests/test_rest_streaming.py` only after its cancel/validation cases have
     WebSocket-independent equivalents in `tests/test_session_rest.py`.
  4. Rewrite old event-stream scenarios to observe the same worker contract
     through `app/api/v1/ws.py`, or through durable REST reads when the scenario
     is terminal recovery rather than live delivery. Do not duplicate every
     replaced scenario when equivalent `tests/test_ws_session.py` coverage
     already exists; preserve token, trace/redaction, migrated tool/workflow,
     cancellation, disconnect, durable terminal and late-attachment evidence.
  5. Update `tests/test_inference_architecture.py` to require exactly one live
     subscriber (`app/api/v1/ws.py::_await_reply`) and retain service-owned
     production, queue, trace and persistence checks. Extend
     `tests/test_patterns.py` with exact active-scope scans and live-link
     existence checks; exclude `docs/specs/` and historical ADRs by name, never
     by a blanket text allowlist. The governance test itself MUST NOT assert or
     emulate old transport behavior.
  6. After human approval, revise PAT-ARCH-015 and its INDEX entry to say the
     FIFO worker publishes to the sole WebSocket subscriber; cite ADR-0064 for
     transport authority while retaining ADR-0024 only for the still-applicable
     worker/model boundary. Leave PAT-ARCH-003/004 citations and historical
     artifacts unchanged. Preserve or reconcile active references to
     SPEC-0029/SPEC-0052/SPEC-0075 and ADR-0024/0044 without editing those files.
  7. Update only the named current docs. `docs/api/websocket.md` remains the
     authoritative event contract, and `docs/api/openapi.json` must be generated
     from runtime so the retired route and event-stream MIME disappear.
     `.github/copilot-instructions.md` and README/overview must not claim a
     current second live transport.
  8. **Sequence 3 — verification:** run, from the worktree root:
     `./venv-dnd-server/bin/python -m pytest tests/test_patterns.py -k
     websocket_only`; `./venv-dnd-server/bin/python -m pytest
     tests/test_session_rest.py tests/test_ws_session.py
     tests/test_inference_streaming.py tests/test_inference_reply.py
     tests/test_inference_architecture.py tests/test_openapi.py
     tests/test_openapi_snapshot.py`; update the snapshot with
     `UPDATE_OPENAPI_SNAPSHOT=1 ./venv-dnd-server/bin/python -m pytest
     tests/test_openapi_snapshot.py::test_openapi_contract_matches_complete_snapshot`;
     rerun the focused command, then run `scripts/gate.sh`. Before completion,
     `git diff --exit-code -- docs/adr` and
     `test -z "$(git diff --name-only -- docs/specs | grep -v
     '^docs/specs/SPEC-0083-websocket-only-live-streaming.md$')"` must pass.
     No `SSE`, `Server-Sent`, event-stream MIME, retired route, or old-framing
     symbol may remain in `app/`, `tests/`, or the named current docs; the only
     intentional historical occurrences are in untouched historical specs/ADRs.
- **Patterns used/created:** PAT-ARCH-001 (accepted), PAT-ARCH-003/004 (accepted,
  unchanged), PAT-ARCH-015 (accepted but human-gated revision required),
  PAT-SPEC-001 (proposed); no pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** a broad phrase scan can false-positive model/NDJSON streaming or historical records; bound scans to active transport signatures, active paths and explicit history exclusions.
- **Risks:** terminal recovery assertions may accidentally reintroduce replay semantics; recovery MUST use durable REST reads and live delivery only WebSocket events.
- **Rollback plan:** revert current docs/OpenAPI/pattern text, then test rewrites, application route deletion and the new governance checks; never restore dual transport as a compatibility alias without a new decision.
- **Patterns applied/created:** PAT-ARCH-001/003/004/015; PAT-SPEC-001; none created.
- **Non-goals:** REST polling, a second fallback transport, worker redesign, frontend behavior changes, new dependencies, backlog/LOG mutation, historical-artifact edits, or acceptance inferred without a human.
