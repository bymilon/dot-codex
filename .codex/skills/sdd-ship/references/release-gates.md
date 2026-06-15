# Release Gates

Confirm:

- Target commit matches reviewed and validated content.
- Required CI, tests, builds, scans, and policy checks pass.
- Version, changelog, documentation, migrations, and support ownership are current.
- Dependencies and automation are pinned or otherwise provenance-controlled.
- Workflow permissions use least privilege.
- Artifacts are traceable to source and build.
- Rollout, monitoring, rollback, and recovery are actionable.
- Open findings and exceptions have authorized owners.
- A human explicitly authorizes merge, deployment, publication, or release.

Stop when evidence is stale, the diff changed after review, credentials are missing, or an irreversible action lacks explicit approval.

