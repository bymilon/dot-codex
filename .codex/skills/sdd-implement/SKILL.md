---
name: sdd-implement
description: Execute approved specification tasks with bounded scope and continuous evidence. Use when requirements and design are approved and the agent must implement one or more traceable tasks without drifting from the spec.
---

# SDD Implement

Implement approved tasks while preserving traceability and repository conventions.

## Preconditions

- The active feature or bugfix spec is identified.
- Requirements and design have the approvals required by the risk tier.
- The assigned task names its `REQ-NNN` coverage and file ownership.

## Workflow

1. Re-read the active requirement, design mapping, task, and relevant `AGENTS.md`.
2. Inspect current implementation and tests. Treat them as evidence, not as permission to contradict the approved spec.
3. State the smallest file set and validation command for the task.
4. Add or update tests with the production change.
5. Follow existing architecture and public contracts unless the spec explicitly changes them.
6. Run focused checks first, then the required broader suite.
7. Mark only completed tasks. Record evidence in `validation.md`.
8. Stop and escalate when implementation reveals a requirement conflict, unsafe migration, new external dependency, or materially larger blast radius.

## Completion Contract

- No unrelated refactors or formatting churn.
- No unrecorded requirement or design changes.
- Tests cover success, failure, and relevant boundaries.
- Documentation, telemetry, migration, and rollback changes are included when the design requires them.
- The working tree is ready for independent validation and review.

Read [execution-contract.md](references/execution-contract.md) when dividing tasks among agents.

