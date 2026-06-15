# Engineering Principles

1. Repository evidence is authoritative; memory and agent prose are secondary.
2. Material changes start with traceable requirements and end with evidence.
3. Humans retain authority for intent, elevated access, risk acceptance, merge, deployment, and release.
4. Agents receive least privilege, bounded ownership, and explicit completion criteria.
5. Tests and validators encode stable policy; documentation explains judgment.
6. Changes remain small, reversible, observable, and compatible by default.
7. Independent validation and review scale with risk.

## Risk Tiers

| Tier | Typical scope | Minimum gate |
| --- | --- | --- |
| R0 | Docs or mechanical change | Repository checks |
| R1 | Bounded behavior change | Approved spec and review |
| R2 | Shared interface, dependency, data, auth, or deployment change | Human design approval and independent validation |
| R3 | Production access, destructive migration, secrets, regulated data, or irreversible action | Explicit authorized human approval at each critical action |

