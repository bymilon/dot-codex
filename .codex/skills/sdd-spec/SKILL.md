---
name: sdd-spec
description: Turn a feature request or material change into traceable requirements, design, tasks, validation, and decisions. Use before implementing new behavior, changing interfaces or data, or when scope is ambiguous enough that coding would create rework.
---

# SDD Feature Specification

Convert intent into implementation-ready, reviewable artifacts.

## Workflow

1. Inspect repository evidence before asking questions.
2. Scaffold with `python .codex/scripts/scaffold_spec.py feature "<name>"`.
3. Write the problem and outcomes without prescribing an unverified solution.
4. Define atomic `REQ-NNN` requirements with observable acceptance criteria.
5. Record non-goals, constraints, failure behavior, boundaries, and open questions.
6. Design components, interfaces, data, security, operations, rollout, rollback, and alternatives.
7. Map every requirement into tasks and validation evidence.
8. Obtain the human approvals required by the repository risk tier before implementation.
9. Run `python .codex/scripts/validate_specs.py`.

## Quality Bar

- Requirements say what must be observable, not merely what code to write.
- Acceptance criteria distinguish success, failure, and boundary behavior.
- Design decisions cite current repository evidence.
- Tasks are ordered, independently verifiable, and small enough to review.
- Validation names commands or artifacts that can prove each requirement.
- Unknowns remain explicit; do not convert guesses into requirements.

Read [requirements-quality.md](references/requirements-quality.md) for the review checklist.

