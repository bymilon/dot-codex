from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / ".codex" / "scripts"
HOOKS = ROOT / ".codex" / "hooks"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(HOOKS))

from scaffold_spec import slugify  # noqa: E402
from session_context import active_specs  # noqa: E402
from spec_model import discover_specs, validate_spec  # noqa: E402
import stop_spec_gate  # noqa: E402


def scaffold(target: Path, kind: str = "feature") -> Path:
    subprocess.run(
        [
            sys.executable,
            str(SCRIPTS / "scaffold_spec.py"),
            kind,
            "Example Change",
            "--root",
            str(target),
            "--date",
            "2026-06-15",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return target / "specs" / "2026-06-15-example-change"


class SpecToolTests(unittest.TestCase):
    def test_slugify(self) -> None:
        self.assertEqual(slugify("Ship Autonomously!"), "ship-autonomously")
        with self.assertRaises(ValueError):
            slugify("---")

    def test_discovery_ignores_constitution(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            specs = Path(temporary) / "specs"
            (specs / "constitution").mkdir(parents=True)
            dated = specs / "2026-06-15-example"
            dated.mkdir()
            self.assertEqual(discover_specs(Path(temporary)), [dated])

    def test_session_context_lists_only_active_dated_specs(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            specs = Path(temporary) / "specs"
            (specs / "constitution").mkdir(parents=True)
            active = specs / "2026-06-15-active"
            active.mkdir()
            (active / "requirements.md").write_text(
                "Status: implementing\n",
                encoding="utf-8",
            )
            shipped = specs / "2026-06-15-shipped"
            shipped.mkdir()
            (shipped / "requirements.md").write_text(
                "Status: Shipped\n",
                encoding="utf-8",
            )
            self.assertEqual(
                active_specs(Path(temporary)),
                ["2026-06-15-active [implementing]"],
            )

    def test_bootstrap_dry_run_and_conflict_refusal(self) -> None:
        bootstrap = ROOT / "scripts" / "bootstrap.py"
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            target = Path(temporary)
            dry_run = subprocess.run(
                [sys.executable, str(bootstrap), str(target), "--dry-run"],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("specs", dry_run.stdout)
            subprocess.run(
                [sys.executable, str(bootstrap), str(target)],
                check=True,
                capture_output=True,
                text=True,
            )
            conflict = subprocess.run(
                [sys.executable, str(bootstrap), str(target), "--dry-run"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(conflict.returncode, 3)
            self.assertIn("Refusing to overwrite", conflict.stderr)

    def test_bootstrap_rejects_symlink_escape(self) -> None:
        bootstrap = ROOT / "scripts" / "bootstrap.py"
        with (
            tempfile.TemporaryDirectory(dir=ROOT) as target_name,
            tempfile.TemporaryDirectory(dir=ROOT) as external_name,
        ):
            target = Path(target_name)
            try:
                os.symlink(external_name, target / ".codex", target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"directory symlinks unavailable: {exc}")
            result = subprocess.run(
                [sys.executable, str(bootstrap), str(target), "--force"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 4)
            self.assertIn("symlinked destination component", result.stderr)
            self.assertFalse((Path(external_name) / "config.toml").exists())

    def test_exact_hook_commands_emit_json(self) -> None:
        hooks = json.loads((ROOT / ".codex" / "hooks.json").read_text(encoding="utf-8"))
        for event in ("SessionStart", "Stop"):
            command = hooks["hooks"][event][0]["hooks"][0]["command"]
            result = subprocess.run(
                command,
                cwd=ROOT,
                shell=True,
                input="{}",
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIsInstance(json.loads(result.stdout), dict)

    def test_stop_hook_surfaces_validator_failure(self) -> None:
        output = StringIO()
        failed = subprocess.CompletedProcess(
            args=["validate_specs"],
            returncode=1,
            stdout="Specification validation failed:\n- missing REQ-001",
            stderr="",
        )
        with (
            mock.patch.object(sys, "stdin", StringIO("{}")),
            mock.patch.object(
                stop_spec_gate.subprocess,
                "check_output",
                return_value=str(ROOT),
            ),
            mock.patch.object(stop_spec_gate.subprocess, "run", return_value=failed),
            redirect_stdout(output),
        ):
            stop_spec_gate.main()
        self.assertIn('"decision": "block"', output.getvalue())
        self.assertIn("missing REQ-001", output.getvalue())

    def test_stop_hook_fails_closed_when_infrastructure_is_missing(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            output = StringIO()
            with (
                mock.patch.object(sys, "stdin", StringIO("{}")),
                mock.patch.object(
                    stop_spec_gate.subprocess,
                    "check_output",
                    return_value=temporary,
                ),
                redirect_stdout(output),
            ):
                stop_spec_gate.main()
            self.assertIn('"decision": "block"', output.getvalue())
            self.assertIn("validator is missing", output.getvalue())

    def test_scaffold_and_validate_feature(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            spec = scaffold(Path(temporary))
            self.assertTrue((spec / "review.md").is_file())
            self.assertEqual(validate_spec(spec), [])

    def test_validator_requires_structured_traceability(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            spec = scaffold(Path(temporary))
            requirements = spec / "requirements.md"
            requirements.write_text(
                requirements.read_text(encoding="utf-8")
                + "\n### REQ-002: Additional behavior\n\nObservable behavior.\n",
                encoding="utf-8",
            )
            for filename in ("design.md", "tasks.md", "validation.md"):
                path = spec / filename
                path.write_text(
                    path.read_text(encoding="utf-8")
                    + "\nMentioned only in prose: REQ-002.\n",
                    encoding="utf-8",
                )
            rendered = "\n".join(finding.message for finding in validate_spec(spec))
            self.assertIn("REQ-002 has no design mapping", rendered)
            self.assertIn("REQ-002 has no implementation task", rendered)
            self.assertIn("REQ-002 has no validation evidence", rendered)

    def test_validator_rejects_unknown_status(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            spec = scaffold(Path(temporary))
            requirements = spec / "requirements.md"
            requirements.write_text(
                requirements.read_text(encoding="utf-8").replace(
                    "Status: clarifying",
                    "Status: shippped",
                ),
                encoding="utf-8",
            )
            rendered = "\n".join(finding.message for finding in validate_spec(spec))
            self.assertIn("status must be one of", rendered)

    def test_approved_state_requires_attributable_approvals(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            spec = scaffold(Path(temporary))
            requirements = spec / "requirements.md"
            requirements.write_text(
                requirements.read_text(encoding="utf-8")
                .replace("Status: clarifying", "Status: tasks-approved")
                .replace("Owner: unassigned", "Owner: team-platform"),
                encoding="utf-8",
            )
            rendered = "\n".join(finding.message for finding in validate_spec(spec))
            self.assertIn("requirements decision must be approved", rendered)
            self.assertIn("design decision must be approved", rendered)
            self.assertIn("tasks decision must be approved", rendered)

    def test_strict_mode_rejects_pending_work_and_evidence(self) -> None:
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            spec = scaffold(Path(temporary), kind="bugfix")
            rendered = "\n".join(
                finding.message for finding in validate_spec(spec, strict=True)
            )
            self.assertIn("T-001 is incomplete", rendered)
            self.assertIn("REQ-001 contains pending evidence", rendered)
            self.assertIn("validated commit must be a full 40-character SHA", rendered)
            self.assertIn("reviewed commit must be a full 40-character SHA", rendered)


if __name__ == "__main__":
    unittest.main()

