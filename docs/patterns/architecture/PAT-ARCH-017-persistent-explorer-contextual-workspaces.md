---
id: PAT-ARCH-017
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Persistent explorer identity with retained contextual workspaces

## Problem
A rail that swaps unrelated components can lose campaign navigation, selection,
expansion, and scroll state, while remounting multiple explorers makes the persistent
workspace identity ambiguous.

## Context
Apply to Game Tools or another persistent asset-navigation rail containing multiple
mutually contextual views. Keep PAT-ARCH-016's stable region id, accessible name, and
source order. Do not use this pattern for independent dialogs or for a backend hierarchy.

## Solution
- Keep one explorer controller/root mounted under the persistent region identity.
- Own the discriminated navigation model and UI retention state above the contextual
  view switch, so the model survives combat, reference, or editor views.
- Derive virtual grouping from existing typed read models. Persist domain assets through
  their APIs, but do not persist folders, `parent_id`, or arbitrary paths solely for the
  explorer.
- Give each backend-backed asset one stable node identity and source; notes and world
  entities are mutable user data, while curated reference entries remain read-only.
- Contextual work may fill the rail viewport, but it must not replace the outer region,
  destroy the explorer controller, or reset retained navigation state.
- Make reference browsing a view of curated data, distinct from any composer slash-tool
  invocation; do not introduce duplicate launch buttons for identical slash behavior.
- Assert stable labels, one explorer instance, retained state across view switches,
  asset reload/navigation, and responsive overflow in tests.

## Consequences
- The user gets one campaign mental model and reversible contextual modes.
- The frontend owns one join/normalization layer across several backend read models.
- View-specific fetches and loading/error states remain inside the persistent rail.
- New durable folder structure still requires a separate architecture decision.

## Examples
ADR-0026 selects this accepted pattern for REQ-0042. `frontend/src/App.tsx` is the
intended host. PAT-ARCH-017 is human-accepted, and all SPEC-0031 work packages are
approved for execution; this acceptance finalization does not implement the feature.
