# dot-codex

An open, repository-native operating system for spec-driven development with Codex agent teams.

`dot-codex` connects product intent, specifications, bounded agent execution, independent evidence, human approval, and release controls. The same checked-in configuration works in Codex CLI and IDE surfaces because the workflow lives with the code.

## What It Provides

- A production-oriented `AGENTS.md` working agreement.
- Eight composable SDD skills for initialization, features, bugfixes, implementation, validation, review, orchestration, and shipping.
- Project-scoped Codex configuration, custom agents, safety rules, and lifecycle hooks.
- Traceable feature and bugfix templates using `REQ-NNN` identifiers.
- Commit-bound validation and review records with attributable approvals.
- Dependency-free Python tools for scaffolding and validation.
- Human-in-the-loop risk gates, independent review, and release controls.
- A bootstrap command for adopting the system in another repository.

## Workflow

```text
intent
  -> requirements or bugfix
  -> design
  -> approved tasks
  -> bounded implementation
  -> independent validation
  -> review
  -> human-authorized ship
```

The workflow scales by risk. Documentation-only work can stay light. Shared interfaces, data, authentication, deployment, production access, and irreversible actions require progressively stronger approval and evidence.

## Quick Start

Requirements:

- Git
- Python 3.11 or newer
- A current Codex CLI or IDE integration

Clone and validate:

```bash
git clone git@github.com:bymilon/dot-codex.git
cd dot-codex
python -m unittest discover -s tests -v
python .codex/scripts/validate_repo.py
```

Install into an existing repository:

```bash
python scripts/bootstrap.py /path/to/repository --dry-run
python scripts/bootstrap.py /path/to/repository
```

The installer refuses to overwrite existing managed files unless `--force` is explicit. Review every imported policy against the target repository before trusting project hooks.

Create a feature spec:

```bash
python .codex/scripts/scaffold_spec.py feature "descriptive name"
python .codex/scripts/validate_specs.py
```

Create a bugfix spec:

```bash
python .codex/scripts/scaffold_spec.py bugfix "descriptive name"
```

Invoke skills directly in Codex with prompts such as:

```text
Use $sdd-spec to turn this request into an implementation-ready specification.
Use $sdd-orchestrate to assign the approved tasks to an agent team.
Use $sdd-validate to build independent evidence for every requirement.
```

## Repository Map

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | This repository's complete agent contract |
| `.codex/config.toml` | Shared Codex defaults |
| `.codex/skills/` | Progressive-disclosure SDD workflows |
| `.codex/agents/` | Specialist subagent roles |
| `.codex/hooks.json` | Session context and stop-time spec enforcement |
| `.codex/rules/` | Command safety policy |
| `.codex/scripts/` | Scaffolding and validators |
| `specs/` | Constitution and dogfooded change specifications |
| `docs/` | Architecture, controls, continuity, and research |

## Design Position

Specs are versioned coordination artifacts, not ceremonial documents. Agents may draft, implement, validate, and review, but they do not approve their own high-risk work or acquire authority over credentials, production, merge, deployment, publication, or risk acceptance.

See [Operating Model](docs/operating-model.md), [Gap Analysis](docs/gap-analysis.md), and [Sources](docs/sources.md).

## Status

The repository targets Codex capabilities documented on June 15, 2026. Hooks and team behavior must still be validated against the exact Codex version and organizational policy used by each adopter.

## License

[MIT](LICENSE)
