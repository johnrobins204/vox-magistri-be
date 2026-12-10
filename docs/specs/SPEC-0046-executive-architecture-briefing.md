---
id: SPEC-0046
requirement: REQ-0058
adr: null
status: draft
date: 2026-12-09
---

# Simplified executive architecture briefing (spec-lite)

## 1. Requirement

[REQ-0058](../requirements/LOG.md#req-0058). ADR: none.

- Revise only `docs/vox-magistri-enterprise-architecture-overview.md`; retain
  evidence labels and repository citations, but make the briefing easier for a
  busy executive to scan.
- Remove all references to the excluded architecture-knowledge product,
  including crosswalk, positioning, product-specific questions, and roadmap
  language.
- State clearly what the checked-in solution demonstrates, while framing absent
  controls and operating evidence as gaps rather than production capability.
- Use the spec-lite fast path; preserve
  `SPEC-0045-enterprise-architecture-overview.md` as historical REQ-0057 work.

## 2. Test Spec

Validation is static and documentation-only. Inspect the rendered Markdown,
check repository-relative links, run a case-insensitive text search for the
excluded term, and run `git diff --check`. No runtime test or implementation
code change is required.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| T-1.1 | Excluded-term removal | A case-insensitive search for `LeanIX` in the artifact returns no matches, including in prose, tables, headings, links, and validation text | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.2 | Executive focus and simpler structure | The opening identifies audience, purpose, and maturity; the document has no more than six level-two sections and leads with a short summary and solution architecture essentials rather than a long multi-view catalogue | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.3 | Evidence discipline | Material statements visibly distinguish documented fact, interpretation, and open question; factual claims cite an existing repository path and do not turn gaps into capabilities | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.4 | Readiness claim boundary | The artifact does not present the solution as production-ready or as enterprise-secure, compliant, scalable, highly available, or operationally supported; any maturity language identifies those as absent or unassessed | `docs/vox-magistri-enterprise-architecture-overview.md` |
| T-1.5 | Documentation-only scope and hygiene | Markdown rendering and repository-relative links are sound, `git diff --check` is clean, and the implementation changes only the named artifact; no code, ADR, pattern, backlog, LOG, or historical spec is changed | `docs/vox-magistri-enterprise-architecture-overview.md` |

## 3. Work Packages

### WP-1: Simplify the executive architecture briefing

- **Code-writer:** Python Developer (documentation-only package)
- **Files:** `docs/vox-magistri-enterprise-architecture-overview.md`.
- **Inputs:** The existing named artifact, the current repository as the sole
  evidence base, and this package's five static tests. Retain only claims
  verifiable from checked-in sources. Do not use or edit
  `.github/BACKLOG.json`, `docs/requirements/LOG.md`,
  `docs/specs/SPEC-0045-enterprise-architecture-overview.md`, or external
  product material.
- **Outputs:** One revised Markdown briefing that: opens with a concise
  executive summary and maturity boundary; presents the core solution flow and
  essential application, model, data, and control boundaries; identifies the
  principal architecture strengths and evidence gaps; and ends with a short set
  of leadership questions or next-step decisions. Preserve a visible
  fact/assumption/question convention and direct path citations. Remove the
  product-specific crosswalk, positioning, and all related references. Keep the
  document to no more than six level-two sections and omit detail that does not
  help an executive understand, question, or scope the solution.
- **Acceptance criteria:** T-1.1 through T-1.5 pass. The resulting artifact has
  a clear, focused hierarchy and can be understood before reading supporting
  appendices because no supporting appendix is required. Every material
  repository claim has a nearby citation; interpretations and unknowns remain
  explicitly non-factual. No production, security, compliance, scale,
  availability, support, or deployment claim exceeds the checked-in evidence.
  No file other than `docs/vox-magistri-enterprise-architecture-overview.md`
  is changed by the implementation package, and the REQ-0057-era spec remains
  unchanged.
- **Patterns used/created:** none; the indexed spec/code patterns do not govern
  prose composition, and the architect's spec-lite fast path creates no pattern.

## 4. Other Details (at most ten lines)

- **Risks:** Excessive deletion could remove useful evidence; keep citations, labels, maturity limits, and the essential end-to-end flow.
- **Risks:** Executive concision could be mistaken for a readiness endorsement; repeat the explicit scope boundary near the summary and gaps.
- **Rollback plan:** Restore only `docs/vox-magistri-enterprise-architecture-overview.md` from the pre-change revision.
- **Patterns applied/created:** none; no indexed pattern or pattern file is changed.
- **Non-goals:** Rewriting SPEC-0045, altering architecture or implementation, adding enterprise-target design, evaluating a third-party product, creating an ADR, or changing dependencies and tests.
