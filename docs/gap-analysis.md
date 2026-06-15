# Gap Analysis

This project combines strengths from current specification, agent, and secure-delivery systems while adding controls missing from any single source.

## Kiro

Kiro provides a strong three-phase specification model: requirements, design, and tasks. Its feature and bugfix guidance separates expected behavior, root cause, preserved behavior, and regression prevention. Steering and hooks make project context persistent.

Gap addressed here:

- Add explicit requirement-to-validation traceability.
- Add risk tiers and human authority boundaries.
- Add independent verifier and reviewer roles.
- Add release, provenance, and least-privilege controls.
- Make the artifacts portable across Codex CLI and IDE surfaces.

## Warp Oz And Common Skills

Warp demonstrates multi-harness orchestration, parallel specialist agents, and reusable skills. Common Skills adds product and technical specification workflows plus spec-to-implementation validation.

Gap addressed here:

- Assign one owner per writable boundary.
- Use explicit dependency graphs and worktree isolation.
- Keep a lead responsible for integration rather than relying on agent consensus.
- Standardize handoffs and requirement evidence.
- Prevent agents from approving their own high-risk changes.

## Codex

Codex supplies repository instructions through `AGENTS.md`, project configuration, skills, rules, hooks, subagents, worktrees, approvals, and sandboxing. Shared Team Config enables continuity between CLI and IDE.

Gap addressed here:

- Package those primitives into one end-to-end SDD lifecycle.
- Add canonical feature and bugfix artifact schemas.
- Enforce traceability with dependency-free validators and a stop hook.
- Define role-specific agents and human gates.
- Add a safe bootstrap path for existing repositories.

## Enterprise And Supply Chain Standards

NIST SSDF and its generative-AI profile emphasize governance, secure development practices, provenance, and risk response. NIST AI RMF's generative-AI profile emphasizes governed, measured, and managed risk. SLSA and OpenSSF Scorecard emphasize build integrity, pinned dependencies, review, branch protection, and least privilege.

Gap addressed here:

- Translate standards into repository controls instead of policy prose alone.
- Scale validation and approvals by blast radius and privilege.
- Keep release artifacts tied to reviewed source and evidence.
- Pin CI actions and minimize workflow permissions.

## Deliberate Non-Goals

- Replacing repository-native architecture, tests, CI, or deployment systems.
- Fully autonomous production deployment without human authority.
- A universal heavyweight document process for trivial changes.
- Treating multi-agent agreement as proof of correctness.
- Persisting raw prompts, secrets, customer data, or transient agent reasoning.

