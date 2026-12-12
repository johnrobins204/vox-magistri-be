# Reproducible audit

Run the scoped audit from the repository root:

```bash
./audit.sh
```

`audit.sh` uses `docs/audit/audit-scope.json` to collect the owned `app/`,
`scripts/`, `tests/` and `frontend/src/` source paths. It excludes generated,
cached, dependency, build and report paths before every analyzer runs. The
checked-in `docs/audit/audit-findings.md` is the classification inventory for
the original report categories and residual findings.

For a fast deterministic inventory check:

```bash
./audit.sh --list-scope
./audit.sh --metrics
```

The audit may be redirected with `AUDIT_REPORT_FILE` while preserving the
normal command and scope. A zero-input scan, unexpected analyzer failure or
partial scan is a `tool-error` and makes the command exit nonzero. No tool error
is presented as analyzer-complete. Optional tool installation failure is
reported with its command output; the standard focused tests and gates are the
fallback verification, not a successful audit.

## WP-8 contract

- `test-audit-is-reproducible`: `tests/test_audit_reproducible.py` invokes the
  inventory entry point twice and compares owned paths and metric shape.
- `test-audit-closure-inventory`: that test verifies that every original report
  category has an allowed explicit classification in the closure inventory.
- `test-standard-gates-remain-green`: run `scripts/gate.sh` plus the focused
  `scripts/gate.sh tests/test_audit_reproducible.py`.

`audit.sh` pins analyzer versions, but generated timestamps and package-rendered
diagnostic text are not part of the equality contract. The owned path list and
count shape are.
