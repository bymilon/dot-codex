#!/usr/bin/env python3
"""Install dot-codex project files into another repository."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path)
    parser.add_argument("--force", action="store_true", help="overwrite managed files")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def files_to_install(source_root: Path) -> list[tuple[Path, Path]]:
    mappings: list[tuple[Path, Path]] = []
    codex_root = source_root / ".codex"
    for source in sorted(codex_root.rglob("*")):
        if source.is_file() and "__pycache__" not in source.parts:
            mappings.append((source, Path(".codex") / source.relative_to(codex_root)))
    mappings.append(
        (
            source_root / "templates" / "project" / "AGENTS.md",
            Path("AGENTS.md"),
        )
    )
    mappings.append(
        (
            source_root / "templates" / "project" / "specs" / "AGENTS.md",
            Path("specs") / "AGENTS.md",
        )
    )
    constitution_assets = (
        source_root / ".codex" / "skills" / "sdd-init" / "assets"
    )
    for filename in ("mission.md", "principles.md", "tech-stack.md", "roadmap.md"):
        mappings.append(
            (
                constitution_assets / filename,
                Path("specs") / "constitution" / filename,
            )
        )
    return mappings


def ensure_safe_destination(target: Path, destination: Path) -> None:
    try:
        relative = destination.relative_to(target)
    except ValueError as exc:
        raise ValueError(f"destination escapes target: {destination}") from exc

    current = target
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"symlinked destination component is not allowed: {current}")

    resolved_parent = destination.parent.resolve(strict=False)
    if not resolved_parent.is_relative_to(target):
        raise ValueError(f"destination parent escapes target: {destination}")


def main() -> int:
    args = parse_args()
    source_root = Path(__file__).resolve().parent.parent
    target = args.target.resolve()
    if not target.is_dir():
        print(f"Target is not a directory: {target}", file=sys.stderr)
        return 2

    mappings = files_to_install(source_root)
    try:
        for source, relative in mappings:
            if source.is_symlink():
                raise ValueError(f"symlinked source is not allowed: {source}")
            ensure_safe_destination(target, target / relative)
    except ValueError as exc:
        print(f"Unsafe installation path: {exc}", file=sys.stderr)
        return 4

    conflicts = [
        destination
        for _, relative in mappings
        if (destination := target / relative).exists() and not args.force
    ]
    if conflicts:
        print("Refusing to overwrite existing files without --force:", file=sys.stderr)
        for path in conflicts:
            print(f"- {path}", file=sys.stderr)
        return 3

    for source, relative in mappings:
        destination = target / relative
        print(f"{source.relative_to(source_root)} -> {destination}")
        if not args.dry_run:
            ensure_safe_destination(target, destination)
            destination.parent.mkdir(parents=True, exist_ok=True)
            ensure_safe_destination(target, destination)
            handle, temporary_name = tempfile.mkstemp(
                prefix=f".{destination.name}.",
                suffix=".tmp",
                dir=destination.parent,
            )
            os.close(handle)
            temporary = Path(temporary_name)
            try:
                shutil.copy2(source, temporary)
                os.replace(temporary, destination)
            finally:
                temporary.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
