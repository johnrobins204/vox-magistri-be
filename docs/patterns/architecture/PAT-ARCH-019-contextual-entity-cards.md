---
id: PAT-ARCH-019
category: architecture
status: proposed
supersedes: null
superseded_by: null
---

# Contextual entity cards for client-derived narration marks

## Problem
A visual mark derived from an entity list needs to reveal the existing entity
read model without introducing another fetch/store or turning ordinary hovering into
global navigation.

## Context
Apply when narration text is already segmented from a loaded `WorldEntity[]` by
PAT-ARCH-014 and a transient detail disclosure is needed. Do not use it for
server-owned message annotations, persistent entity editing, or a mark type with no
stable loaded record.

## Solution
- Render the matched `WorldEntity` directly; add no entity request, cache, mutation,
  or duplicate frontend store.
- Make the mark keyboard reachable and open one non-modal labelled card on hover or
  focus, with only one card active in the narration log. Keep it open while pointer
  or focus remains in the trigger/card.
- Dismiss on Escape, close button, outside pointer, or focus leaving both. Restore
  trigger focus after keyboard/button dismissal.
- Position the card fixed above the trigger with viewport gutters; flip below when
  needed and clamp horizontally. Use existing transient panel styling rather than a
  positioning dependency.
- Present name, kind, status, aliases, and lore notes; omit evidence and storage
  metadata. Show empty aliases/notes explicitly.
- Preserve PAT-ARCH-014 status visibility: canon and pending are available; rejected
  is not marked. Hover/focus never selects globally.
- Route deliberate `Open in World Builder` activation through the persistent Explorer
  selection path. An exact selection of an existing mark does not become a manual pin;
  raw unmarked selection retains that workflow.

## Consequences
- Context is fast, consistent with the loaded list, and reversible.
- Geometry/edge cases require browser verification and a clear focus style.
- The card duplicates field labels locally rather than creating a general-purpose
  universal asset component.

## Examples
Proposed by ADR-0029 for REQ-0046. Existing inputs are `frontend/src/lib/mentions.ts`,
`frontend/src/App.tsx`, and `frontend/src/components/NarrativeLog.tsx`.
