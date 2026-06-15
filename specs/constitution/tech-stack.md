# Technical Baseline

- Markdown for policy, skills, specifications, and documentation.
- TOML for Codex configuration and custom agents.
- JSON for lifecycle hooks.
- Python 3.11 or newer for dependency-free scaffolding, validation, and tests.
- Git and GitHub for versioning, review, CI, and OSS distribution.

Authoritative validation:

```text
python -m unittest discover -s tests -v
python .codex/scripts/validate_specs.py
python .codex/scripts/validate_repo.py
```

