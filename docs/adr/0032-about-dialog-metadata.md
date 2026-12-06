---
id: ADR-0032
status: proposed
date: 2026-12-05
requirement: REQ-0050
supersedes: null
superseded_by: null
---

# Curated server-owned metadata for the About dialog

## Context

The dialog in `frontend/src/components/AboutModel.tsx` contains a literal `0.1.0`, while
`frontend/package.json` reports `0.0.0`; `get_settings()` can also override
`settings.json` from the environment, so the active Ollama model cannot be derived
accurately from frontend files. The metadata source therefore needs a safe, testable
contract. This follows PAT-ARCH-005 and [REQ-0050](../requirements/LOG.md).

## Decision Drivers

Scores use 1 (weak) to 5 (strong). High/medium/low weights are 3/2/1.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | A part-time solo project should avoid a build pipeline unless needed. |
| Reversibility | 3 | About metadata is low-risk and should be easy to change. |
| Maintainability for one part-time person | 3 | The displayed facts must have one clear ownership point. |
| Reuse of existing patterns/dependencies | 2 | PAT-ARCH-005, Pydantic and stdlib metadata tools already exist. |
| Fun / learning value | 2 | The charter treats it as a real, but secondary, criterion. |
| Performance / scalability | 1 | This is an occasional read, so scale is intentionally non-driving. |
| Security hardening beyond sane defaults | 1 | Only REQ-0050's concrete secret-exclusion need is in scope. |
| Accuracy and auditability | 3 | Versions and the environment-overridable Ollama model must reflect active facts. |
| Secret / credential exclusion | 3 | A metadata response must use an allowlist, not serialized settings. |
| Readability during failure | 3 | The dialog MUST retain readable identity information when metadata is unavailable. |
| Focused testability | 2 | Component and API/contract tests SHOULD verify the behavior. |

## Considered Options

1. Add a dedicated public, typed `/api/v1/about` metadata route; derive an explicit
   allowlisted response from checked-in application metadata, `get_settings().ollama.model`,
   Python/package runtime inspection, and frontend labels/fallbacks.
2. Extend `/api/v1/intel/status` with model, runtime and dependency fields and let the
   dialog reuse the state App already loads during bootstrap.
3. Add active model to `/intel/status`, but maintain a separate checked-in frontend build
   metadata file for app and frontend versions; show that data independently of the API.
4. Keep the current literals.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Pattern reuse | Fun | Performance | Security | Accuracy | Secret exclusion | Failure readability | Tests | Weighted total |
|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Dedicated route | 4 — one small schema/route/client path | 5 — an isolated response field list is independently replaceable | 4 — one server-owned source feeds every client | 5 — follows PAT-ARCH-005 and existing `frontend/src/lib/api.ts` | 3 — useful metadata plumbing, no framework novelty | 5 — no Ollama call and occasional GET | 4 — explicit response typing provides the sane required boundary | 5 — active settings and runtime versions are read by the server | 5 — only named fields are serialised | 5 — route failure leaves checked-in client identity/fallback text | 5 — route, OpenAPI and component failure cases are separable | **119** |
| 2. Extend status | 5 — no new endpoint or bootstrap request | 4 — About additions are coupled to the streaming status contract | 3 — health and descriptive metadata acquire distinct lifecycles | 5 — directly extends the existing typed route/client | 3 — modest extension of PAT-ARCH-015 | 4 — About incurs the existing threaded Ollama probe | 4 — response remains explicitly typed | 5 — server settings and runtime remain authoritative | 5 — named additions avoid raw settings | 3 — route can return 503 when its inference service is absent | 4 — existing health tests can cover extra fields | **107** |
| 3. Split frontend metadata | 3 — requires keeping an extra build file aligned | 4 — either half can be changed independently | 2 — Python and frontend facts then have two owners | 3 — uses existing API style but invents a metadata-file convention | 4 — offers build-metadata experimentation | 5 — static frontend facts require no request | 4 — a curated file is safe if reviewed | 3 — checked-in versions can drift from runtime, as `0.1.0` vs `0.0.0` already demonstrates | 5 — no settings object is exposed | 4 — identity remains visible even if status fails | 3 — drift needs an additional file/build test | **92** |
| 4. Status quo | 5 — no edit | 5 — nothing new to undo | 5 — no new code to maintain | 5 — keeps existing component structure | 1 — does not address the requirement | 5 — no new work | 2 — literals happen to contain no secrets but are not enforceable | 1 — current version disagrees with `frontend/package.json` and has no active model | 5 — today it exposes no credentials, by accidental omission | 5 — static content always renders | 1 — no focused contract or fallback behavior exists | **99** |

## Decision Outcome

Choose option 1. A dedicated typed route keeps factual metadata independent of Ollama
health, fits the accepted API contract, and gives the frontend a single place to request
active backend facts. The trade-off is one additional small route and fetch. The response
will expose only named, non-sensitive fields; the dialog will retain checked-in identity
and labelled unavailable values if the request fails. Application version, Python/selected
package versions, and the active `ollama.model` will come from reviewed source/runtime
facts, never raw settings, database values, URLs, auth data, or environment contents.

## Consequences

- Positive: reconciles the current version conflict; reports environment overrides correctly;
  keeps About readable when backend metadata cannot be loaded.
- Negative: the application version still needs an intentional checked-in update.
- Follow-up work or risks accepted: update OpenAPI per PAT-ARCH-005; add focused API,
  fallback-component, and stale-build-source tests without introducing a build dependency.

## Pattern Impact

Uses accepted PAT-ARCH-005. No accepted pattern changes and no new reusable pattern are
needed for this single feature.
