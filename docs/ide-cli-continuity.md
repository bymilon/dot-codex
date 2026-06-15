# IDE And CLI Continuity

Continuity comes from versioned repository state, not from a long-lived chat.

## Shared State

Both IDE and CLI sessions should consume:

- Root and nested `AGENTS.md`.
- `.codex/config.toml`.
- `.codex/skills/`.
- `.codex/agents/`.
- `.codex/rules/`.
- `.codex/hooks.json`.
- Active specifications, tests, ADRs, schemas, and runbooks.

Restart sessions after changing instruction or configuration files so Codex reloads them.

## Handoff

Before switching surface or agent, record:

1. Active spec path and state.
2. Current task and requirement IDs.
3. Changed files.
4. Commands and results.
5. Assumptions, decisions, and blockers.
6. Next bounded action.

The receiving session re-reads repository state and verifies the handoff. It does not depend on hidden conversation context.

## Parallel Sessions

Use Git worktrees for concurrent writable tasks. Keep one integration owner for shared files. Run full validation after combining work, even when each branch passed focused checks.

## Trust

Project hooks and configuration execute only in trusted repositories. Review `.codex/` changes as code. Organization-managed Codex requirements may impose stricter approvals, sandboxing, tools, or feature settings and take precedence.

