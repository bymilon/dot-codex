# Specification Instructions

- Use one dated directory per material feature or bugfix.
- Define requirements as `REQ-NNN` headings and reuse the identifiers in
  design rows, task records, tests, and validation rows.
- Use the canonical lifecycle in the root `AGENTS.md`.
- Record stage approvals with decision, human approver, date, and durable
  evidence.
- Keep observed facts separate from hypotheses and decisions.
- Bind validation and review to full Git commit SHAs.
- Do not mark a spec `reviewing`, `ready-to-ship`, or `shipped` while tasks or
  evidence remain pending.
- Run `python .codex/scripts/validate_specs.py` after changing specifications.

