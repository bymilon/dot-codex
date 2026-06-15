---
name: sdd-orchestrate
description: Coordinate multiple coding agents or worktrees against an approved specification. Use when work can be parallelized, when specialist analysis is needed, or when a lead agent must allocate ownership, merge evidence, and preserve human approval boundaries.
---

# SDD Orchestrate

Parallelize independent work without parallelizing ambiguity.

## Preconditions

- Requirements and design are stable enough to assign.
- Tasks identify dependencies and `REQ-NNN` coverage.
- Human gates and risk tier are known.

## Workflow

1. Build a dependency graph and identify genuinely independent tasks.
2. Assign one owner per file or bounded subsystem. Use separate worktrees for overlapping write risk.
3. Give each agent the goal, spec path, task IDs, allowed files, constraints, validation command, and expected handoff.
4. Use specialist roles: spec analyst, implementer, verifier, reviewer.
5. Keep the lead agent responsible for integration, conflict resolution, global validation, and user communication.
6. Require each agent to return changed files, commands, results, assumptions, and blockers.
7. Reconcile all results against the spec; never merge conclusions by majority vote.
8. Preserve human approval for product intent, elevated access, risk acceptance, merge, deployment, and release.

## Guardrails

- Do not have multiple agents edit the same files concurrently.
- Do not delegate a blocking task and then wait idly; advance independent work.
- Do not let subagents spawn uncontrolled recursive teams.
- Use read-only agents for independent review when possible.

Read [team-topology.md](references/team-topology.md) for delegation packets and merge gates.

