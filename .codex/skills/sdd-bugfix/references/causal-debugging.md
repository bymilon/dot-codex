# Causal Debugging

Use this evidence sequence:

1. Observe and record the failure without interpretation.
2. Minimize a deterministic reproduction.
3. Identify the earliest incorrect state.
4. Generate competing hypotheses.
5. Run discriminating tests that can falsify each hypothesis.
6. Confirm the causal chain in code, data, configuration, or environment.
7. Write a regression test at the narrowest stable interface.
8. Correct the cause and test preserved behavior.

A fix that removes the symptom without explaining the causal chain remains provisional.

