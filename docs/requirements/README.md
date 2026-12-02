# Requirements Backlog

Every requirement, need, or desired outcome handled through the coworking
workflow MUST first be restated using RFC 2119 keywords (MUST, MUST NOT, SHOULD,
SHOULD NOT, MAY, REQUIRED, OPTIONAL) before any architecture or spec work
begins. The restatement is a normative, testable statement — not a paraphrase.

`.github/BACKLOG.json` is the sole canonical requirements source.
`docs/requirements/LOG.md` is a generated, read-only view; links to its rows
remain valid. Mutate requirements only through `scripts/backlog.py`; do not
hand-edit either aggregate file. `add` and `set` regenerate the full view.
Run `scripts/backlog.py sync` to regenerate it and
`scripts/backlog.py sync --check` to check for drift.

Each restatement receives the next sequential `REQ-NNNN` id and links forward
to any ADR and spec it produces.

See [docs/adr/README.md](../adr/README.md) and
[docs/specs/README.md](../specs/README.md) for the rest of the traceability
chain.
