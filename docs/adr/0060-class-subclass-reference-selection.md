---
id: ADR-0060
status: accepted
date: 2026-12-13
requirement: REQ-0088
supersedes: null
superseded_by: null
---

# Curated class reference tiles over the canonical progression draft

## Context

[REQ-0088](../requirements/LOG.md) addresses part of the pending class
dependency of [REQ-0087](../specs/SPEC-0078-guided-full-character-wizard.md)
(SPEC-0078, Other Details item 2; ADR-0059, Missing catalog dependencies item 2).
It does not complete REQ-0087 or that broader dependency.
An ADR is required because a curated upstream ingest and independent manual SRD
curation are viable approaches, and the scoped write-validation exception
below affects accepted PAT-ARCH-006.

| Finding | Evidence and limitation |
|---|---|
| Wizard can preserve multiclass entries | `ProgressionStep.tsx` edits `progression.classes[]`; `CharacterWizard.tsx` owns a cloned draft; `ClassLevel` has class and subclass slugs. |
| No class catalog exists at runtime | `app/api/v1/reference.py`, `app/reference/` and `scripts/ingest_open5e.py` have no classes route, canonical file or ingest projection. |
| Scratch data exists, not yet usable as a shipped catalog | `dnd_data/_manifest.json` records 151 Open5e v2 class records fetched 2026-11-01. `classes.json` contains both 2014 and 2024 SRD document records, including 2024 parent and subclass records with `subclass_of` links. The scratch directory is gitignored. |
| Licensing evidence is preliminary | `dnd_data/_documents.json` identifies WotC SRD 5.1 as CC BY 4.0/OGL 1.0a and SRD 5.2 as CC BY 4.0; `app/reference/ATTRIBUTION.md` names both. This metadata alone does not establish rights for every projected field or satisfy all attribution conditions. |
| Edition and usable coverage need audit | `Character.ruleset` is fixed to `5.5e`; no complete per-class/subclass census, source-field accuracy review or 2024 parent-link audit has been performed. Existing 2014/third-party records must not silently fill 2024 gaps. |

No source prose is reproduced here. The data findings are not a legal opinion
or a claim that the required complete selection catalog already exists.

## Decision Drivers

Weights follow `docs/constraints.md`: high 3, medium 2, low 1.
Requirement-specific weights are higher where failures would defeat the task.

| Dimension | Weight | Why it matters |
|---|---:|---|
| S: simplicity | 3 | One part-time developer; smallest scoped edit. |
| R: reversibility | 3 | Git-canonical data and small adapters can be revised. |
| M: maintainability | 3 | The reference ingest and wizard already have owners. |
| U: reuse | 2 | PAT-ARCH-005/006/007/030, existing React and httpx. |
| F: fun/learning | 2 | Selection and reference curation are the requested hobby work. |
| P: performance | 1 | Small offline catalog, household use. |
| X: security beyond defaults | 1 | Only a read-only reference route is proposed. |
| L: licensed, truthful source | 4 | Source rights, provenance and facts are mandatory. |
| C: canonical, non-mutating selection | 4 | IDs must survive multiclass edits without applying mechanics. |
| V: usable coverage and verification | 3 | Both class and subclass tiles need auditable consequence facts. |

## Considered Options

1. **Projected Open5e snapshot:** audit and curate 2024 SRD records at ingest,
   serve a read-only catalog, and connect per-entry wizard selectors.
2. **Manual official SRD curation:** independently transcribe/project permitted
   2024 source facts into the same canonical catalog and use the same selectors.
   This is viable subject to the same rights and coverage gates.
3. **Status quo:** retain raw class/subclass editing and unavailable tiles. This
   is safe to retain while blocked but is not a compliant completed solution.

## Rubric Scoring

Scores 1–5, maximum 130. Each cell states the evidence for its score.

