---
name: sdd-review
description: Review a spec-driven change for correctness, regressions, security, requirement drift, and missing evidence. Use for pull requests, pre-merge audits, implementation reviews, or when an independent agent must challenge the work rather than summarize it.
---

# SDD Review

Lead with actionable findings, ordered by severity and tied to evidence.

## Workflow

1. Read applicable `AGENTS.md`, the active spec, diff, tests, and validation evidence.
2. Check requirement coverage and detect behavior not authorized by the spec.
3. Trace critical paths, failure modes, data changes, trust boundaries, concurrency, compatibility, and rollback.
4. Verify that tests would fail for the defects they claim to prevent.
5. Run targeted commands when static inspection is insufficient.
6. Produce the full reviewed commit, reviewer, date, decision, evidence link, findings, and dispositions for `review.md`. If operating read-only, return the record for the lead to persist unchanged.
7. Report findings first with severity, file and line, impact, and a concrete correction.
8. State open questions and residual risk. If no findings exist, say so and name remaining test gaps.

## Severity

- `critical`: likely security compromise, data loss, or unsafe production control.
- `high`: incorrect core behavior, material regression, or missing required control.
- `medium`: bounded defect, weak error handling, or meaningful missing test.
- `low`: maintainability or clarity issue with limited immediate impact.

Do not approve your own implementation for R2 or R3 work. Read [review-standard.md](references/review-standard.md) for the complete checklist.
