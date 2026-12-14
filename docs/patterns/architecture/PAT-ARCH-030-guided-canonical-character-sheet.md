---
id: PAT-ARCH-030
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Guided schema-complete character sheets with truthful consequence tiles

## Problem

A large canonical form can become either a partial single-scroll editor or a
generic schema renderer. The first omits fields and the second loses real-life
character-sheet order; ad-hoc catalog suggestions can also invent consequences
not supplied by reference data.

## Context

Apply to frontend editors whose draft mirrors a substantial mutable backend
model and whose choices are drawn from curated D&D catalogs. Do not use it for
small forms, read-only browsers, or domains with no canonical wire model. It
builds on PAT-ARCH-005, PAT-ARCH-006 and PAT-ARCH-026.

## Solution

- Keep one cloned canonical draft at the wizard controller. Explicit step
  components patch owned nested paths; never rebuild a partial draft or keep a
  parallel flat/domain projection.
- Maintain a reviewable field-to-step matrix against the complete serialized
  model. A round-trip test proves that editing one path preserves every other
  path. Include list-item, map, id, enum and timestamp fields.
- Order steps as a recognizable real-life character sheet: identity/origin,
  class/progression, abilities/proficiencies, combat/resources,
  equipment/treasure, spellcasting, story, assets and record metadata.
- Navigation, validation and final save belong to the controller. Focus moves to
  the step heading; Previous retains the draft; Cancel discards it; save emits
  one complete record.
- Render selectable catalog entries through one accessible consequence-tile
  component. Its typed input includes id, label, concise summary, one or more
  consequence facts, provenance and selected state. Consequences come only from
  an existing backend read model.
- Use current species implication text and factual weapon fields directly.
  Hardcoded labels, rules prose and generated text are not tile consequences.
  Missing catalogs get explicit loading/empty/unavailable states and raw
  canonical-value editing, tracked as separate backend work.
- Keep behavior/state React work separate from visual CSS work; implement and
  test the controller and steps before responsive/style packages.

## Consequences

The full model is reachable and draft retention is testable, but explicit step
components and a field matrix require upkeep when the backend shape changes.
The tile UX exposes catalog gaps instead of hiding them with fabricated prose.
Some raw fields remain available before their richer catalog is accepted.

## Examples

Accepted for REQ-0087 by ADR-0059. Current precursors are
`frontend/src/components/character/CharacterCreator.tsx` (one canonical draft)
and `frontend/src/components/SpeciesBrowser.tsx` (selectable factual tiles).

