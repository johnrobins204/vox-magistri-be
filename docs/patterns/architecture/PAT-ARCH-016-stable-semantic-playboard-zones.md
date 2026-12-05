---
id: PAT-ARCH-016
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Stable three-zone playboard identities

## Problem
Responsive or state-specific UI changes can blur a playboard region's meaning, duplicate slash-tool workflows, or make the mobile task order opaque.

## Context
Apply to the frontend playboard. The semantic identities are always left `Hero & Party`, center `Game Table`, and right `Game Tools`. Existing explicitly opened dialogs remain outside these regions and are not implicit duplicate state.

## Solution
- Give all three regions persistent labels, stable identifiers, and accessible names.
- Keep active hero and party context in `Hero & Party`; keep session messages, correction
  controls, and play narration in `Game Table`.
- Keep only genuinely unique, stateful tool affordances in `Game Tools`. Do not add a
  second click surface for behavior already exposed by a slash tool in the composer.
- Keep the encounter tracker in `Game Tools` when it manages persistent initiative,
  participant, HP, condition, turn, and character-link state that `/encounter` does not
  provide. Remove dice and attack launchers when their complete behavior is `/roll` or
  `/attack`.
- Use source/accessible order `Game Table`, `Hero & Party`, `Game Tools`; at desktop
  widths, named CSS grid areas place the regions left, center, and right. At narrow
  widths, stack that source order without tabs, hidden duplicates, or repurposed zones.
- Handle overflow, loading, empty, and error states inside the owning region, and
  assert semantic labels, responsive order, and tool/workflow reachability.

## Consequences
- Stable ownership and slash-tool ownership are easy to test and maintain.
- Narrow screens prioritize the active table while desktop users retain familiar
  left/center/right placement.
- Changing an identity or reintroducing a duplicate tool surface requires a new
  architecture decision and human approval.

## Examples
`frontend/src/App.tsx` composes `NarrativeLog`, `CharacterPanel`, and the persistent
encounter tracker as the three named regions. `frontend/src/index.css` assigns their
desktop grid areas and stacks them in game-table-first source order at the narrow
breakpoint. ADR-0025 selects the convention and the `/roll`/`/attack` deduplication.
