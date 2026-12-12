# Audit Inventory Baseline

This inventory records the audit input observed before WP-1. A row classified
`tool-error` is not evidence of a source defect, and a `noise` row is excluded by
the scope contract rather than remediated in product code.

| classification | evidence | owner path | remediation priority |
| --- | --- | --- | --- |
| confirmed | `audit.sh` counted and analyzed generated trees because excludes differed by analyzer, so source metrics were not reproducible. | `audit.sh` | P0 — resolved by `docs/audit/audit-scope.json` and the collector contract. |
| confirmed | analyzer pipelines used `head`/`tail`, which could hide configuration, crash, or broken-pipe exits. | `audit.sh` | P0 — resolved by explicit exit and zero-input checks. |
| noise | `venv-dnd-server/`, `mutants/`, caches, `node_modules/`, `dist/`, `build/`, output copies and generated reports contaminated aggregate counts. | `venv-dnd-server/`, `mutants/`, `frontend/node_modules/`, `frontend/dist/`, `frontend/build/`, `output/` | P1 — excluded, not source work. |
| tool-error | Biome configuration failed instead of completing its frontend lint scan. | `frontend/src/` | P1 — pin Biome 1.9.4 and a compatible config; rerun before classifying findings. |
| tool-error | dependency-cruiser reported a zero-module scan for the selected frontend root. | `frontend/src/` | P1 — abort and rerun with an explicit owned-root input. |
| tool-error | Wallace failed during CSS analysis; no valid stylesheet metric was produced. | `frontend/src/index.css`, `frontend/src/styles/` | P1 — rerun a pinned compatible invocation before remediation. |
| tool-error | stylelint invocation failed before producing trustworthy CSS diagnostics. | `frontend/src/index.css`, `frontend/src/styles/` | P1 — rerun the pinned compatible config before remediation. |
| tool-error | jscpd failed or was interrupted, so no duplication result was retained as a finding. | `app/`, `scripts/`, `tests/`, `frontend/src/` | P1 — rerun over the scope collector input before remediation. |

## Baseline consumed by later work packages

- Owned roots: `app/`, `scripts/`, `tests/`, `frontend/src/`.
- Baseline source inventory: 400 files (317 Python, 22 TypeScript, 30 TSX, 31
  CSS), excluding generated trees and copied output.
- Backend analyzer owner: `app/`, `scripts/`, and `tests/`.
- Frontend/CSS analyzer owner: `frontend/src/`; CSS is the union of
  `frontend/src/index.css` and `frontend/src/styles/`.
- No product source behavior is changed by WP-1.
