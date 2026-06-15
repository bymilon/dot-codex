# Contributing

## Before Opening A Change

1. Search existing issues and specifications.
2. Use a feature spec for new behavior or a bugfix spec for defects.
3. Keep changes bounded and explain the user or operational outcome.
4. Never include secrets, customer data, or proprietary material.

## Development

Requirements: Git and Python 3.11 or newer.

```bash
python -m unittest discover -s tests -v
python .codex/scripts/validate_specs.py
python .codex/scripts/validate_repo.py
```

New or changed skills must pass the Agent Skills validator documented in the skill-creator workflow and should be forward-tested with representative prompts.

## Pull Requests

- Link the specification or issue.
- Keep requirement IDs traceable through tasks and validation.
- Include exact commands and results.
- State residual risk, compatibility impact, and rollback behavior.
- Resolve review findings without rewriting history through force-push.

Maintainers may request a smaller scope or stronger evidence based on risk.

## Commit Messages

Use concise imperative messages with an optional conventional prefix:

```text
feat: add bounded orchestration handoff
fix: reject untraced requirement IDs
docs: clarify production approval boundary
```

