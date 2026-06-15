#!/usr/bin/env python3
"""Validate SDD artifact structure and requirement traceability."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from spec_model import discover_specs, validate_spec


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--require-specs", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    specs = discover_specs(root)
    if args.require_specs and not specs:
        if not args.quiet:
            print("Specification validation failed:")
            print("- specs: no dated specifications found")
        return 1
    findings = [
        finding
        for spec_dir in specs
        for finding in validate_spec(spec_dir, strict=args.strict)
    ]

    if findings:
        if not args.quiet:
            print("Specification validation failed:")
            for finding in findings:
                print(f"- {finding.render(root)}")
        return 1

    if not args.quiet:
        print(f"Validated {len(specs)} specification(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
