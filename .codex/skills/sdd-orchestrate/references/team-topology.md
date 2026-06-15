# Team Topology

## Roles

- **Lead:** owns plan, integration, global validation, and human communication.
- **Spec analyst:** challenges requirements and design using read-only access.
- **Implementer:** owns a bounded task and file set.
- **Verifier:** independently executes the evidence matrix.
- **Reviewer:** searches for defects and requirement drift.

## Merge Gate

The lead confirms task ownership, clean handoffs, requirement traceability, combined test results, resolved findings, and required human approval. Agent agreement is not a substitute for evidence.

Use worktrees when concurrent agents need independent writable checkouts. Avoid concurrent edits to shared manifests, lockfiles, schemas, or central registries unless one integration owner controls them.

## Assignment Packet

```text
Goal:
Active spec:
Task IDs:
Requirement IDs:
Owner:
Worktree and branch:
Allowed paths:
Dependencies:
Constraints:
Validation commands:
Stop conditions:
Expected handoff:
```

## Handoff Record

```text
Task IDs:
Commit:
Changed files:
Commands and results:
Assumptions:
Blockers:
Conflicts or shared-file changes:
Next action:
```

## Conflict And Cancellation

- Stop an agent when ownership overlaps or the approved contract changes.
- Preserve committed work before removing a worktree.
- Give one integration owner authority to resolve shared-file conflicts.
- Revalidate the combined tree; do not inherit branch-local conclusions.
