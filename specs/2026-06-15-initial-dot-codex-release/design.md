# Initial dot-codex Release Design

Spec ID: `2026-06-15-initial-dot-codex-release`
Status: approved

## Architecture

The repository is a versioned control plane:

- `AGENTS.md` defines the complete working agreement.
- `.codex/` contains shared Codex configuration, roles, rules, hooks, skills, and tools.
- `specs/` contains governance and per-change traceability.
- `docs/` explains design decisions and source mappings.
- `scripts/bootstrap.py` installs managed files into another repository.
- `tests/` and CI enforce portable behavior.

## Requirement Mapping

| Requirement | Design element |
| --- | --- |
| REQ-001 | Root and project-template `AGENTS.md` |
| REQ-002 | Eight `.codex/skills/sdd-*` skill packages |
| REQ-003 | Config, custom agents, rules, session and stop hooks |
| REQ-004 | Templates, scaffolder, shared parser, spec validator |
| REQ-005 | Repository-state handoff and worktree guidance |
| REQ-006 | Risk tiers, human gates, separation of duties |
| REQ-007 | Refuse-overwrite bootstrap, unittest suite, repo validator |
| REQ-008 | OSS policy files, templates, Dependabot, pinned CI |

## Security And Operations

- Default agent execution uses workspace-write sandboxing and on-request approval.
- Destructive and force-push commands are forbidden or require explicit prompts.
- Hooks are local, dependency-free, and active only in trusted projects.
- CI uses a read-only token and commit-pinned actions.
- Installation refuses existing files unless the operator supplies `--force`.

## Alternatives

| Option | Decision | Reason |
| --- | --- | --- |
| Documentation-only playbook | Reject | Cannot enforce traceability or detect drift. |
| External orchestration service | Reject | Reduces portability and requires additional trust and operations. |
| Repository-native control plane | Accept | Works across IDE, CLI, sessions, and Git review. |

## Approval

| Stage | Decision | Approver | Decided at | Evidence |
| --- | --- | --- | --- | --- |
| Design | approved | bymilon | 2026-06-15 | Initial repository task and decision log |
