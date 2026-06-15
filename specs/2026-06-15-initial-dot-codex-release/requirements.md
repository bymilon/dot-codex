# Initial dot-codex Release Requirements

Spec ID: `2026-06-15-initial-dot-codex-release`
Type: feature
Status: implementing
Owner: bymilon
Created: 2026-06-15
Risk tier: R2

## Problem

Codex provides strong repository instructions, skills, hooks, rules, and subagents, but teams still need a coherent delivery workflow that connects product intent to bounded autonomous execution, independent evidence, and human release authority across IDE and CLI.

## Outcomes

- A repository can adopt a tested SDD control plane without third-party runtime dependencies.
- Agents can discover focused workflows and specialist roles from versioned project state.
- Humans can inspect and approve material decisions through traceable artifacts.
- The project can be released publicly with secure OSS defaults.

## Non-Goals

- Autonomous production deployment without human authorization.
- Replacing repository-native architecture, CI, or deployment tools.
- Supporting every coding-agent product in the initial release.

## Requirements

### REQ-001: Repository operating agreement

The distribution shall include a root agent agreement defining evidence precedence, SDD states, risk tiers, team ownership, and human authority.

### REQ-002: Reusable SDD skills

The distribution shall provide valid, progressively disclosed skills for initialization, feature specification, bugfix specification, implementation, validation, review, orchestration, and shipping.

### REQ-003: Codex team configuration

The distribution shall provide project-scoped Codex configuration, specialist agents, safety rules, and trusted lifecycle hooks that work from versioned repository state.

### REQ-004: Traceable specifications

The distribution shall scaffold feature and bugfix artifacts and validate requirement coverage across tasks and evidence using `REQ-NNN` identifiers.

### REQ-005: IDE and CLI continuity

The documentation shall define a handoff model that reconstructs work from repository state instead of hidden conversation context.

### REQ-006: Human and enterprise controls

The operating model shall preserve human authority for elevated access, irreversible actions, risk acceptance, merge, deployment, publication, and release, with controls scaled by risk.

### REQ-007: Safe adoption and verification

The distribution shall include a non-destructive bootstrap path, dependency-free validation, and automated tests.

### REQ-008: OSS release readiness

The repository shall include licensing, contribution, security, conduct, issue, pull-request, dependency, and pinned CI configuration suitable for public release.

## Constraints

- Python 3.11 or newer and the standard library only.
- ASCII source text unless an external format requires otherwise.
- Current official product documentation and standards-body sources.
- Project hooks execute only after repository trust and must not receive secrets.

## Approval

| Stage | Decision | Approver | Decided at | Evidence |
| --- | --- | --- | --- | --- |
| Requirements | approved | bymilon | 2026-06-15 | Initial repository task and decision log |
| Tasks | approved | bymilon | 2026-06-15 | Initial repository task and decision log |
