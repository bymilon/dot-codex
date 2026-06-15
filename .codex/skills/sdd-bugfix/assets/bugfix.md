# {{TITLE}} Bugfix Requirements

Spec ID: `{{SPEC_ID}}`
Type: bugfix
Status: clarifying
Risk tier: R1
Owner: unassigned
Created: {{DATE}}

## Incident

Describe the observed failure, impact, frequency, and discovery path.

## Emergency Containment

For an active incident, record evidence-preserving, reversible containment and
the human authorization for any production action. Containment does not replace
root-cause analysis or the permanent fix.

## Current Behavior

State what the system does now with reproducible evidence.

## Expected Behavior

State the observable corrected behavior.

## Preserved Behavior

State invariants and adjacent behavior that must not change.

## Root Cause

State the verified cause. Mark hypotheses explicitly until evidence confirms them.

## Requirements

### REQ-001: Correct the failure

The system shall produce the expected behavior for the reproduced case.

Acceptance criteria:

- The pre-fix regression test fails for the documented reason.
- The same test passes after the fix.
- Preserved behavior remains covered.

## Regression Prevention

Define the durable automated check, monitoring signal, or process control.

## Approval Record

| Stage | Decision | Approver | Decided at | Evidence |
| --- | --- | --- | --- | --- |
| Requirements | pending | pending | pending | pending |
| Tasks | pending | pending | pending | pending |
