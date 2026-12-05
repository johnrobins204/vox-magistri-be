---
id: PAT-ARCH-018
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Typed, auditable game-state mutations

## Problem

Character and gameboard state is stored as validated domain documents, but
arbitrary replacement or command-specific route sprawl can bypass domain intent.
REST and approved virtual-DM workflows could otherwise disagree about validation,
linked-state changes, audit evidence, and rollback behavior.

## Context

Apply to character, encounter, monster/gameboard, combat-outcome, level-up, and
related runtime state mutations decided by ADR-0027 for REQ-0043. It complements
PAT-ARCH-001/002 (explicit atomic store API), PAT-ARCH-004 (worker/tool boundary),
PAT-ARCH-005 (typed local-token API), and PAT-ARCH-008 (additive schema changes).
Implementation remains subject to SPEC-0032 work-package approval.

## Solution

1. **Use one mutation endpoint.** Expose game-state commands through exactly
   `POST /api/v1/sessions/{session_id}/mutations`; do not add one public POST route
   per command. Existing structural encounter lifecycle routes are not command
   endpoints.
2. **Close the request contract.** Define one Pydantic v2 discriminated union whose
   finite members each `extra="forbid"` and reject malformed/null values. FastAPI
   receives the union, so an unknown discriminator or undeclared field fails as 422
   before service dispatch. Do not accept generic dictionaries or replacement
   documents.
3. **Register typed mutators explicitly.** The mutation service owns one finite
   registry from declared union member types/discriminators to typed callables. The
   client selects only a command name, never a callable, store method, source,
   session, or audit metadata. Add a union member and registry entry together.
4. **Mutate copied domain models.** Load fresh data, validate it, execute the
   registered handler on a copy, and revalidate the result. Callers MUST NOT edit
   dictionaries returned by a store.
5. **Enforce one service boundary.** The route is a thin adapter; the service checks
   session/target linkage and invokes exactly one registered mutator. Approved
   PAT-ARCH-004 workflows use the same service and server-owned context.
6. **Commit state and evidence together.** A narrow store method saves all coupled
   character/gameboard results plus one bounded audit event in one SQLite
   transaction. Any domain, validation, serialization, foreign-target, or SQLite
   failure rolls all of it back.
7. **Keep audit and workflows bounded.** Record time, source, command, session/target
   ids, outcome, and concise reason/error; omit prompts, tokens, and full payloads.
   A post-commit external step needs an approved, tested, idempotent compensation;
   an atomic single-step command needs none.
8. **Preserve transport and domain conventions.** Use `require_local_token`,
   PAT-ARCH-001's Protocol boundary, PAT-ARCH-008's migration ladder, and
   PAT-ARCH-005 response/error/OpenAPI conventions.

## Consequences

- One closed request union and registry become the authoritative mutation catalog.
- New commands require a union member, handler, registry entry, and focused tests,
  but do not multiply public routes.
- Audit and coupled state cannot drift between transports or across routes.
- The finite registry is intentionally explicit; do not replace it with reflection,
  dynamic imports, arbitrary callable lookup, or client-provided handler names.

## Examples

- Existing direction: `app/services/encounter_service.py` validates copied encounter
  models and delegates pure transitions.
- Existing gap: `SqliteSessionStore.save_encounter(..., sync_character=True)` bypasses
  a named mutation command and audit event; SPEC-0032 WP-4 removes that shortcut.
- Human sign-off recorded 2026-12-05: the hybrid ADR-0027 endpoint/union/registry
  and PAT-ARCH-018 are accepted; implementation remains gated by SPEC-0032 work
  packages.
