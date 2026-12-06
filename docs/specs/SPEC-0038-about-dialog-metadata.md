---
id: SPEC-0038
requirement: REQ-0050
adr: ADR-0032
status: draft
date: 2026-12-05
---

# About dialog application metadata

## 1. Requirement

[REQ-0050](../requirements/LOG.md#req-0050). ADR:
[ADR-0032](../adr/0032-about-dialog-metadata.md) (proposed).

- Use a public, dedicated typed `GET /api/v1/about` endpoint; do not probe
  Ollama or couple this metadata to intelligence health.
- The response is an explicit allowlist: application name/version, active
  `ollama.model`, Python version, and FastAPI, Pydantic, React and Vite versions.
- Runtime values come from `get_settings()` or installed runtime metadata;
  application/frontend facts come from one reviewed checked-in source and no
  settings object, URL, token, credential or environment dump is serialized.
- Missing optional runtime/build facts are represented as `null`; the endpoint
  remains useful, and the dialog labels them `Unavailable`.
- Follow PAT-ARCH-005 and the existing `frontend/src/lib/api.ts` client pattern.

## 2. Test Spec

Tests are focused and offline. Backend route tests use `TestClient` with controlled
settings and metadata lookups; frontend tests mock only the About request.

### WP-1

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | GET contract and active model | `/api/v1/about` returns 200 with the explicit typed fields; an effective environment-overridden model is reported | `tests/test_about_api.py` |
| T-1.2 | Auditable versions and fail-soft lookup | Python/backend versions resolve from installed metadata and React/Vite from checked-in frontend metadata; lookup failure yields `null`, not 500 | `tests/test_about_api.py` |
| T-1.3 | Secret exclusion | The JSON and schema expose no URL, token, database, server, auth, arbitrary settings or environment fields | `tests/test_about_api.py` |
| T-1.4 | OpenAPI/build drift | Runtime OpenAPI matches the checked-in contract, and reported checked-in application/frontend facts are traceable to their source files | `tests/test_about_api.py`, `docs/api/openapi.json` |

### WP-2

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Successful metadata presentation | Opening the dialog fetches About metadata and renders the name, application version, model, Python and named dependency versions | `frontend/src/components/AboutModel.test.tsx` |
| T-2.2 | Unavailable values | `null` fields display a readable `Unavailable` label instead of crashing, `undefined` or an empty metadata block | `frontend/src/components/AboutModel.test.tsx` |
| T-2.3 | Request failure and lifecycle | A rejected/invalid response retains Vox Magistri identity and explanatory fallback text, while close/backdrop behavior remains operable | `frontend/src/components/AboutModel.test.tsx` |
| T-2.4 | Client contract | The helper calls only `/api/v1/about`, uses the standard JSON error behavior and returns the typed response | `frontend/src/components/AboutModel.test.tsx` |

## 3. Work Packages

### WP-1: Curated server-owned About endpoint

- **Files:** `app/metadata.py` (new), `app/schemas/v1.py`,
  `app/api/v1/about.py` (new), `app/api/v1/__init__.py`, `app/factory.py`,
  `tests/test_about_api.py` (new), `docs/api/openapi.json`.
- **Inputs:** `ADR-0032` selects a dedicated endpoint. `get_settings()` is the
  effective settings source and PAT-ARCH-005 requires a Pydantic response model,
  standard FastAPI errors and checked-in OpenAPI. `frontend/package.json` and
  `frontend/package-lock.json` are the reviewed frontend version sources.
- **Outputs:** one allowlisted response model and a fail-soft metadata reader plus
  an unauthenticated `GET /api/v1/about` route. The complete wire contract is
  `application_name: string`, `application_version: string`,
  `ollama_model: string`, `python_version: string | null`, `fastapi_version:
  string | null`, `pydantic_version: string | null`, `react_version: string |
  null`, and `vite_version: string | null`. No request body or inference service
  dependency is introduced. Refresh checked-in OpenAPI.
- **Acceptance criteria:** the package satisfies its Test Spec subsection; the
  route reads the effective model and performs no Ollama request. Checked-in
  application identity is authoritative, installed metadata supplies Python and
  backend versions, checked-in frontend manifests supply React/Vite versions, and
  every missing optional lookup is `null`. Serialized output and OpenAPI expose
  no fields beyond the eight named wire fields.
- **Patterns used/created:** PAT-ARCH-005 applied; no pattern created.

### WP-2: Fail-soft About client and dialog

- **Files:** `frontend/src/types.ts`, `frontend/src/lib/api.ts`,
  `frontend/src/components/AboutModel.tsx`,
  `frontend/src/components/AboutModel.test.tsx` (new), `frontend/src/index.css`.
- **Inputs:** The server contract contains exactly `application_name: string`,
  `application_version: string`, `ollama_model: string`, `python_version:
  string | null`, `fastapi_version: string | null`, `pydantic_version:
  string | null`, `react_version: string | null`, and `vite_version: string |
  null` at `GET /api/v1/about`. The existing client exposes base URL configuration
  and `parseJson`; the dialog already accepts `open` and `onClose`.
- **Outputs:** a TypeScript response type and client helper plus concise labelled
  metadata rows in the dialog. On open, request metadata once; while loading,
  after failure, or after an invalid response, keep “Vox Magistri” and existing
  explanatory content readable and show non-sensitive unavailable/loading copy.
  Replace the hard-coded `0.1.0` rather than add another version literal.
- **Acceptance criteria:** the package satisfies its Test Spec subsection.
  Successful data is rendered as supplied, each nullable value renders
  `Unavailable`, failed metadata never removes identity or dialog controls, and
  neither response errors nor metadata are written to console. The fetch helper
  uses the established client pattern and exposes no authentication or settings
  data. `npm test` and `npm run build` pass.
- **Patterns used/created:** PAT-ARCH-005 client contract applied; no pattern
  created.

## 4. Other Details (at most ten lines)
- **Risks:** version collectors or package manifests can drift; tests must pin each reported value to its source and fail softly only at runtime.
- **Rollback plan:** remove the About route/client call and restore static identity-only dialog text; leave unrelated intelligence health unchanged.
- **Patterns applied/created:** PAT-ARCH-005 (accepted) applied; none created.
- **Non-goals:** no build pipeline, Ollama connectivity probe, server credentials, arbitrary environment/configuration display, live update stream, or About-page redesign.
