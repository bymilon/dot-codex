# Initial dot-codex Release Tasks

Spec ID: `2026-06-15-initial-dot-codex-release`

- [x] T-001 [REQ-001] Define the repository and adoption working agreements.
- [x] T-002 [REQ-002] Build and validate eight progressive-disclosure SDD skills.
- [x] T-003 [REQ-003] Add shared config, specialist agents, rules, and lifecycle hooks.
- [x] T-004 [REQ-004] Add canonical templates, scaffolding, and traceability validation.
- [x] T-005 [REQ-005] Document IDE, CLI, agent, and worktree continuity.
- [x] T-006 [REQ-006] Map human gates and enterprise controls.
- [x] T-007 [REQ-007] Add safe bootstrap, tests, and distribution validation.
- [x] T-008 [REQ-008] Add OSS governance and pinned CI.
- [ ] T-009 [REQ-001] [REQ-002] [REQ-003] Run independent architecture and skill audits.
- [ ] T-010 [REQ-004] [REQ-006] [REQ-007] [REQ-008] Run independent security and release audits.
- [ ] T-011 [REQ-001] [REQ-002] [REQ-003] [REQ-004] [REQ-005] [REQ-006] [REQ-007] [REQ-008] Publish the reviewed commit and verify GitHub metadata.

## Assignment Record

| Task | Owner | Worktree or branch | Allowed paths | Dependencies | Validation |
| --- | --- | --- | --- | --- | --- |
| T-009 | independent skill and architecture reviewers | main, read-only | repository | T-001 through T-008 | findings with file and line evidence |
| T-010 | independent security reviewer | main, read-only | repository and GitHub settings | T-001 through T-008 | adversarial controls audit |
| T-011 | lead agent with human authorization | main | release metadata and GitHub settings | T-009 and T-010 | CI, remote settings, and public repository verification |
