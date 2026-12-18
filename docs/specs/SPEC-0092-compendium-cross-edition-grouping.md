---
id: SPEC-0092
requirement: REQ-0103
adr: ADR-0072
status: draft
date: 2026-12-18
---

# Compendium cross-edition logical items

## 1. Requirement

[REQ-0103](../requirements/LOG.md#req-0103). Accepted
[ADR-0072](../adr/0072-compendium-cross-edition-grouping.md) selects a private,
metadata-derived frontend projection and refines the grouping clause of
[ADR-0067](../adr/0067-compendium-grouped-navigator-detail-frame.md).

- **Gate G1 — satisfied on 2026-12-18:** the human explicitly accepted
  ADR-0072 and its four resolved decisions. Acceptance evidence is recorded
  in accepted ADR-0072 and below; implementation may begin with WP-1.
- Cross-edition identity is a per-domain tested match on normalized name plus
  canonical source/document metadata.
- Rules use a reviewed `source_key` topic-to-group map, with unmapped entries
  under `Other rules`.
- Scope beyond rules applies to every domain where records provide reliable
  matching metadata. Domains or records without it retain lossless existing
  behavior.
- Edition labels and order use served edition/document metadata with a
  deterministic metadata order. Display `source` text is not parsed for years.
- One logical navigator row owns raw canonical variants; detail displays one
  raw variant at a time. Never synthesize, concatenate or hide edition prose.
- Rules use semantic groups, not edition or initial-letter buckets. Other
  domains use the identity projection where their records provide reliable
  matching metadata. Missing or ambiguous metadata is lossless fallback.
- Preserve all 12 domains, paging/search/source filtering, selection/focus,
  responsive panes and accessibility. No API, backend, ingestion, dependency,
  wire-model or dataset-shape change is allowed.

### Acceptance and handoff status

Accepted on 2026-12-18: ADR-0072 is the authority for these semantics and
refines ADR-0067 for REQ-0103 without superseding it. No WP implementation or
frontend verification has been newly run by WP-4. Current automated green
results and unresolved implementation evidence gaps are recorded in section 5.
The spec remains `draft` by the accepted ADR/spec handoff rule; it is not
changed to accepted by this package.

WP-4 documentation/evidence update prepared, but final status remains
blocked/in_progress by unresolved implementation evidence gaps found in
cleanup review. G1 remains explicitly accepted with the four decisions above
and with no reinterpretation or correction on 2026-12-18.

## 2. Test Spec

Every package is test-first. After G1 is explicitly accepted and recorded, add
that package's tests, run them to observe the stated red failure, then change
only its listed files. Frontend commands run in `frontend/`; focused Vitest is
`npm run test -- <path>`, then `npm run test` and `npm run build`. Existing
Compendium, structural and style-audit tests are regression gates.

### WP-1

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| GROUP-01 | Given accepted first-party 5e/5.5e records that satisfy the G1 identity rule, projection returns one logical item containing both raw variants in approved edition order; input is not mutated | `frontend/src/features/compendium-browser/navigatorModel.test.ts` |
| GROUP-02 | Third-party, duplicate same-edition, missing identity and G1-defined ambiguous records remain separate; every raw `id` appears exactly once and no prose is merged | same |
| GROUP-03 | Rules are grouped by every G1-approved `source_key` topic mapping; identical names in distinct approved semantic groups do not merge; unmapped topics use the approved `Other rules` fallback | same |
| GROUP-04 | Search-filtered variants still identify one logical item, while all G1-approved available editions are retained from the full canonical catalog; filtering then yields no dropped raw item | same |
| GROUP-05 | Every domain or record without reliable matching metadata preserves the current grouping output and standalone record behavior | same |

### WP-2

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| EDITION-01 | Navigator renders one button for approved cross-edition variants, but raw matches remain searchable by name/id and source filtering still narrows results without changing identity | `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| EDITION-02 | Selecting the logical item shows one raw canonical detail and an accessible edition control labelled with only approved edition labels; changing it replaces the detail without closing or reselecting the item | same |
| EDITION-03 | The control appears only when more than one approved variant exists, uses the current variant's selected/pressed state, and preserves detail heading focus and Back behavior | same |
| EDITION-04 | Domain/search/source changes preserve the existing disclosure, loading, retry, empty, narrow-pane and status contracts; edition changes do not refetch or affect another domain | same |
| EDITION-05 | The private projection/toggle components remain private to the feature and `index.ts` plus neighboring imports do not change | `frontend/src/features/compendium-browser/compendium.structure.test.ts` |

### WP-3

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| EDITION-CSS-01 | The module remains the sole `@layer modules` owner, has no imports/custom properties/primitives, and all new hooks are applied only by the Compendium owner/children | `frontend/src/styles/compendium.css.test.ts` |
| EDITION-CSS-02 | Edition controls wrap locally, provide at least 1.5rem targets, visible focus and a non-color selected cue, and do not overlap detail prose, tabs or Back at narrow widths | same |
| EDITION-CSS-03 | Existing navigator selection, pane behavior, detail overflow and reduced-motion rules remain intact; global layer/import audits stay green | same and `frontend/src/styles/style-audit.test.ts` |

### WP-4

| ID | Exercise / expected observable outcome | Target file |
|---|---|---|
| REQ103-DOC-01 | ADR-0072 is `accepted`, links REQ-0103/SPEC-0092, and contains the four resolved G1 decisions with no conflicting status or inferred acceptance | `docs/adr/0072-compendium-cross-edition-grouping.md` |
| REQ103-DOC-02 | This spec records package red/green commands and outcomes, manual responsive/a11y evidence, final boundary, handoffs and verification without claiming unrun checks | `docs/specs/SPEC-0092-compendium-cross-edition-grouping.md` |

## 3. Work Packages

### WP-1: Build the canonical logical-item projection

- **Code-writer:** React Developer
- **Files:** `frontend/src/features/compendium-browser/navigatorModel.ts`;
  `frontend/src/features/compendium-browser/navigatorModel.test.ts`; no other file.
- **Inputs:** G1 is explicitly accepted. Read accepted ADR-0072 for the exact
  identity, ambiguity, rules-topic, domain-scope and edition-order decisions;
  current `CompendiumEntry`, canonical `id/name/source/source_key/edition/
  third_party/document_key` fields, and `buildNavigatorGroups` behavior are the
  baseline. Existing 12-domain loaders and PAT-ARCH-006 canonical metadata remain
  unchanged.
- **Outputs:** Private pure types/functions that replace raw navigator items
  with logical items holding `key`, display name, ordered `variants` and the
  selected current raw entry, plus approved semantic grouping. Keep exports
  private to the feature barrel and add no API adapter.
- **Acceptance criteria:** Run GROUP-01..05 first and retain the red. Build
  identity and edition sets only from the accepted G1 metadata rule; apply the
  projection to every domain with reliable matching metadata; assign
  every raw record exactly once; never combine `description` or residual text.
  One item may hold at most one variant per approved edition; ambiguous records
  fall back to standalone items. Rules grouping uses the complete accepted
  topic map and `Other rules`; no edition/initial bucket remains. Domains not
  supported by reliable matching metadata retain their prior grouping/fallback
  output. Search uses visible raw matches to choose logical items, while
  variants come from the full
  catalog; source filtering must not drop a variant invisibly. Pass GROUP tests,
  existing navigator tests, full frontend tests and build.
- **Patterns used/created:** PAT-ARCH-006, PAT-ARCH-032 (accepted); none created.

**Package evidence:** React Developer. WP-1 red transcripts are not retained, so
package test-first red evidence is unresolved. Current automated green
evidence is recorded in section 5 and does not resolve the acceptance gaps.

### WP-2: Add logical selection and accessible edition switching

- **Code-writer:** React Developer
- **Files:** `frontend/src/features/compendium-browser/Compendium.tsx`;
  `frontend/src/features/compendium-browser/components/CompendiumNavigator.tsx`;
  `frontend/src/features/compendium-browser/components/CompendiumDetail.tsx`;
  `frontend/src/features/compendium-browser/types.ts`;
  `frontend/src/features/compendium-browser/Compendium.test.tsx`;
  `frontend/src/features/compendium-browser/compendium.structure.test.ts`;
  `frontend/src/features/compendium-browser/navigatorModel.ts` only if a type
  contract correction is required. No CSS, barrel, API, backend or data file.
- **Inputs:** G1 is accepted and WP-1 has current automated green evidence, but
  its full acceptance evidence remains unresolved. Navigator groups contain
  logical items with raw ordered variants. Current `selectedId`, source filter,
  responsive pane, focus restoration, detail-card presenters and creature
  canon/narrative tabs are the existing contracts.
- **Outputs:** Logical-item selection state, raw selected-variant state and a
  private accessible edition control in the detail frame. The control changes
  only the rendered raw variant and never leaves the item.
- **Acceptance criteria:** Run EDITION-01..05 first and retain red. Navigator
  buttons expose one logical name/summary and use the logical key for current
  state. Search/source filtering continues to operate on canonical raw records.
  The edition control is a labelled native control or button group; it names
  the edition choices from G1, exposes one selected value, and switches the
  exact retained variant's existing `ReferenceEntryCard`. It is absent for one
  variant. Keep selected logical item and pane on edition change; do not refetch;
  preserve creature tab state rules, focus/Back, loading/retry/status, domain
  reset, lazy loading and the public barrel. No component merges or invents
  text. Pass focused/structural tests, full frontend tests and build.
- **Patterns used/created:** PAT-ARCH-032 (accepted); none created.

**Package evidence:** React Developer. WP-2 red transcripts are not retained, so
package test-first red evidence is unresolved. Current automated green
evidence is recorded in section 5 and does not resolve the acceptance gaps.

### WP-3: Style only the edition-control contract

- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/modules/Compendium.module.css`;
  `frontend/src/styles/compendium.css.test.ts`; verify only
  `frontend/src/styles/style-audit.test.ts`, `frontend/src/index.css`,
  `frontend/src/features/compendium-browser/Compendium.tsx`,
  `frontend/src/features/compendium-browser/components/CompendiumNavigator.tsx`,
  `frontend/src/features/compendium-browser/components/CompendiumDetail.tsx` and
  `frontend/src/features/compendium-browser/types.ts`. No TS/TSX edit.
- **Inputs:** G1 is accepted and WP-1/WP-2 have current automated green evidence,
  but their full acceptance evidence remains unresolved. React supplies the
  final `CompendiumModuleClasses` hooks. Existing four-layer CSS, pane queries,
  semantic roles and module ownership are sufficient; no token is approved.
- **Outputs:** Module-only wrapping, target, focus and selected-state rules for
  the edition control, plus source-audit tests. No global or product behavior.
- **Acceptance criteria:** Run EDITION-CSS-01..03 first and retain red. Edit only
  the module and CSS test: keep one `@layer modules` block, consume semantics
  leftward only, define/applied hooks, avoid `@import`, custom properties and
  primitives, and preserve pane/list/detail overflow. Selected edition has a
  border/weight/shape cue in addition to color; wrapping and touch targets work
  at 320px and with long labels; focus is visible and reduced motion remains
  intact. Report any missing React hook instead of editing TSX. Pass focused
  CSS/audits, full frontend tests and build.
- **Patterns used/created:** PAT-ARCH-031 and PAT-ARCH-032 (accepted);
  none created.

**Package evidence:** CSS Developer. WP-3 red transcripts are not retained, so
package test-first red evidence is unresolved. Current automated green
evidence is recorded in section 5 and does not resolve the acceptance gaps.

### WP-4: Record acceptance, evidence and handoff

- **Code-writer:** Documentation/tooling work-package writer
- **Files:** `docs/adr/0072-compendium-cross-edition-grouping.md`;
  `docs/specs/SPEC-0092-compendium-cross-edition-grouping.md`; REQ-0103 backlog
  changes through `scripts/backlog.py` only, which regenerates the LOG. No
  application, frontend, visual, Python, or test file.
- **Inputs:** Before this package, the human has supplied each of the four G1
  decisions explicitly; otherwise stop. WP-1 through WP-3 retain actual red,
  green and any manual responsive/accessibility evidence. ADR-0072 is the
  architecture authority and this spec remains `draft`.
- **Outputs:** Accepted/linked authority status, exact human decision values,
  final spec evidence, ownership and verification record; `status` changes only
  after all implementation evidence passes.
- **Acceptance criteria:** Run the REQ103-DOC checks first and retain missing-
  acceptance/evidence red if applicable. Record rather than reinterpret the
  human values; list every WP owner, command, actual red/green result and
  performed/not-performed narrow/wide, keyboard, focus, screen-reader and
  no-horizontal-overflow check. Record no backend/API/data/dependency change and
  no pattern change. Do not edit product behavior, infer acceptance, claim
  unrun commands, or hand-edit backlog/LOG. Use `scripts/backlog.py` for
  requirement state and generated LOG updates. Run focused documentation/pattern
  verification and `scripts/quick-regression.sh --frontend`; pass DOC-01/02.
- **Patterns used/created:** PAT-ARCH-024, PAT-ARCH-031, PAT-ARCH-032
  (accepted); none created.

**Package evidence:** Documentation/tooling writer. Cleanup inspection found
the DOC-01/02 evidence gap. WP-4 records the latest human-supplied follow-up
and automated evidence without rerunning or claiming tests; unresolved
historical test-first, gate and manual evidence remains in section 5. No
application, frontend or test code was edited.

## 4. Other Details

- **Risks:** same-name records can be distinct topics; the G1 taxonomy/ambiguity table and lossless fallback are mandatory.
- **Rollback plan:** revert WP-4 through WP-1 in reverse order; no persisted data, endpoint, migration or API rollback is involved.
- **Patterns applied/created:** PAT-ARCH-006/024/031/032 accepted; none created or changed.
- **Non-goals:** backend/ingest/API/data-shape work, synthesized rules text, new dependencies, taxonomy invention, pattern semantics, or grouping records without reliable matching metadata.

## 5. Verification and boundary evidence

### Package ownership and test-first evidence

| Package | Owner | Red evidence | Green evidence |
|---|---|---|---|
| WP-1 | React Developer | No retained original red transcript; historical test-first red evidence is unresolved. | 331 full frontend tests and build passed. |
| WP-2 | React Developer | No retained original red transcript; historical test-first red evidence is unresolved. Follow-up red: 1 failed/37 passed, intended EDITION-04 duplicate creature-narrative fetch. | Follow-up targeted 45/45 passed; 331 full tests and build passed. |
| WP-3 | CSS Developer | No retained original red transcript; historical test-first red evidence is unresolved. | 331 full frontend tests and build passed. |
| WP-4 | Documentation/tooling writer | Cleanup inspection found DOC-01/02 evidence gaps; no machine-readable transcript exists. | Latest evidence is recorded; quick regression and full acceptance remain unresolved. |

No original WP-1/WP-2/WP-3 red transcript or count is invented or inferred.

### Commands and results

- Follow-up red: `cd frontend && npm run test -- src/features/compendium-browser/navigatorModel.test.ts src/features/compendium-browser/Compendium.test.tsx`
  -> **1 failed, 37 passed**; the intended failure was EDITION-04's duplicate
  creature-narrative fetch.
- Green: the same command plus
  `src/features/compendium-browser/compendium.structure.test.ts` ->
  **45 passed**.
- `cd frontend && npm run test` -> **47 files, 331 tests passed**.
- `cd frontend && npm run build` -> **passed**; warning only that a chunk
  exceeded 500 kB.
- `scripts/quick-regression.sh --frontend` -> **28 passed, 1 failed**. The
  failure is unrelated to this requirement: PAT-CODE-001 `getLogger` policy
  failures in `app/intelligence/voice_config.py:20` and
  `app/intelligence/voices.py:14`.
- Diff check -> **passed**.
- **No full gate run** was performed.

### Cleanup reviewer findings and follow-up/handoff

- The EDITION-04 edition-catalog/narrative refetch defect is now fixed.
- All 36 approved taxonomy topics plus fallback are tested.
- All 12-domain fallback is tested.
- Original WP-1/WP-2/WP-3 red transcripts remain unavailable.
- Quick regression and full-gate completion remain unresolved as above.
- Manual validation is explicitly **DEFERRED, NOT PERFORMED, and NOT PASSING**:
  320px, wide layout, keyboard, focus, screen reader,
  long-label/no-horizontal-overflow, and Back behavior.

These unresolved evidence gates block a complete WP-4 or spec acceptance claim.

### Manual responsive and accessibility evidence

320px, wide layout, keyboard, focus, screen reader,
long-label/no-horizontal-overflow, and Back behavior are explicitly
**DEFERRED, NOT PERFORMED, and NOT PASSING**. Only automated evidence is
available.

### Final boundary

The final boundary remains no backend, API, data, dependency or pattern change.
WP-4 changes only the two authority/evidence documents named in this spec and
makes no application, frontend, visual, Python, or test code edit. ADR-0072
and the exact taxonomy remain accepted and unchanged. SPEC-0092 remains
`draft/blocked`: the quick-regression gate, historical test-first red evidence
and deferred manual validation remain unresolved. WP-4 is not fully accepted
and the spec is not complete; no full gate was completed.
