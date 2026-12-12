# Audit Closure Inventory

The first audit report had five numbered report categories. This closure
inventory classifies each category and preserves the confirmed residual
findings instead of treating a warning-free partial scan as success.

The pre-closure inventory used the legacy labels `| confirmed |`, `| noise |`,
and `| tool-error |`; closure rows normalize source findings to
`confirmed-resolved` or `confirmed-deferred-with-owner`. Its source schema was
`| evidence | owner path | remediation priority |`; the table below carries the
same evidence and ownership with explicit closure disposition.

| classification | original category | closure evidence | owner path | post-remediation disposition |
| --- | --- | --- | --- | --- |
| confirmed-resolved | `0-topology` | The first report counted generated virtualenv, cache, mutation and output trees. `audit.sh --metrics` now reports only the four owned roots, with 410 files and 67,407 lines at closure. | `audit.sh`, `docs/audit/audit-scope.json` | Scope excludes generated paths; reruns produce the same path and count shape. |
| confirmed-deferred-with-owner | `1-python` | The new scoped Ruff/Radon/Vulture sections complete. One production Vulture item remains: unused `collaborator` in `app/services/turn/turn_draft_service.py:199`; the structural complexity diagnostics are accepted audit debt rather than standard-gate failures. The 45 remaining Vulture test-fixture parameters are analyzer noise. | `app/`, `scripts/`, `tests/` | Residual complexity and the named unused production variable require a separate behavior-preserving remediation; their analyzer scans are not masked. |
| confirmed-deferred-with-owner | `2-react-typescript-javascript` | The original confirmed `lib/character.ts` → `types.ts` cycle is absent. Biome completes with 49 warnings; dependency-cruiser completes with four intentional orphan-module warnings and no errors or cycles. | `frontend/src/` | The 49 complexity/hook-dependency warnings and four orphan warnings are accepted for closure and remain visible in the generated report. |
| confirmed-resolved | `3-css` | The original 16 owned-path Stylelint defects (including `!important`, excessive specificity and descending specificity) are absent. Wallace now analyzes all 31 scoped stylesheets and Stylelint completes with no diagnostics. | `frontend/src/index.css`, `frontend/src/styles/` | Focused CSS audit tests and the existing frontend gates retain the guard. |
| confirmed-deferred-with-owner | `4-duplication-git-signals` | Generated-tree contamination reduced JSCPD from 6,774 clones to 105 clones over the owned source scope. Remaining clones are visible, not failed or truncated; the original Git churn signal is informational, not a code defect. | `app/`, `scripts/`, `tests/`, `frontend/src/` | Remaining duplication is accepted audit debt requiring separately scoped characterization before refactoring. |
| noise | `generated-trees` | Virtualenvs, caches, `mutants/`, `node_modules/`, build output, reports and logs are not owned source. | Generated paths | Excluded by `docs/audit/audit-scope.json`, not remediated in product code. |
| confirmed-resolved | `analyzer-biome` | Biome 1.9.4 now runs with a compatible temporary config and scans 85 frontend files. | `audit.sh` | Original configuration error closed. |
| confirmed-resolved | `analyzer-dependency-cruiser` | dependency-cruiser 16.10.0 receives explicit owned inputs and scans 111 modules/174 dependencies. | `audit.sh` | Original zero-module scan closed. |
| confirmed-resolved | `analyzer-wallace` | Wallace 3.0.0 receives root-relative owned paths and produces metrics for all 31 stylesheets. | `audit.sh` | Original path/configuration error closed. |
| confirmed-resolved | `analyzer-stylelint` | Stylelint 16.20.0 completes with the pinned temporary config. | `audit.sh` | Original configuration error and generated-path diagnostics closed. |
| confirmed-resolved | `analyzer-jscpd` | JSCPD 4.0.5 receives only collector-owned paths and completes without a pipe or interruption. | `audit.sh` | Original interrupted result closed. |

## Confirmed before/after reduction

- Confirmed generated-path/tool failures: 5 interrupted or invalid analyzer
  invocations before closure; 0 after closure.
- Confirmed frontend circular dependency: 1 before; 0 after.
- Confirmed owned CSS diagnostics: 16 before; 0 after.
- JSCPD aggregate: 6,774 clones before (mostly generated/copy contamination);
  105 after over the explicit owned scope. The 105 residual clones are accepted
  debt, not claimed as silently resolved.
- The first report's Python pipelines were truncated or contaminated, so Ruff,
  Radon and Vulture counts from it are not comparable to the complete scoped
  post-audit. Their complete residual output is classified above.

## Manual and environmental gaps

The audit requires the pinned Python/npm analyzers to be obtainable in the
local environment. If an optional analyzer is unavailable, `audit.sh` writes a
named `tool-error` section, returns nonzero, and standard gates/tests remain the
fallback evidence; it never converts that condition into analyzer-complete.
Timestamp and diagnostic rendering can differ across package installations, so
the reproducibility contract is identical scope paths and metric shape rather
than byte-identical prose.
