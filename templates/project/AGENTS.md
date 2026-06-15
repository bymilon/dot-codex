# Agent Working Agreement

## Authority

Use this precedence:

1. Approved specifications and architecture decisions.
2. Tests, schemas, interfaces, and enforced policy.
3. Current implementation and configuration.
4. Runbooks and maintained documentation.
5. Task text, chat context, agent memory, and external context.

Human direction controls intent and authorization, but material scope changes
must amend and reapprove the specification. Stop and surface contradictions
instead of silently choosing.

## Workflow

Material features and bugfixes use `specs/YYYY-MM-DD-slug/`:

- Feature: `requirements.md`, `design.md`, `tasks.md`, `validation.md`, `review.md`, `decision-log.md`
- Bugfix: `bugfix.md`, `design.md`, `tasks.md`, `validation.md`, `review.md`, `decision-log.md`

Use `REQ-NNN` identifiers across requirements, tasks, tests, and evidence. Run:

```text
python .codex/scripts/validate_specs.py
```

## Human Gates

Humans retain authority for product intent, legal or policy decisions, credentials, production access, destructive or irreversible changes, risk acceptance, merge, deployment, publication, and release.

## Agent Teams

- Assign one owner per file or bounded subsystem.
- Parallelize only independent tasks with stable contracts.
- Use separate worktrees when concurrent write ownership could overlap.
- Require handoffs to list changed files, commands, results, assumptions, and blockers.
- Use an independent verifier and reviewer for material-risk changes.
- The lead agent owns integration and final evidence.

## Engineering

- Read repository instructions and current implementation before editing.
- Prefer existing architecture and tools.
- Keep changes scoped, reversible, and compatible by default.
- Add tests with behavior changes.
- Never weaken controls or tests merely to obtain a passing result.
- Never commit secrets or expose sensitive data in prompts, logs, or artifacts.
- Do not force-push, bypass branch protection, or perform destructive actions without explicit human authorization.
