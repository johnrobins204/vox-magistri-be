---
id: ADR-0033
status: proposed
date: 2026-12-05
requirement: REQ-0051
supersedes: null
superseded_by: null
---

# Persist new-campaign setup as a session-owned bootstrap

## Context

REQ-0051 crosses the existing session, opening, world-memory, and three-zone playboard
flows rather than adding an isolated modal.

| Fact | Evidence |
|---|---|
| “New Tale” currently creates a session immediately and clears `messages` before the request succeeds | `frontend/src/App.tsx::startNewSession` |
| Session creation accepts only an optional character and writes a new UUID session | `app/schemas/v1.py::SessionCreateReq`, `app/api/v1/session.py::create_session` |
| Opening narration already has an idempotent persisted assistant row, but its input is implicit character/world matching | `app/api/v1/turn.py::open_session`, `app/services/opening_narration.py` |
| World entities are global or owned by one session; session reads currently include global plus same-session rows | `app/services/repos.py::list_entities` |
| Central chat is the stable Game Table and world browsing remains in the Game Tools explorer | `PAT-ARCH-016`, `PAT-ARCH-017`, `frontend/src/App.tsx` |
| Model calls are already owned by the locked inference service; one-shot prompts may remain outside the chat-history builder | `PAT-ARCH-003`, `app/services/inference_service.py::generate` |

## Decision Drivers

Weights use High=3, Medium=2, Low=1 from `docs/constraints.md`; scores are 1–5.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | Part-time hobby code should reuse the existing create/opening routes |
| Reversibility | 3 | The setup must be removable without rewriting old sessions or world lore |
| Maintainability for one person | 3 | The modal must not own a fragile multi-request domain transaction |
| Reuse of existing patterns/dependencies | 2 | The store, inference service, and modal/chat conventions already exist |
| Fun / learning value | 2 | A complete vertical campaign-start flow has direct user-visible learning value |
| Performance / scalability | 1 | SQLite and one serialized LLM call already dominate the existing flow |
| Security beyond sane defaults | 1 | No production tenancy or expanded privilege model is required |
| End-to-end integration | 3 | Session, prompt, opening, selected lore, explorer, and central chat must agree |
| Non-destructive change preservation | 3 | Existing lore, current messages, draft input, and unrelated work must survive |

## Considered Options

1. **A — Session-owned setup with referenced world elements:** accept a closed optional
   `campaign_setup` object on session creation; persist its prompt and selected entity
   links in the same store transaction; expose a read-only prompt-suggestion action
   through the existing inference service; make opening narration consume the persisted
   setup and linked entities; switch the client to the new session only after opening
   succeeds. Retry uses the retained setup/session and the existing idempotent opening.
2. **B — Frontend orchestration with copied records:** create the session, copy every
   selection as a new session entity, save the prompt as a campaign note, then extend
   and call the opening endpoint. Rollback is best-effort in the modal.
3. **C — Treat setup as ordinary narration:** create a normal session and encode the
   prompt plus selected names into a `/narrate` command sent through the central chat.
   No campaign-setup record or explicit opening bootstrap is added.

## Rubric Scoring

| Option | Simp | Rev | Maint | Reuse | Fun | Perf | Security | Integration | Preservation | Weighted Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| A | 3: one additive migration and two focused contracts | 4: links are additive and do not rewrite entities | 4: one server-owned setup contract | 5: uses PAT-ARCH-001/003/005/008 and current opening | 4: completes a visible modal-to-world-to-chat slice | 4: one relation read plus the existing opening LLM call | 5: closed bounded models; suggestion route uses the local token | 5: persisted setup directly feeds opening, world reads, and chat | 5: references originals; active UI waits for success | **90** |
| B | 4: mostly composes existing public routes | 2: copied lore needs cleanup and diverges from originals | 2: modal coordinates several failure points | 5: reuses notes, entities, session, and opening APIs | 2: mostly UI wiring around duplicate records | 3: several sequential writes before inference | 4: existing API boundaries are retained | 4: can expose all surfaces but via independent records | 2: partial success leaves copies or an orphan session | **63** |
| C | 5: one new modal around existing `/narrate` | 5: no schema or entity mutation | 3: setup meaning is hidden in command text | 5: reuses PAT-ARCH-003/004 unchanged | 2: little new durable behavior | 5: no extra store transaction | 4: uses existing authenticated chat | 2: no durable selection or explicit idempotent opening | 4: originals stay untouched, but retry duplicates chat commands | **80** |

## Decision Outcome

Choose **A (90/105)**. Session creation becomes the single closed boundary for
campaign setup, while prompt generation remains non-persistent and opening remains
idempotent. The store will add an additive campaign prompt field and an
append-only session/entity link table; `SqliteSessionStore.list_entities(session_id)`
will include linked rows without cloning or updating them. This also lets later
narrator prompts and the Explorer resolve fresh entity data through the existing
store API.

The frontend will preserve its modal draft and a pending session id after a create or
opening failure, and will not clear the current messages, socket, active selection, or
world state until the new opening is available. A successful setup will then enter the
existing Game Table as the first narrative assistant message. This trades two small
schema additions for avoiding copied lore and a client-owned compensation protocol.

## Consequences

- Positive: custom prompt, exact selected lore, opening narration, and later world
  reads share one persisted campaign setup.
- Positive: selected entities remain owned by their original scope and concurrent
  edits are observed rather than overwritten.
- Positive: existing New Tale/session behavior, message correction rules, and
  Game Table/Game Tools ownership remain intact.
- Negative: additive store/Protocol fields and migration tests are required.
- Negative: the setup is two-phase across LLM generation; a failed opening leaves a
  valid inactive session that the modal must retain for idempotent retry.
- Risk accepted: prompt generation and opening stay separate one-shot model calls, but
  both enter only through the inference service's lock.

## Pattern Impact

Uses accepted PAT-ARCH-001, PAT-ARCH-002, PAT-ARCH-003, PAT-ARCH-005,
PAT-ARCH-008, PAT-ARCH-013, PAT-ARCH-016, and PAT-ARCH-017 without changing them.
No new pattern is needed: the decision is a single campaign bootstrap contract, not a
second reusable call site, and no abstraction should be generalized speculatively.
