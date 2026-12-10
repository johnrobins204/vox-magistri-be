---
id: SPEC-0048
requirement: REQ-0061
adr: ADR-0040
status: draft
date: 2026-12-09
---

# Phased agentic-configuration improvements

## 1. Requirement

[REQ-0061](../requirements/LOG.md#req-0061). ADR:
[ADR-0040](../adr/0040-phased-agentic-configuration-improvements.md), accepted.

- Land P0 verification corrections, then P1 ownership/drift cleanup, then P2
  scoped frontend guidance; keep each edit independently revertible.
- Use `.github/copilot-instructions.md` as the sole repository-wide policy owner
  and links/scoped rules elsewhere, without changing application architecture.
- Narrow custom-role capabilities only where the role contract supplies a concrete
  boundary; a Markdown warning is not a security control.
- P3/P4 MUST stay lightweight: no production credentials, network policy, service,
  dependency, or speculative platform; defer backend scope and further controls
  unless a named trigger is observed.
- Apply PAT-ARCH-024 as accepted design guidance; amend it only through the repository acceptance and ADR process.

## 2. Test Spec

Configuration checks are offline Python text/frontmatter checks in
`tests/test_agent_configuration.py`; executable commands are checked by running
the named script/package command. Static checks MUST target named invariants and
MUST NOT become broad prose or model-quality tests.

### WP-1

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-1.1 | Full local gate execution | `scripts/gate.sh` runs Python test/lint/format checks and the existing frontend test and build checks, stopping at the first failure | `tests/test_agent_configuration.py` plus `scripts/gate.sh` |
| T-1.2 | Partial Python gate invocation | Supplying pytest arguments still runs only the selected pytest scope, as today | `tests/test_agent_configuration.py` |
| T-1.3 | CI parity | CI installs both stacks once and runs the same product scopes as the full local gate | `tests/test_agent_configuration.py`, `.github/workflows/ci.yml` |
| T-1.4 | Frontend package scripts | `lint` is absent or a real check; no success-printing placeholder remains, while `test` remains Vitest | `tests/test_agent_configuration.py`, `frontend/package.json` |

### WP-2

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-2.1 | Canonical policy ownership | The canonical instruction file owns repository workflow policy; `AGENTS.md` and affected role/scope files link or provide role-local directions instead of restating it | `tests/test_agent_configuration.py`, `tests/test_backlog_schema.py` |
| T-2.2 | Role descriptions and model pins | Every custom-agent frontmatter describes one distinct role and has no model pin | `tests/test_agent_configuration.py` |
| T-2.3 | Command accuracy | Retained commands match the actual gate/package/verification interfaces and duplicated stale command lists are absent | `tests/test_agent_configuration.py`, `tests/test_backlog_schema.py` |

### WP-3

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-3.1 | Frontend scope declaration | A single scoped instruction targets `frontend/**` and covers stable React/TypeScript, test and build conventions without copying repository-wide policy | `tests/test_agent_configuration.py` |
| T-3.2 | Existing executable evidence | The scope points to installed Vitest/build commands and does not invent a linter or dependency | `tests/test_agent_configuration.py`, `.github/instructions/frontend.instructions.md` |
| T-3.3 | Conditional backend scope | No backend scoped instruction is added unless root guidance demonstrates the trigger; this package does not create one | `tests/test_agent_configuration.py` |

### WP-4

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-4.1 | Read-only reviewer boundary | `code-reviewer` exposes only read/search capabilities and remains unable to edit or execute | `tests/test_agent_configuration.py` |
| T-4.2 | Writer/operator boundaries | Each remaining role retains only capabilities justified by its output contract and explicit file or repository actions | `tests/test_agent_configuration.py`, `.github/agents/*.agent.md` |
| T-4.3 | Security non-claims | Instructions describe tool allowlists as advisory configuration only and contain no production credential, network or supply-chain control claim | `tests/test_agent_configuration.py` |

### WP-5

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-5.1 | Golden task count and coverage | The trial contains 8–15 concrete, repository-native tasks spanning backend, frontend, specs/ADRs and review | `tests/test_agent_configuration.py`, `docs/evaluations/agent-configuration/README.md` |
| T-5.2 | Attribution and isolation | Each run records baseline/candidate, fresh worktree/copy, one changed configuration variable and objective checks | `tests/test_agent_configuration.py`, `docs/evaluations/agent-configuration/README.md` |
| T-5.3 | Lightweight evidence record | A checked-in text result template captures success, corrections, gate/Vitest/build evidence and reviewer notes without adding a service, database or dependency | `tests/test_agent_configuration.py`, `docs/evaluations/agent-configuration/RESULT.template.md` |

## 3. Work Packages

### WP-1: Make the gate and CI verify the same product scopes

- **Code-writer:** Python Developer
- **Files:** `scripts/gate.sh`, `frontend/package.json`,
  `.github/workflows/ci.yml`, `.github/copilot-instructions.md`, `AGENTS.md`,
  `tests/test_agent_configuration.py` (new), and
  `.github/instructions/tests.instructions.md`.
- **Inputs:** Python dependencies and pytest/ruff/black are installed by the
  current environment; `frontend/package.json` already exposes `test` (`vitest
  run`) and `build`; `frontend/package-lock.json` exists. Focused
  `scripts/gate.sh <pytest-args>` behavior must remain unchanged.
- **Outputs:** The full gate adds one frontend install-preserving/test/build path
  and CI runs the same Python and frontend scopes. Remove the no-op `lint`
  command rather than add a new linter. Update only the verification statements
  in the named guidance files and add focused static checks for command parity.
- **Acceptance criteria:** T-1.1–T-1.4 pass. Full-gate failure exits nonzero at
  the failing step; focused pytest mode does not install or run frontend checks.
  Python path lists (`app tests scripts`) and frontend commands are consistent in
  script, CI and named guidance. No dependency is added.
- **Patterns used/created:** PAT-ARCH-024 applied as accepted; none created.

### WP-2: Consolidate repository-wide instructions

- **Code-writer:** Python Developer
- **Files:** `.github/copilot-instructions.md`, `AGENTS.md`,
  `.github/agents/coworking.agent.md`, `.github/agents/spec-writer.agent.md`,
  `.github/agents/session-cleanup.agent.md`,
  `.github/agents/senior-architect.agent.md`,
  `.github/agents/code-reviewer.agent.md`,
  `.github/agents/python-developer.agent.md`,
  `.github/agents/react-developer.agent.md`,
  `.github/agents/css-developer.agent.md`,
  `.github/instructions/tests.instructions.md`,
  `tests/test_backlog_schema.py`, `tests/test_agent_configuration.py`.
- **Inputs:** Canonical backlog and spec-slicing commands are already executable;
  the existing test schema currently expects repeated backlog prose in several
  agent files. Preserve each role's unique approach/output responsibilities.
- **Outputs:** Keep normative repository workflow, pattern consultation, small-edit,
  verification and generated-file ownership in the canonical instruction file.
  Replace duplicated procedural blocks in the other listed files with compact
  links plus role-local directions. Remove stale/misleading command lists and
  all `model:` frontmatter pins from every `.github/agents/*.agent.md` file;
  update static tests to enforce ownership rather than copied wording.
- **Acceptance criteria:** T-2.1–T-2.3 pass. Every affected file remains usable
  in isolation through an explicit canonical link and retains its distinct role
  contract. No agent role, command, or acceptance obligation disappears solely
  through deduplication, and no accepted pattern, ADR or requirement aggregate is
  edited.
- **Patterns used/created:** PAT-ARCH-024 applied as accepted; PAT-CODE-001 not
  applicable because this package changes only tooling/configuration text.

### WP-3: Add narrowly scoped frontend agent guidance

- **Code-writer:** Python Developer
- **Files:** `.github/instructions/frontend.instructions.md` (new),
  `.github/copilot-instructions.md`, `frontend/package.json`,
  `tests/test_agent_configuration.py`.
- **Inputs:** Frontend uses TypeScript, React, Vitest and Vite; tests reside under
  `frontend/src`; existing React/CSS role files describe behavior/styling
  boundaries. The canonical file owns repo-wide workflow; the package interface
  already provides `npm test` and `npm run build`.
- **Outputs:** Add one scoped file with `applyTo: "frontend/**"` containing only
  stable frontend-local rules for nearby-pattern reuse, typed client alignment,
  minimal dependencies, focused Vitest evidence and the existing build command.
  Link it from the canonical file; do not add an ESLint/tooling prescription or
  backend scope.
- **Acceptance criteria:** T-3.1–T-3.3 pass. The scoped file is unique, avoids
  duplicated backlog/spec workflow prose, and does not broaden into a backend
  convention file or frontend redesign. Package scripts remain unchanged.
- **Patterns used/created:** PAT-ARCH-024 applied as accepted; none created.

### WP-4: Align custom-agent tools with role contracts

- **Code-writer:** Python Developer
- **Files:** `.github/agents/code-reviewer.agent.md`,
  `.github/agents/senior-architect.agent.md`,
  `.github/agents/spec-writer.agent.md`,
  `.github/agents/python-developer.agent.md`,
  `.github/agents/react-developer.agent.md`,
  `.github/agents/css-developer.agent.md`,
  `.github/agents/session-cleanup.agent.md`,
  `.github/agents/coworking.agent.md`,
  `.github/copilot-instructions.md`, `tests/test_agent_configuration.py`.
- **Inputs:** Frontmatter tool names supported by the repository's agent format
  are the current `read`, `search`, `edit`, `execute`, `agent` and `todo` values.
  Each role body names its allowed mutations and commands; this package changes
  configuration only, not platform enforcement.
- **Outputs:** Remove reviewer `execute`; retain `read`/`search` so review is
  non-mutating and command execution is handed to an implementing role. Retain
  edit/execute/agent/todo only on roles whose stated contract requires that
  operation; revise role text where a capability is no longer present. Add one
  concise canonical boundary note that actual security comes from the host's
  tool enforcement.
- **Acceptance criteria:** T-4.1–T-4.3 pass. No role gains a capability. The
  architect/spec/reviewer cannot run arbitrary commands unless their existing
  body already requires it and the package explicitly justifies the retained
  capability. No credentials, network allowlists, filesystem sandbox or
  supply-chain policy is introduced.
- **Patterns used/created:** PAT-ARCH-024 applied as accepted; none created.

### WP-5: Define a lightweight configuration evaluation trial

- **Code-writer:** Python Developer
- **Files:** `docs/evaluations/agent-configuration/README.md` (new),
  `docs/evaluations/agent-configuration/RESULT.template.md` (new),
  `tests/test_agent_configuration.py`, `.github/copilot-instructions.md`.
- **Inputs:** Current pytest, `scripts/gate.sh`, Vitest, frontend build, spec
  slicing and git worktrees/copies are available. The trial is documentation
  plus existing commands, not an automated benchmark service.
- **Outputs:** Define 8–15 concrete, reviewable tasks and a minimal result form.
  Require a fresh worktree/copy per side, record the exact configuration delta,
  change one variable at a time, capture command evidence, subjective corrections
  and reviewer findings, and stop/revise when a task requires unsupported tooling.
  Tasks must cover a small backend fix, frontend fix, spec slice, ADR/spec review,
  repository guidance question and final verification.
- **Acceptance criteria:** T-5.1–T-5.3 pass. The suite has a stable task id and
  pass criterion for every task, no score depends on hidden external data, and
  no production storage/dependency is added. Results may be recorded locally as
  Markdown; the package does not claim a completed comparison until it is run.
- **Patterns used/created:** PAT-ARCH-024 applied as accepted; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Text-only tests can overfit wording, and role tool removal may conflict with harness features; keep checks capability-based and named.
- **Rollback plan:** Revert the selected package commit/file set independently; restore the prior command or frontmatter before trying another trial.
- **Patterns applied/created:** accepted PAT-ARCH-024 applied; PAT-SPEC-001's narrow, executable-regression approach informs the tests. No pattern created.
- **Non-goals:** Production auth/credentials, network or supply-chain policy, platform sandboxing, new benchmark services/dependencies, application behavior changes, speculative abstractions, and an untriggered backend scope.
