---
name: sdd-ship
description: Prepare and execute a controlled merge or release from a completed specification. Use after validation and review when packaging, provenance, documentation, rollback, branch protection, or human release authorization must be checked.
---

# SDD Ship

Turn completed evidence into a controlled, reversible release.

## Preconditions

- All required tasks are complete.
- Every requirement has passing evidence or an explicitly approved exception.
- Independent review findings are resolved or accepted by the authorized human.

## Workflow

1. Run `python .codex/scripts/validate_specs.py --strict`.
2. Run repository-native full validation and release checks.
3. Confirm versioning, changelog, documentation, migration, observability, rollout, rollback, and support ownership.
4. Inspect dependency and workflow changes for provenance, pinned automation, and least-privilege permissions.
5. Confirm the target commit and clean release diff.
6. Obtain explicit human authorization for merge, deployment, publication, or release.
7. Restate the exact operation and target, then execute only that authorized operation. Never bypass branch protection or force-push.
8. Record released commit, artifacts, and outcome in `validation.md` and the decision log.

## Stop Conditions

- Evidence is stale or tied to another commit.
- Required checks are skipped or failing.
- Rollback is undefined for a material-risk release.
- Credentials, production access, or destructive migration approval is missing.
- Release content differs from reviewed content.

Read [release-gates.md](references/release-gates.md) for the full production checklist.
