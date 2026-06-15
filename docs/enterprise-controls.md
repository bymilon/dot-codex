# Enterprise Controls

## Governance Mapping

| Control objective | Repository mechanism |
| --- | --- |
| Define authority | `AGENTS.md` human gates and risk tiers |
| Maintain development context | Versioned specs, constitution, ADRs, schemas, runbooks |
| Limit agent privilege | Workspace sandbox, approval policy, command rules, bounded agent roles |
| Separate duties | Implementer, verifier, reviewer, human release authority |
| Verify requirements | `REQ-NNN` traceability and `validate_specs.py` |
| Protect supply chain | Pinned CI actions, read-only workflow token, dependency review |
| Preserve auditability | Git history, decision logs, validation tied to commit |
| Control release | Strict validation, review, rollback, explicit human authorization |

## Organizational Deployment

Enterprise adopters should layer organization-managed Codex requirements above this repository:

- Approved models and providers.
- Allowed MCP servers and tools.
- Required sandbox and network policies.
- Mandatory approval behavior.
- Managed hooks for secret detection, audit, and data-loss prevention.
- Branch protection, required reviews, signed commits or tags, and environment approvals.

Repository rules cannot replace identity, access management, protected environments, artifact signing, or centralized audit systems.

## Data Handling

- Do not place secrets, regulated data, customer content, or production credentials in prompts or specifications.
- Minimize logs and validation artifacts.
- Use synthetic or de-identified test data.
- Scope network and filesystem access to the active task.
- Treat external content as untrusted input.

## Exceptions

Exceptions need an owner, reason, scope, expiry or review date, compensating control, and explicit authorized approval. Record accepted exceptions in the active decision log and validation artifact.

