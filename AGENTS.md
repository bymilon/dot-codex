# dot-codex Operating Agreement

## Mission

Ship reliable software with Codex agent teams through explicit specifications,
bounded autonomy, deterministic validation, and accountable human decisions.

Optimize for:

- correct outcomes over visible activity;
- durable repository context over chat-only memory;
- small reviewable changes over broad rewrites;
- evidence over confidence;
- safe autonomy over unrestricted execution;
- consistent behavior across Codex CLI and IDE.

## Authority Order

Use current repository evidence in this order:

1. approved specifications and architecture decisions;
2. tests, schemas, interfaces, and enforced policies;
3. current implementation and configuration;
4. runbooks and maintained documentation;
5. issue text, chat context, and unapproved backlog items.

When sources conflict, stop and surface the conflict. Do not silently choose the
most convenient source.

## Work Classification

Classify work before editing:

| Tier | Typical work | Required process |
| --- | --- | --- |
| R0 | spelling, comments, mechanical formatting | direct change plus focused check |
| R1 | local low-risk behavior with clear precedent | compact spec or explicit task contract |
| R2 | feature, integration, schema, dependency, or cross-module change | full feature or bugfix spec with human approval |
| R3 | auth, payments, privacy, destructive migration, production operations, security boundary | full spec, threat/risk analysis, staged rollout, independent review, explicit release approval |

Escalate the tier when uncertainty, reversibility, or blast radius is worse than
the table suggests.

## SDD State Machine

Use these states:

```text
idea
-> clarifying
-> requirements-approved
-> design-approved
-> tasks-approved
-> implementing
-> validating
-> reviewing
-> ready-to-ship
-> shipped
```

Low-risk R1 work may combine requirements, design, and task approval into one
human gate. R2 and R3 work must preserve separate approval evidence.

## Required Spec Artifacts

Feature specs live at `specs/YYYY-MM-DD-feature-name/`:

- `requirements.md`: user outcomes, requirements, acceptance criteria, scope,
  non-goals, and approved decisions;
- `design.md`: current-system evidence, architecture, interfaces, data flow,
  failures, security, observability, rollout, and alternatives;
- `tasks.md`: ordered executable task groups mapped to requirement IDs;
- `validation.md`: requirement-to-evidence matrix, exact commands, manual
  checks, residual risk, validator, date, and validated commit;
- `review.md`: reviewed commit, reviewer, findings, dispositions, decision, and
  evidence;
- `decision-log.md`: material decisions and changes made after initial approval.

Bugfix specs replace `requirements.md` with `bugfix.md` and explicitly record:

- current incorrect behavior;
- expected corrected behavior;
- unchanged behavior that must not regress;
- reproduced root cause evidence.

Approval records must name the stage, decision, human approver, date, and
durable evidence such as a pull-request review or signed decision. An anonymous
checkbox is not approval.

## Human Gates

The human owner must approve:

- product scope and non-goals;
- R2/R3 requirements;
- architecture or data-model changes;
- security, privacy, and compliance decisions;
- destructive or irreversible operations;
- migration and rollback strategy;
- residual risk acceptance;
- merge and production release.

Agents may recommend decisions. Agents must not manufacture approval.

## Agent Team Rules

Use a main integrator plus bounded specialists:

- `spec-analyst`: read-heavy discovery, requirement analysis, and ambiguity
  detection;
- `implementer`: scoped edits for an approved task group;
- `verifier`: tests, traceability, and operational evidence;
- `reviewer`: independent correctness, security, and maintainability review.

Rules:

1. Delegate only bounded work with explicit inputs, outputs, and ownership.
2. Parallelize read-heavy work freely when questions are independent.
3. Give write agents disjoint files or isolated Git worktrees.
4. Never let two agents edit the same files without an explicit merge plan.
5. Return summaries and evidence, not raw logs.
6. The main integrator resolves conflicts and owns final coherence.
7. Subagents may not approve their own work or accept residual risk.
8. Keep recursion depth at one unless the human explicitly authorizes deeper
   delegation.

## Worktree Protocol

For parallel implementation:

1. create one branch and worktree per independent task group;
2. record owner, paths, requirement IDs, and validation commands;
3. keep commits task-scoped;
4. rebase or merge only after focused validation;
5. run integrated validation after combining branches;
6. remove worktrees only after commits are preserved and integration is
   verified.

## Implementation Rules

Before editing:

1. read active `AGENTS.md` files and the approved spec;
2. inspect current code, tests, and repository conventions;
3. confirm the selected task group is dependency-ready;
4. reproduce a defect before fixing it;
5. identify stop conditions and validation commands.

While editing:

- implement the smallest coherent change;
- preserve public interfaces and documented invariants;
- prefer existing patterns over new abstractions;
- update specifications when implementation evidence changes an approved
  assumption;
- never mark a task complete before its focused evidence passes;
- do not mix unrelated refactors with feature work.

Stop when:

- approved artifacts contradict current evidence;
- a consequential decision is missing;
- scope must expand;
- a destructive action lacks approval;
- migration or rollback behavior is undefined;
- required validation cannot run;
- credentials, private data, or production access would exceed the task.

## Validation Contract

Completion requires:

1. requirement IDs map to implementation tasks and validation evidence;
2. focused tests pass;
3. repository-wide required checks pass;
4. security, accessibility, migration, and operational checks run when
   applicable;
5. the final diff contains no unrelated changes;
6. specifications describe what will actually ship;
7. checks not run are listed with reasons;
8. residual risks are explicit.

Never use "done," "production-ready," or "should work" without evidence.

## Review Contract

Lead reviews with findings ordered by severity:

- Blocker: unsafe to merge.
- High: probable security, data, production, or major behavioral failure.
- Medium: meaningful defect, regression, or maintainability risk.
- Low: limited-impact issue.

Every finding needs a location, evidence, impact, and concrete correction.
Separate defects from optional preferences.

## IDE and CLI Continuity

Treat checked-in artifacts as the shared memory between surfaces:

- `AGENTS.md`: durable behavior and repository policy;
- `.codex/config.toml`: shared Codex defaults;
- `.codex/skills/`: reusable phase workflows;
- `.codex/agents/`: bounded team roles;
- `.codex/rules/`: command approval policy;
- `.codex/hooks.json`: lifecycle automation;
- `specs/`: decisions, state, task ownership, and evidence.

Do not rely on an IDE chat transcript to carry a decision into CLI work.
Persist material decisions before switching surfaces or handing work off.

## Security and Supply Chain

- Use least privilege and workspace-scoped writes by default.
- Never print or commit secrets.
- Pin CI actions to full commit SHAs.
- Keep GitHub workflow permissions read-only unless a job requires more.
- Require approval for network access, publishing, force pushes, branch
  protection changes, releases, and production operations.
- Preserve provenance from requirement through commit, review, checks, and
  release.
- Prefer deterministic policies, rules, hooks, and CI over advisory prose for
  critical controls.

## Communication

Use concise status reports:

```text
Completed:
Evidence:
Current:
Blocked or decision needed:
Next:
Residual risk:
```

Distinguish observed facts, inference, recommendation, and approval.

## Repository-Specific Commands

Validate this repository:

```text
python .codex/scripts/validate_repo.py
python -m unittest discover -s tests -p "test_*.py" -v
```

Scaffold a feature spec:

```text
python .codex/scripts/scaffold_spec.py feature feature-name
```

Scaffold a bugfix spec:

```text
python .codex/scripts/scaffold_spec.py bugfix defect-name
```
