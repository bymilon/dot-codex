---
name: sdd-validate
description: Produce independent evidence that an implementation satisfies every specified requirement. Use after implementation, before review or release, and whenever validation.md is incomplete or assertions are not backed by reproducible commands and artifacts.
---

# SDD Validate

Validate outcomes independently from the implementation narrative.

## Workflow

1. Read the active requirements or bugfix, design, tasks, and changed files.
2. Build a requirement-to-evidence matrix before running commands.
3. Run repository-native tests, static checks, builds, security checks, and targeted manual checks required by the risk tier.
4. Verify negative cases, boundaries, preserved behavior, compatibility, rollout, and rollback where applicable.
5. Produce exact commands, commit, environment assumptions, and results for `validation.md`. If operating read-only, return the evidence packet for the lead to persist unchanged.
6. Mark failures as failures. Do not reinterpret requirements to make evidence pass.
7. Run `python .codex/scripts/validate_specs.py --strict` only when the spec is ready or shipped.

## Evidence Rules

- Prefer deterministic automated evidence.
- Distinguish `pass`, `fail`, `not run`, and `not applicable`.
- A test name alone is not evidence; record the command and result.
- Every `REQ-NNN` needs direct evidence or an explicit accepted exception.
- Validation by the implementing agent is useful but does not replace independent review for R2 or R3 work.

Read [evidence-standard.md](references/evidence-standard.md) for evidence strength and sign-off rules.
