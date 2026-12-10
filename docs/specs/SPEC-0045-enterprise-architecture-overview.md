---
id: SPEC-0045
requirement: REQ-0057
adr: null
status: draft
date: 2026-12-09
---

# Concise enterprise architecture overview

## 1. Requirement

[REQ-0057](../requirements/LOG.md#req-0057). ADR: none.

- Deliver one concise, repository-grounded overview for Heads of AI Architecture
  and AI Delivery, using conventional enterprise-architecture views without
  presenting a proprietary LeanIX template as fact.
- Separate documented facts, explicit assumptions, and unresolved questions in
  every material view; cite repository paths for facts.
- Make a LeanIX-style mapping a small conceptual crosswalk only, not a prescribed
  taxonomy, configuration, or completeness claim.
- Use a documentation-lite workflow: one named artifact, documentation-only
  review, no implementation, dependency, ADR, or pattern changes.

## 2. Test Spec

Validation is static and documentation-only: inspect the rendered Markdown and
repository-relative links, compare citations with the current tree, and run
`git diff --check`. No runtime, unit, integration, or implementation-code test
is added or run for this requirement. The checks below define completion for the
single package.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| T-1.1 | Audience, scope, and concision | The document opens with its intended executive audience and purpose, states the snapshot date, and can be reviewed as a concise overview rather than a requirements or implementation guide | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.2 | Conventional architecture coverage | The document has named business/capability, application/component, technology/platform, integration/API, data, deployment/runtime, security/governance, and roadmap/change sections | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.3 | Evidence discipline and source inventory | Each material claim is labelled as a documented fact, assumption, or unresolved question; repository facts have path citations; a bounded source inventory names each source's purpose and any evidence gap | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.4 | LeanIX positioning | Any LeanIX-oriented content is explicitly a conceptual crosswalk, contains no proprietary-template claim, and distinguishes repository concepts from possible enterprise-tool categories | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.5 | Delivery plan and blockers | A concrete preparation plan, validation method, named blockers/assumptions, and roadmap limits are present without inventing owners, dates, controls, or deployment commitments | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.6 | Documentation-only scope and link hygiene | All repository-relative links resolve, `git diff --check` is clean, and the package changes only the named Markdown artifact | `docs/vox-magistri-enterprise-architecture-overview.md` |

## 3. Work Packages

### WP-1: Author and validate the repository-grounded overview

- **Code-writer:** Python Developer (documentation-only package)
- **Files:** `docs/vox-magistri-enterprise-architecture-overview.md` (new).
- **Inputs:** The current repository tree; this spec's audience and decisions;
  `docs/constraints.md`; `docs/patterns/INDEX.md`; the FastAPI and service
  structure under `app/`; the React/Vite structure under `frontend/`; contracts
  in `docs/api/`; architectural decisions in `docs/adr/`; delivery guidance in
  `docs/specs/`; runtime configuration in `settings.json`, `app/config.py`, and
  `restart.sh`; dependency metadata in `pyproject.toml`, `requirements.txt`, and
  `frontend/package.json`; and relevant checks in `scripts/gate.sh`, `tests/`,
  and `.github/workflows/ci.yml`. Use only sources that exist. Do not use
  `docs/requirements/LOG.md`, `.github/BACKLOG.json`, an unpublished system, or
  external LeanIX material as evidence for architectural claims.
- **Outputs:** One concise Markdown overview with: (1) title, audience, purpose,
  snapshot date, evidence legend, and scope boundary; (2) a source inventory
  table containing path, fact/view supported, and confidence or gap; (3) short
  conventional views for business/capability, application/component,
  technology/platform, integration/API, data, deployment/runtime,
  security/governance, and roadmap/change; (4) a compact conceptual crosswalk
  from selected repository concepts to possible enterprise-architecture/LeanIX
  categories, labelled as illustrative rather than prescriptive; (5) explicit
  assumptions, open questions, and blockers; and (6) a preparation plan and
  static validation record. Diagrams, if used, MUST aid the application/component
  or runtime view and MUST contain cited, documented nodes only.
- **Acceptance criteria:** T-1.1–T-1.6 pass. Facts are never represented as
  assumptions, and assumptions or questions are never phrased as installed
  controls or operating reality. The overview does not infer production hosting,
  scale, multi-tenancy, enterprise identity, compliance certification, LeanIX
  configuration, or roadmap commitments. The roadmap/change view derives only
  from checked-in ADR/spec/pattern statuses and marks status as snapshot
  evidence, while the blockers identify absent evidence needed for stronger
  deployment, ownership, security, and organizational-capability claims. No
  file outside the named output is changed, and no ADR or pattern is created,
  edited, proposed for acceptance, or marked accepted.
- **Patterns used/created:** none; no existing spec/code pattern governs this
  documentation composition, and the Senior Architect explicitly set no
  pattern change.

## 4. Other Details (at most ten lines)

- **Risks:** Executive brevity can overstate uncertain deployment or governance; citations and separate fact/assumption labels control that risk.
- **Risks:** Roadmap and status evidence can become stale; require a snapshot date and path inventory rather than durable operational claims.
- **Rollback plan:** Delete only `docs/vox-magistri-enterprise-architecture-overview.md`; no code, configuration, data, ADR, or pattern rollback is needed.
- **Patterns applied/created:** none; the Senior Architect determined no ADR or pattern change is warranted.
- **Non-goals:** LeanIX implementation guidance, proprietary-template claims, enterprise-target design, production/compliance assertions, runtime changes, implementation tests, dependencies, and unrelated documentation cleanup.
- **Blockers/assumptions:** The repository is the sole evidence base; absent hosting, ownership, organizational-control, and financial-services policy evidence remains explicitly unknown, not assumed.
