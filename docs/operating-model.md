# Operating Model

## Control Loop

`dot-codex` treats software delivery as a closed evidence loop:

1. **Intent:** A human states the outcome, constraints, and authority boundary.
2. **Specification:** Requirements or bugfix behavior becomes observable and traceable.
3. **Design:** Architecture, interfaces, data, risk, rollout, and rollback are decided.
4. **Plan:** Tasks map to requirements and identify dependencies and ownership.
5. **Execution:** Agents implement bounded tasks against current repository evidence.
6. **Validation:** A verifier maps each requirement to reproducible evidence.
7. **Review:** An independent reviewer searches for defects, drift, and missing controls.
8. **Ship:** A human authorizes merge, deployment, publication, or release.
9. **Learn:** Validated decisions update code, tests, specs, ADRs, and runbooks.

## Specification State

```text
idea -> clarifying -> requirements-approved -> design-approved
     -> tasks-approved -> implementing -> validating -> reviewing
     -> ready-to-ship -> shipped
```

Moving backward is allowed when evidence invalidates an assumption.
`reviewing`, `ready-to-ship`, and `shipped` require complete tasks and
non-pending validation. Approval records include the stage, decision, human
approver, date, and durable evidence.

## Risk Tiers

| Tier | Examples | Required control |
| --- | --- | --- |
| R0 | Documentation, comments, deterministic formatting | Repository checks |
| R1 | Bounded behavior with local blast radius | Approved spec, tests, review |
| R2 | Shared API, schema, dependency, auth, deployment, persistent data | Human design approval, independent validation and review |
| R3 | Secrets, production access, destructive migration, regulated data, irreversible action | Explicit authorized human approval at every critical action |

Use the highest tier triggered by privilege, data sensitivity, reversibility, external contracts, or blast radius.

## Agent Team Contract

The lead agent owns decomposition, integration, global evidence, and communication. Specialist agents receive bounded packets:

- Goal and active specification.
- Assigned task and requirement IDs.
- Allowed files or subsystem.
- Constraints and repository instructions.
- Validation command.
- Stop conditions.
- Required handoff.

Parallel work needs independent ownership. Worktrees isolate writable tasks. Shared schemas, manifests, lockfiles, and registries retain one integration owner.

## Evidence Contract

Every `REQ-NNN` maps to:

- A design element.
- One or more implementation tasks.
- A test, command, review, or artifact.
- A recorded result tied to a commit.

Agent confidence is not evidence. Reproducible checks outrank prose.

## Human Authority

Agents can prepare decisions and execute authorized work. Humans retain:

- Product and domain intent.
- Legal, policy, and ethical interpretation.
- Credential and production access.
- Destructive or irreversible operations.
- Risk and exception acceptance.
- Merge, deployment, publication, and release authorization.
