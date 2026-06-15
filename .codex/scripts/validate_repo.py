#!/usr/bin/env python3
"""Validate the dot-codex distribution without third-party dependencies."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

from spec_model import discover_specs, validate_spec

REQUIRED_PATHS = (
    "AGENTS.md",
    "README.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    ".codex/config.toml",
    ".codex/hooks.json",
    ".codex/rules/safety.rules",
    ".codex/scripts/scaffold_spec.py",
    ".codex/scripts/validate_specs.py",
)
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
ACTION_USE = re.compile(r"^\s*uses:\s*([^@\s]+)@([^\s#]+)", re.MULTILINE)
COMMIT_SHA = re.compile(r"^[0-9a-f]{40}$")


def error(message: str, errors: list[str]) -> None:
    errors.append(message)


def validate_skill(skill_dir: Path, errors: list[str]) -> None:
    skill_file = skill_dir / "SKILL.md"
    agent_file = skill_dir / "agents" / "openai.yaml"
    if not skill_file.is_file():
        error(f"{skill_file}: missing", errors)
        return
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        error(f"{skill_file}: invalid frontmatter", errors)
    if f"name: {skill_dir.name}\n" not in text:
        error(f"{skill_file}: name must match directory", errors)
    if "\ndescription:" not in text:
        error(f"{skill_file}: description is missing", errors)
    if "TODO" in text or "[TODO" in text:
        error(f"{skill_file}: unresolved TODO", errors)
    if not agent_file.is_file():
        error(f"{agent_file}: missing", errors)
    else:
        agent_text = agent_file.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:"):
            if key not in agent_text:
                error(f"{agent_file}: missing {key}", errors)
        if (
            skill_dir.name == "sdd-ship"
            and "allow_implicit_invocation: false" not in agent_text
        ):
            error(f"{agent_file}: shipping must require explicit invocation", errors)


def validate_markdown_links(root: Path, errors: list[str]) -> None:
    for markdown in sorted(root.rglob("*.md")):
        if ".git" in markdown.parts:
            continue
        text = markdown.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_text = unquote(target.split("#", 1)[0])
            if path_text and not (markdown.parent / path_text).resolve().exists():
                error(
                    f"{markdown.relative_to(root)}: broken local link {raw_target}",
                    errors,
                )


def validate_workflows(root: Path, errors: list[str]) -> None:
    workflows = sorted((root / ".github" / "workflows").glob("*.yml"))
    workflows.extend(sorted((root / ".github" / "workflows").glob("*.yaml")))
    for workflow in workflows:
        text = workflow.read_text(encoding="utf-8")
        for action, reference in ACTION_USE.findall(text):
            if not action.startswith("./") and not COMMIT_SHA.fullmatch(reference):
                error(
                    f"{workflow.relative_to(root)}: {action} is not pinned to a commit SHA",
                    errors,
                )
        if "permissions:\n  contents: read\n" not in text:
            error(
                f"{workflow.relative_to(root)}: expected read-only contents permission",
                errors,
            )
        if re.search(r"^\s{4,}permissions:\s*$", text, re.MULTILINE):
            error(
                f"{workflow.relative_to(root)}: job-level permission overrides are not allowed",
                errors,
            )
        if re.search(r"^\s*(?:contents:\s*write|write-all)\s*$", text, re.MULTILINE):
            error(
                f"{workflow.relative_to(root)}: write permissions are not allowed",
                errors,
            )


def validate_agents(root: Path, errors: list[str]) -> None:
    for agent in sorted((root / ".codex" / "agents").glob("*.toml")):
        try:
            data = tomllib.loads(agent.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError) as exc:
            error(f"{agent.relative_to(root)}: {exc}", errors)
            continue
        for field in ("name", "description", "developer_instructions"):
            if not data.get(field):
                error(f"{agent.relative_to(root)}: missing {field}", errors)
        if agent.stem in {"spec-analyst", "verifier", "reviewer"}:
            if data.get("sandbox_mode") != "read-only":
                error(
                    f"{agent.relative_to(root)}: independent analysis roles must be read-only",
                    errors,
                )


def validate_hooks(root: Path, errors: list[str]) -> None:
    path = root / ".codex" / "hooks.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return
    hooks = data.get("hooks")
    if not isinstance(hooks, dict):
        error(".codex/hooks.json: hooks must be an object", errors)
        return
    expected = {
        "SessionStart": "session_context.py",
        "Stop": "stop_spec_gate.py",
    }
    for event, script in expected.items():
        groups = hooks.get(event)
        if not isinstance(groups, list) or not groups:
            error(f".codex/hooks.json: missing {event} hook", errors)
            continue
        commands = [
            hook
            for group in groups
            if isinstance(group, dict)
            for hook in group.get("hooks", [])
            if isinstance(hook, dict)
        ]
        if not any(
            hook.get("type") == "command" and script in str(hook.get("command", ""))
            for hook in commands
        ):
            error(f".codex/hooks.json: {event} does not run {script}", errors)


def validate_execpolicy(root: Path, errors: list[str]) -> None:
    codex = shutil.which("codex")
    if codex is None:
        return
    rules = root / ".codex" / "rules" / "safety.rules"
    cases = (
        (("git", "reset", "--hard"), "forbidden"),
        (("git", "-C", "repo", "reset", "--hard"), "forbidden"),
        (("git", "-C", "repo", "push", "origin", "main"), "forbidden"),
        (("powershell", "-Command", "git reset --hard"), "prompt"),
        (("pwsh", "-c", "Remove-Item -Recurse -Force ."), "prompt"),
        (("rm", "-rf", "directory"), "prompt"),
    )
    for command, expected in cases:
        result = subprocess.run(
            [
                codex,
                "execpolicy",
                "check",
                "--rules",
                str(rules),
                "--",
                *command,
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        try:
            decision = json.loads(result.stdout).get("decision")
        except json.JSONDecodeError:
            decision = None
        if result.returncode != 0 or decision != expected:
            error(
                f".codex/rules/safety.rules: {' '.join(command)} "
                f"expected {expected}, got {decision or 'invalid output'}",
                errors,
            )


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    errors: list[str] = []

    for relative in REQUIRED_PATHS:
        if not (root / relative).is_file():
            error(f"{relative}: required file is missing", errors)

    try:
        tomllib.loads((root / ".codex" / "config.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        error(f".codex/config.toml: {exc}", errors)

    try:
        json.loads((root / ".codex" / "hooks.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        error(f".codex/hooks.json: {exc}", errors)

    for script in sorted((root / ".codex" / "scripts").glob("*.py")):
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except (OSError, SyntaxError) as exc:
            error(f"{script.relative_to(root)}: {exc}", errors)

    skills_dir = root / ".codex" / "skills"
    skill_dirs = sorted(path for path in skills_dir.iterdir() if path.is_dir())
    if len(skill_dirs) < 8:
        error(".codex/skills: expected at least eight SDD skills", errors)
    for skill_dir in skill_dirs:
        validate_skill(skill_dir, errors)

    specs = discover_specs(root)
    if not specs:
        error("specs: expected at least one dated dogfood specification", errors)
    for spec_dir in specs:
        for finding in validate_spec(spec_dir):
            error(finding.render(root), errors)

    validate_markdown_links(root, errors)
    validate_workflows(root, errors)
    validate_agents(root, errors)
    validate_hooks(root, errors)
    validate_execpolicy(root, errors)

    if errors:
        print("Repository validation failed:")
        for message in errors:
            print(f"- {message}")
        return 1

    print(f"Repository validation passed: {len(skill_dirs)} skills checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
