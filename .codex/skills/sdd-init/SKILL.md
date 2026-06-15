---
name: sdd-init
description: Establish or repair a repository's spec-driven development operating system. Use when adopting dot-codex, creating project constitutions, defining risk tiers and human gates, or aligning AGENTS.md, specs, validation, and agent roles before feature work begins.
---

# SDD Initialize

Create a repository-specific control plane without overwriting established project truth.

## Workflow

1. Read root and nested `AGENTS.md`, repository docs, build manifests, CI, and current specs.
2. Identify authoritative commands, architecture boundaries, ownership, deployment model, and regulated or high-risk surfaces.
3. Create or update `specs/constitution/` using the assets in this skill.
4. Reconcile the root `AGENTS.md` with actual repository behavior. Preserve stricter existing rules.
5. Define risk tiers and explicit human approval points. Never grant agents authority to approve their own high-risk work.
6. Run repository-native checks and `.codex/scripts/validate_specs.py`.
7. Report unresolved governance gaps as concrete decisions, not generic advice.

## Required Outputs

- `specs/constitution/mission.md`
- `specs/constitution/principles.md`
- `specs/constitution/tech-stack.md`
- `specs/constitution/roadmap.md`
- A root `AGENTS.md` that points to authoritative commands and controls

## Guardrails

- Current code, tests, schemas, ADRs, and runbooks override templates.
- Ask for human decisions on product intent, risk acceptance, irreversible changes, credentials, production access, and release.
- Keep policy executable where possible: tests, validators, rules, hooks, CI, and protected branches.
- Do not copy secrets, organization identifiers, or environment-specific credentials into templates.

Read [constitution-guidance.md](references/constitution-guidance.md) when risk tiers or project principles are unclear.

