# Security Policy

## Supported Versions

Security fixes are applied to the current default branch and the latest published release.

## Reporting

Do not open a public issue for a suspected vulnerability. Use GitHub private vulnerability reporting for `bymilon/dot-codex` when available, or contact the maintainer through the private channel listed on the GitHub profile.

Include:

- Affected commit or release.
- Impact and realistic attack path.
- Minimal reproduction.
- Suggested mitigation, if known.
- Whether any secret or sensitive data may have been exposed.

Do not access production systems, third-party data, or accounts you do not own while testing.

## Scope

Security-sensitive surfaces include bootstrap overwrite behavior, hooks, command rules, agent permissions, CI workflows, dependency provenance, and instructions that could cause destructive or privileged actions.

