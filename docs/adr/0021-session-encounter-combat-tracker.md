---
id: ADR-0021
status: accepted
date: 2026-12-02
requirement: REQ-0032
supersedes: null
superseded_by: null
---

# Session encounters use one JSON document and explicit REST transitions

## Context

Combat currently has dice and attack tools plus unused combat-domain classes, but no
persisted participant list, initiative, active turn, round, or frontend tracker.
World entities are campaign facts and are not suitable as mutable encounter state.
Browser-only state would disappear on restart and could not be injected into prompts.

The first tracker must be playable without implementing D&D combat rules. It needs to
support setup, initiative, turn order, HP, conditions, and narrator context while
remaining reversible and small.

## Decision

1. Add one nullable `encounter TEXT` column to `sessions` through migration v6.
   Store one JSON encounter document per session.
2. The document contains an encounter id, active flag, round, active participant id,
   and a participant list with id, name, side, initiative, current/max HP,
   conditions, and optional `character_link`.
3. REST routes own encounter mutations. A compact frontend tracker consumes them.
   The tracker is not a slash tool, and there is no action-economy or attack engine.
4. Initiative ordering is stable and deterministic: descending initiative, then
   participant creation order, with the first participant active.
5. Turn advancement moves through the ordered list and increments the round on wrap.
   Starting an already-active encounter and operations without an encounter use the
   approved 400/404 behavior.
6. The active narrator and side-chat prompts receive the same compact encounter
   section: round, active participant, turn order, HP, and conditions.
7. The session character may be linked to one participant. HP and condition updates
   to that participant also update the persisted session character through one
   explicit store method. Other participants remain encounter-local. No character
   domain-object write-back is inferred from names.
8. Reuse `app.models.character.character.Character`'s condition/HP conventions.
   Delete the unused duplicate `character/combat.py` and `character/effects.py`
   modules rather than creating a second combat model.
9. Encounter transitions are completed before any worker prompt read. Prompt input
   is copied from the store and remains bounded.

## Alternatives

- **Participant table:** normalized and queryable, but materially more schema, joins,
  and CRUD for one active encounter.
- **World entities:** mixes persistent canon facts with transient mutable combat state.
- **Browser-only tracker:** easiest UI but loses restart persistence and prompt access.
- **Slash tool only:** poor fit for repeated structured HP/condition updates.

## Consequences

### Positive

- One additive migration and small API surface.
- State survives restart and is available to every transport and prompt.
- Clear boundary between player-sheet write-back and encounter-local creatures.
- No speculative attack, damage, or action engine.

### Negative

- JSON document updates require replacing the encounter atomically.
- A session supports only one active encounter.
- Frontend and API validation must prevent malformed participant documents.

## Pattern impact

- PAT-ARCH-003 gains active-encounter prompt context for narrator and side-chat.
- PAT-ARCH-008 governs migration v6.
- PAT-ARCH-004 remains unchanged because encounter management is REST state, not a
  slash tool.
