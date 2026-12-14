---
name: new-req
description: "Start the coworking flow for a new requirement: restate, backlog, architecture review, spec."
disable-model-invocation: true
---
Requirement: ${input:requirement:Describe the need or desired outcome}

Use the Coworking Orchestrator. Require the Spec Writer to make each package
self-contained and test-first, with one human acceptance gate for proposed
semantic/ADR/pattern changes before implementation. Split ownership into CSS,
React structural-test, Python governance/lint, and workflow/docs packages. CSS
must preserve `primitives -> semantics -> components -> modules`, leftward-only
dependencies, one global import owner, and module-owner imports. Changing an
accepted pattern requires architect review plus human sign-off.
