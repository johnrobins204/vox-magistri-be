---
id: PAT-ARCH-027
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Local-development token and direct-tool trust boundary

## Problem

The accepted tool pattern permits harmless client context, while REQ-0063
removes arbitrary context from the direct HTTP invocation boundary. Local token
authentication must also remain distinct from production identity and security.

## Context

Applies to the FastAPI HTTP/WebSocket adapters, `ToolInvokeReq`, and the direct
tool endpoint for REQ-0063 / ADR-0042. PAT-ARCH-001 and worker-owned tool dispatch
in PAT-ARCH-004 remain intact.

## Solution

1. The local-development Bearer token is compared to the configured
   `AuthSettings.local_dev_token`; the browser WebSocket carries the same local
   token as a query parameter.
2. Intelligence and session-creation HTTP routes invoke the local guard, and a
   WebSocket fails with policy code 1008 before acceptance or snapshot delivery
   when the token is invalid.
3. The direct tool endpoint accepts only explicitly typed, non-authoritative
   fields. It does not accept or forward arbitrary request context.
4. `session_id`, `actor_id`, store and service identities originate in trusted
   server flow. Tool validation still checks actual session/participant state.
5. Unexpected direct-invoke errors are logged and exposed only as a stable
   generic 500 response.

## Consequences

- Positive: direct callers cannot manufacture tool authority, and transport
  authentication follows one local token rule.
- Negative: browser WebSocket URLs expose the local token to local URL/access
  logs.
- This accepted clarification governs direct HTTP invocation without changing
  the accepted worker-owned dispatch flow in PAT-ARCH-004.
- This is not production authentication, authorization, user identity, token
  issuance, CORS policy, rotation, multi-tenancy or a production-hardening claim.

## Examples

ADR-0042; `app/deps.py`; `app/api/v1/intelligence.py`;
`app/api/v1/ws.py`; `frontend/src/lib/config.ts`.