| Option | S | R | M | U | F | P | X | L | C | V | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Projected snapshot | 4 — extends existing ingest and selector | 4 — canonical JSON is git-versioned | 4 — `ingest_open5e.py` already owns projections | 5 — uses PAT-ARCH-007, loader and tiles | 4 — enables wizard selection and curation | 4 — bounded offline file | 3 — one existing-style GET boundary | 3 — SRD metadata exists; field rights need audit | 5 — per-index slug patches use existing draft | 3 — 2024 parent/subclass records exist; coverage uncounted | **102** |
| 2. Manual official curation | 2 — separate source extraction and review | 4 — same versioned canonical file | 3 — each source update requires manual comparison | 3 — reuses loader/tiles but not bulk projection | 3 — manual source review teaches rules data | 4 — same bounded offline file | 3 — same read-only GET boundary | 3 — SRD metadata exists; exact source and rights still require review | 5 — same per-index draft patches | 3 — source content and sufficient facts still require census | **87** |
| 3. Status quo | 5 — no edits to current wizard | 5 — nothing new to undo | 2 — `ProgressionStep.tsx` remains raw-only | 5 — current selector and draft remain | 1 — requested tiles remain unavailable | 5 — no added catalog | 3 — existing boundaries unchanged | 2 — avoids new text but supplies no class consequences | 2 — raw slugs preserve data but are not selectable IDs | 1 — no class or subclass tiles to verify | **75** |

## Decision Outcome

Choose **Option 1 (102/130)**, conditional on the source gates below. Reuse
PAT-ARCH-005/006/007 and accepted PAT-ARCH-030; no runtime network dependency.
Normalize a minimal, attributed 2024 class dataset with stable repo-owned
slug IDs, source keys, edition, publisher, third-party flag, parent links,
and sufficient verified class and subclass consequence facts. Serve one typed
GET collection through the existing reference loader and response envelope;
update the checked-in OpenAPI contract. Do not copy unverified or unlicensed
source text. Do not present 2014 or third-party content as 5.5e.

Use the existing accessible tile/selector and controller draft. Each class
track gets its own selectors; choosing a class changes only that track's
`class_slug`, and choosing a subclass changes only its `subclass_slug`.
Filter subclass choices by the selected parent. Preserve all other tracks and
fields, including hit dice, level, HP and proficiencies. On a parent change,
retain an existing mismatched subclass visibly and let the user explicitly
replace or clear it; never silently delete it. Keep raw fields for unknown
IDs and show loading, empty, error and unavailable states. Tests must exercise
keyboard/selected semantics, per-track selection, mismatches, failures and
navigation/save round trips with multiple tracks.

No class rules engine, application of mechanics, automatic grants, HP or
proficiency calculation, character mutation endpoint, or additional runtime
dependency is authorized. Feature names or level facts are display-only and
must not be treated as granted features. Manual curation costs more review;
the chosen route trades that for dependence on a verified upstream projection.

## Consequences

- Positive: existing draft ownership and offline reference conventions remain;
  selections can show provenance without changing character mechanics.
- Negative: an ingest projection, endpoint, typed adapter and data audit are
  necessary; no unverified fallback can claim catalog completeness.
- **Blockers before catalog publication/feature completion:** enumerate 2024
  parent and subclass records and missing links; establish which entries have
  accurate, useful consequence facts for both tile types; cross-check source
  edition and field provenance against the actual SRD; verify the applicable
  license and required attribution for each projected field and ship notices.
  If insufficient, report the exact missing entries/facts/rights and retain
  raw editing; do not invent facts or substitute another edition. The local
  metadata is evidence of a candidate source, not verification of completeness.
- Verify unique stable IDs, valid parent links, dataset budgets, fail-soft
  loading and fail-hard CI validation; test the read-only response and
  attribution alongside the wizard. These tests are future work, not results.
- REQ-0087's broader class dependency also includes level features and hit dice;
  this selection-only decision neither authorizes their automation nor closes
  that dependency. No backlog change is authorized by this review.

## Pattern Impact

- Use PAT-ARCH-005, PAT-ARCH-007 and PAT-ARCH-030 unchanged. PAT-ARCH-030's
  file is accepted despite the stale proposed status in the INDEX.
- **Human accepted a narrow PAT-ARCH-006 exception:** its Solution
  7 calls for catalog-ID validation on user-record writes. Existing
  `ClassLevel` accepts string slugs, and REQ-0088 restricts backend work to
  read-only data and its endpoint. For these class/subclass IDs only, defer
  write-time catalog membership validation; preserve unknown raw values and
  do not alter character write paths. This is not permission to change other
  datasets or to silently change the accepted pattern. This exception does not
  authorize changes beyond these class/subclass IDs.
- No new reusable pattern is needed; do not modify any accepted pattern here.
