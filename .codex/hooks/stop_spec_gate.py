#!/usr/bin/env python3
"""Continue a Codex turn when active spec traceability is invalid."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def block(reason: str) -> None:
    print(json.dumps({"decision": "block", "reason": reason}))


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        block("The SDD stop gate received invalid hook input.")
        return
    if payload.get("stop_hook_active"):
        print(json.dumps({"continue": True}))
        return

    try:
        root = Path(
            subprocess.check_output(
                ["git", "rev-parse", "--show-toplevel"],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
        )
    except (OSError, subprocess.CalledProcessError):
        block("Cannot resolve the Git repository for SDD validation.")
        return

    validator = root / ".codex" / "scripts" / "validate_specs.py"
    specs = root / "specs"
    if not validator.is_file():
        block("Required SDD validator is missing: .codex/scripts/validate_specs.py")
        return
    if not specs.is_dir():
        block("Required SDD specification directory is missing: specs/")
        return

    result = subprocess.run(
        [sys.executable, str(validator), "--root", str(root)],
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode == 0:
        print(json.dumps({"continue": True}))
        return

    detail = (result.stdout + result.stderr).strip()
    if len(detail) > 1200:
        detail = detail[:1200] + "\n..."
    block(
        "Specification traceability validation failed. "
        "Repair the spec artifacts or explain why the check cannot "
        f"pass before finishing.\n\n{detail}"
    )


if __name__ == "__main__":
    main()
