#!/usr/bin/env python3
"""Add concise Git and active-spec context at Codex session start."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

DATED_SPEC_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}-.+")


def git_root() -> Path:
    output = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"],
        text=True,
        stderr=subprocess.DEVNULL,
    )
    return Path(output.strip())


def git_branch(root: Path) -> str:
    try:
        return subprocess.check_output(
            ["git", "-C", str(root), "branch", "--show-current"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip() or "(detached)"
    except subprocess.CalledProcessError:
        return "(unknown)"


def active_specs(root: Path) -> list[str]:
    specs = root / "specs"
    if not specs.is_dir():
        return []

    active: list[str] = []
    for directory in sorted(specs.iterdir()):
        if not directory.is_dir() or not DATED_SPEC_PATTERN.fullmatch(directory.name):
            continue
        status = "unknown"
        for candidate in ("requirements.md", "bugfix.md"):
            path = directory / candidate
            if not path.is_file():
                continue
            for line in path.read_text(encoding="utf-8").splitlines()[:20]:
                if line.lower().startswith("status:"):
                    status = line.split(":", 1)[1].strip()
                    break
            break
        if status.lower() not in {"shipped", "cancelled", "superseded"}:
            active.append(f"{directory.name} [{status}]")
    return active


def main() -> None:
    try:
        root = git_root()
    except (OSError, subprocess.CalledProcessError):
        print(json.dumps({"continue": True}))
        return

    specs = active_specs(root)
    context = [
        f"SDD workspace: {root.name}",
        f"Git branch: {git_branch(root)}",
        "Active specs: " + (", ".join(specs) if specs else "none"),
        "Use approved specs for R2/R3 work; preserve human gates.",
    ]
    print(
        json.dumps(
            {
                "continue": True,
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": "\n".join(context),
                },
            }
        )
    )


if __name__ == "__main__":
    main()
