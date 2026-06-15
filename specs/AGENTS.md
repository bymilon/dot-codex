# Specification Instructions

- Use one dated directory per material feature or bugfix.
- Define requirements as `REQ-NNN` and reuse the identifiers in design, tasks, tests, and validation.
- Keep observed facts separate from hypotheses and decisions.
- Record approval and exceptions in the relevant artifact and decision log.
- Bind validation and review to full Git commit SHAs.
- Do not mark a spec `reviewing`, `ready-to-ship`, or `shipped` while tasks or
  evidence remain pending.
- Run `python .codex/scripts/validate_specs.py` after changing specifications.
