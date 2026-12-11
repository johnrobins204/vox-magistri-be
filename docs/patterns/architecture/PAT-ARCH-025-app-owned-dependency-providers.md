---
id: PAT-ARCH-025
category: architecture
status: proposed
supersedes: null
superseded_by: null
---

# App-owned dependency providers and acyclic import layers

## Problem

A process-global service registry lets independently created FastAPI applications share
invisible state, while direct lookups inside handlers and imports from schemas into
services create coupling that bypasses normal request wiring.

## Context

Use for application services exposed to API routes and for cleanup of import cycles.
Session-store behavior remains governed by PAT-ARCH-001, prompt purity by PAT-ARCH-003,
and turn/action ownership by PAT-ARCH-020 through PAT-ARCH-022.

## Solution

1. The FastAPI application owns the runtime service registry on `app.state`.
2. `app/deps.py` exposes named dependency providers. Providers obtain services from
   `Request.app.state`; routes receive collaborators through `Depends`, including the
   turn workflow.
3. Routers, schemas and pure builders do not locate or import runtime services. Shared
   values used by schemas live in a neutral module rather than a service.
4. Domain models imported to construct or validate runtime domain values are declared
   at module scope when the dependency graph is acyclic. Function-local imports are not
   a cycle-resolution mechanism.
5. If multiple prompt APIs must preserve distinct text formats, one pure builder
   implementation owns each format and the other modules remain thin adapters.

## Consequences

- Positive: app instances are isolated, dependency injection is uniform and import
  direction is inspectable.
- Negative: dependency providers require a request context, and broad cycle cleanup
  still needs characterization tests.
- Reversibility: the registry may later move into a lifespan-owned typed container
  without changing route-level collaborator interfaces.

## Examples

Introduced by ADR-0042 for REQ-0066. Existing anchors are `app/deps.py`,
`app/factory.py`, `app/api/v1/turn.py`, `app/schemas/turn.py` and
`app/intelligence/prompt_builders.py`.
