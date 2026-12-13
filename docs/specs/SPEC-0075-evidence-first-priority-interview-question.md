---
id: SPEC-0075
requirement: REQ-0084
adr: null
status: draft
date: 2026-12-13
---

# Evidence-first priority interview question (spec-lite)

## 1. Requirement

[REQ-0084](../requirements/LOG.md#req-0084). ADR: none.

- Update the existing `feature-priorities` skill rather than adding a new
  interview entry point or custom agent.
- Make one interview question elicit 2-3 recent, concrete prompt, tool, or
  workflow-change difficulties and observable evidence for each.
- In that same question, elicit measurable improvement criteria, including
  change time, files touched, duplicate provider calls, and architecture-test
  constraints where applicable.
- Keep the question diagnostic and neutral: it MUST request evidence and
  criteria without recommending, ranking, or proposing solutions.

## 2. Test Spec

Use focused offline text/frontmatter checks in
`tests/test_agent_configuration.py`. The checks verify the named interview
contract without evaluating model quality or requiring a service, dependency,
network access, or changed backlog.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| T-1.1 | Recent-situation request | The skill directs one interview question to request exactly 2-3 specific recent situations involving adding or changing a prompt, tool, or workflow | `.github/skills/feature-priorities/SKILL.md` |
| T-1.2 | Concrete evidence request | The question asks for concrete evidence of duplicated files or logic, unclear ownership, difficult tests, inconsistent errors, or inconsistent logging | `.github/skills/feature-priorities/SKILL.md` |
| T-1.3 | Measurable success criteria | The question requests measurable improvement criteria and explicitly includes time to add a workflow, number of files touched, duplicate provider calls, and architectural-test constraints | `.github/skills/feature-priorities/SKILL.md` |
| T-1.4 | Diagnostic-only boundary | The skill instructs the interviewer not to propose, recommend, or preselect solutions during this question; no solution is embedded in the question text | `.github/skills/feature-priorities/SKILL.md`, `tests/test_agent_configuration.py` |
| T-1.5 | Focused regression guard | Static tests pass for T-1.1 through T-1.4 and assert that this question remains in the existing skill contract | `tests/test_agent_configuration.py` |

## 3. Work Packages

### WP-1: Add the evidence and success-criteria interview question

- **Code-writer:** Python Developer
- **Files:** `.github/skills/feature-priorities/SKILL.md`;
  `tests/test_agent_configuration.py`.
- **Inputs:** The feature-priorities skill already exists and is the repository's
  evidence-based prioritisation interview entry point. Its current brief
  description identifies backlog review but contains no interview question.
  Apply accepted
  [PAT-ARCH-024](../patterns/architecture/PAT-ARCH-024-agent-configuration-layers.md):
  keep policy focused in the skill's existing role and add executable evidence
  in the existing configuration test module.
- **Outputs:** Extend the skill with one explicit interview question and nearby
  boundary instructions. The question requests 2-3 specific recent examples of
  difficulty when a prompt, tool, or workflow was added or changed; asks for
  concrete evidence across duplication, ownership, testing, errors, and logging;
  and requests measurable criteria for deciding that improvement worked, with
  all four named metric or constraint examples where relevant. The instructions
  require the interviewer to gather this information without proposing or
  recommending solutions in the question. Add focused static regression tests
  for that complete contract in the existing configuration test file.
- **Acceptance criteria:** T-1.1 through T-1.5 pass. The resulting question is
  usable in isolation, contains no normative solution recommendation, and does
  not replace the skill's evidence-first purpose with implementation advice.
  No other skill, role, backlog, requirement view, ADR, or pattern is changed.
- **Patterns used/created:** accepted PAT-ARCH-024 applied; none created.

## 4. Other Details (at most ten lines)

- **Risks:** A broad semantic test could enforce prose instead of the required contract; keep checks limited to named phrases and boundaries.
- **Rollback plan:** Restore only the skill and its focused configuration tests to their pre-change state.
- **Patterns applied/created:** PAT-ARCH-024 (accepted) applied; no pattern changes or new patterns.
- **Non-goals:** Recommending solutions, prioritising or implementing findings, changing the backlog, adding an interview framework, or modifying a custom-agent role.
