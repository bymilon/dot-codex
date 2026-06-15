# Constitution Guidance

Build the constitution from repository facts, not aspiration alone.

## Evidence Order

1. Executable tests, schemas, and policy.
2. Build manifests, CI, deployment configuration, and runbooks.
3. ADRs and maintained architecture documentation.
4. Current implementation.
5. Issue history and agent memory as supporting context.

## Human Authority

Reserve human decisions for product intent, legal or policy interpretation, credentials, production access, destructive changes, risk acceptance, merge, deployment, and release. Automate repeatable checks around those decisions.

## Risk Selection

Choose the highest tier triggered by data sensitivity, privilege, reversibility, blast radius, external contract impact, or operational criticality. Lower implementation complexity does not lower governance risk.

