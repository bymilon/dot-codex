---
name: sdd-bugfix
description: Diagnose and specify a production defect or behavioral regression before changing code. Use for bugs, incidents, flaky behavior, security defects, or any fix where current, expected, and preserved behavior must be separated and regression-tested.
---

# SDD Bugfix

Prove the failure and causal chain before implementing the narrowest correction.

## Workflow

1. Inspect current code, tests, logs, reports, and recent changes.
2. Scaffold with `python .codex/scripts/scaffold_spec.py bugfix "<name>"`.
3. Record current behavior, expected behavior, and behavior that must remain unchanged.
4. Build the smallest deterministic reproduction.
5. Separate hypotheses from verified root cause.
6. Define a regression test plan that will fail before the fix for the expected reason.
7. Design the narrow correction, blast radius, rollout, and rollback.
8. Record requirements, design, tasks, and attributable approvals.
9. Hand approved tasks to `$sdd-implement` and evidence execution to `$sdd-validate`.
10. Run `python .codex/scripts/validate_specs.py`.

## Emergency Containment

For an active production incident, preserve evidence first. A human may
authorize the smallest reversible containment before root cause is complete.
Record the action, owner, time, observed impact, rollback, and follow-up
deadline. Do not represent containment as the permanent fix.

## Guardrails

- Do not label a symptom as the root cause.
- Do not broaden scope through opportunistic refactoring.
- Do not weaken tests to make the fix pass.
- Preserve compatibility unless the approved spec explicitly changes it.
- Escalate security, privacy, data-loss, or production-impacting defects under the highest applicable risk tier.

Read [causal-debugging.md](references/causal-debugging.md) before resolving an uncertain diagnosis.
