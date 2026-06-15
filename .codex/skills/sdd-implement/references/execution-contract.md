# Execution Contract

Every delegated implementation packet should contain:

- Goal and active specification path.
- Task IDs and covered `REQ-NNN` IDs.
- Allowed files or subsystem ownership.
- Repository instructions and constraints.
- Expected tests and validation command.
- Explicit stop conditions.
- Handoff format: changed files, commands, results, assumptions, and blockers.

Parallelize only tasks with independent ownership and stable contracts. The lead agent integrates and validates the whole change.

