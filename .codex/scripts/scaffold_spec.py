#!/usr/bin/env python3
"""Create a dated feature or bugfix specification from canonical templates."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

TEMPLATE_FILES = {
    "feature": {
        "requirements.md": "requirements.md",
        "design.md": "design.md",
        "tasks.md": "tasks.md",
        "validation.md": "validation.md",
        "review.md": "review.md",
        "decision-log.md": "decision-log.md",
    },
    "bugfix": {
        "bugfix.md": "bugfix.md",
        "design.md": "design.md",
        "tasks.md": "tasks.md",
        "validation.md": "validation.md",
        "review.md": "review.md",
        "decision-log.md": "decision-log.md",
    },
}
TEMPLATE_SKILLS = {
    "feature": "sdd-spec",
    "bugfix": "sdd-bugfix",
}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug:
        raise ValueError("name must contain at least one letter or digit")
    return slug


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("kind", choices=sorted(TEMPLATE_FILES))
    parser.add_argument("name")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--date", default=date.today().isoformat())
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    spec_name = f"{args.date}-{slugify(args.name)}"
    destination = root / "specs" / spec_name
    if destination.exists():
        print(f"Refusing to overwrite existing path: {destination}", file=sys.stderr)
        return 2

    script_dir = Path(__file__).resolve().parent
    skills_dir = script_dir.parent / "skills"
    template_dir = skills_dir / TEMPLATE_SKILLS[args.kind] / "assets"
    substitutions = {
        "{{TITLE}}": args.name.strip(),
        "{{DATE}}": args.date,
        "{{SPEC_ID}}": spec_name,
        "{{KIND}}": args.kind,
    }

    rendered: dict[str, str] = {}
    for output_name, template_name in TEMPLATE_FILES[args.kind].items():
        source = template_dir / template_name
        text = source.read_text(encoding="utf-8")
        for marker, value in substitutions.items():
            text = text.replace(marker, value)
        rendered[output_name] = text

    destination.mkdir(parents=True)
    for output_name, text in rendered.items():
        (destination / output_name).write_text(text, encoding="utf-8", newline="\n")

    print(destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
