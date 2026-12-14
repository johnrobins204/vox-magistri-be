---
name: wrap-up
description: "Wrap up finished work: verify against the spec, update the backlog, stage changes and draft a commit message."
disable-model-invocation: true
---
Wrap up the work done in this session. Identify the active REQ-ID/spec from the
conversation or the current `git diff`, then run your three stages.

Verify each package test-first and against its explicit human acceptance gate:
proposed semantic/ADR/pattern changes must have been accepted before
implementation, and accepted-pattern changes require architect review plus human
sign-off. Check CSS, React structural-test, Python governance/lint and
workflow/docs evidence separately. CSS verification covers
`primitives -> semantics -> components -> modules`, leftward-only dependencies,
one global import owner, and module-owner imports. Do not report a package
complete while any gate, check or acceptance requirement is unmet.
