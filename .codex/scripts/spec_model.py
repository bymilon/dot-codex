"""Shared parsing and validation primitives for dot-codex specifications."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

REQ_ID = r"REQ-\d{3,}"
TASK_ID = r"T-\d{3,}"
REQ_HEADING = re.compile(rf"^###\s+({REQ_ID}):\s+\S", re.MULTILINE)
TASK_RECORD = re.compile(
    rf"^-\s+\[([ xX])\]\s+({TASK_ID})\s+((?:\[{REQ_ID}\]\s*)+)(.+)$",
    re.MULTILINE,
)
BRACKETED_REQ = re.compile(rf"\[({REQ_ID})\]")
STATUS_PATTERN = re.compile(r"^Status:\s*(\S.*?)\s*$", re.MULTILINE | re.IGNORECASE)
FIELD_PATTERN = re.compile(r"^([A-Za-z][A-Za-z ]+):\s*(.*?)\s*$", re.MULTILINE)
DATED_SPEC_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}-.+")
COMMIT_SHA = re.compile(r"^[0-9a-f]{40}$")
PENDING_VALUES = {"", "pending", "tbd", "todo", "unassigned"}
ALLOWED_STATUSES = (
    "idea",
    "clarifying",
    "requirements-approved",
    "design-approved",
    "tasks-approved",
    "implementing",
    "validating",
    "reviewing",
    "ready-to-ship",
    "shipped",
    "cancelled",
    "superseded",
)
STATUS_INDEX = {status: index for index, status in enumerate(ALLOWED_STATUSES)}
COMPLETION_STATUSES = {"reviewing", "ready-to-ship", "shipped"}
REVIEW_STATUSES = {"ready-to-ship", "shipped"}
SPEC_KINDS = {
    "feature": (
        "requirements.md",
        "design.md",
        "tasks.md",
        "validation.md",
        "review.md",
        "decision-log.md",
    ),
    "bugfix": (
        "bugfix.md",
        "design.md",
        "tasks.md",
        "validation.md",
        "review.md",
        "decision-log.md",
    ),
}


@dataclass(frozen=True)
class Finding:
    path: Path
    message: str

    def render(self, root: Path) -> str:
        try:
            location = self.path.relative_to(root)
        except ValueError:
            location = self.path
        return f"{location}: {self.message}"


@dataclass(frozen=True)
class Task:
    task_id: str
    requirements: frozenset[str]
    complete: bool


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def fields(text: str) -> dict[str, str]:
    return {key.strip().lower(): value.strip() for key, value in FIELD_PATTERN.findall(text)}


def spec_status(text: str) -> str:
    match = STATUS_PATTERN.search(text)
    return match.group(1).strip().lower() if match else ""


def is_pending(value: str) -> bool:
    return value.strip().lower() in PENDING_VALUES


def valid_iso_date(value: str) -> bool:
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def markdown_rows(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        rows.append(cells)
    return rows


def keyed_rows(text: str, key_pattern: re.Pattern[str]) -> tuple[dict[str, list[str]], set[str]]:
    records: dict[str, list[str]] = {}
    duplicates: set[str] = set()
    for cells in markdown_rows(text):
        if not cells or not key_pattern.fullmatch(cells[0]):
            continue
        key = cells[0]
        if key in records:
            duplicates.add(key)
        records[key] = cells[1:]
    return records, duplicates


def approval_rows(text: str) -> dict[str, list[str]]:
    records: dict[str, list[str]] = {}
    for cells in markdown_rows(text):
        if len(cells) >= 5 and cells[0].lower() in {"requirements", "design", "tasks"}:
            records[cells[0].lower()] = cells[1:5]
    return records


def parse_tasks(text: str) -> tuple[list[Task], set[str]]:
    tasks: list[Task] = []
    seen: set[str] = set()
    duplicates: set[str] = set()
    for match in TASK_RECORD.finditer(text):
        task_id = match.group(2)
        if task_id in seen:
            duplicates.add(task_id)
        seen.add(task_id)
        tasks.append(
            Task(
                task_id=task_id,
                requirements=frozenset(BRACKETED_REQ.findall(match.group(3))),
                complete=match.group(1).lower() == "x",
            )
        )
    return tasks, duplicates


def discover_specs(root: Path) -> list[Path]:
    specs_root = root / "specs"
    if not specs_root.is_dir():
        return []
    return sorted(
        path
        for path in specs_root.iterdir()
        if path.is_dir() and DATED_SPEC_PATTERN.fullmatch(path.name)
    )


def detect_kind(spec_dir: Path) -> str | None:
    has_feature = (spec_dir / "requirements.md").is_file()
    has_bugfix = (spec_dir / "bugfix.md").is_file()
    if has_feature == has_bugfix:
        return None
    return "feature" if has_feature else "bugfix"


def require_approval(
    stage: str,
    approvals: dict[str, list[str]],
    path: Path,
    findings: list[Finding],
) -> None:
    record = approvals.get(stage)
    if record is None:
        findings.append(Finding(path, f"{stage} approval record is missing"))
        return
    decision, approver, decided_at, evidence = record
    if decision.lower() != "approved":
        findings.append(Finding(path, f"{stage} decision must be approved"))
    if is_pending(approver):
        findings.append(Finding(path, f"{stage} approver is missing"))
    if not valid_iso_date(decided_at):
        findings.append(Finding(path, f"{stage} approval date must use YYYY-MM-DD"))
    if is_pending(evidence):
        findings.append(Finding(path, f"{stage} approval evidence is missing"))


def validate_spec(spec_dir: Path, strict: bool = False) -> list[Finding]:
    findings: list[Finding] = []
    kind = detect_kind(spec_dir)
    if kind is None:
        findings.append(
            Finding(spec_dir, "expected exactly one of requirements.md or bugfix.md")
        )
        return findings

    required_files = SPEC_KINDS[kind]
    paths = {filename: spec_dir / filename for filename in required_files}
    for filename, path in paths.items():
        if not path.is_file():
            findings.append(Finding(path, "required file is missing"))
    if any(not path.is_file() for path in paths.values()):
        return findings

    source_path = paths[required_files[0]]
    design_path = paths["design.md"]
    tasks_path = paths["tasks.md"]
    validation_path = paths["validation.md"]
    review_path = paths["review.md"]
    source_text = read_text(source_path)
    design_text = read_text(design_path)
    tasks_text = read_text(tasks_path)
    validation_text = read_text(validation_path)
    review_text = read_text(review_path)

    source_fields = fields(source_text)
    status = spec_status(source_text)
    if status not in ALLOWED_STATUSES:
        findings.append(
            Finding(
                source_path,
                "status must be one of: " + ", ".join(ALLOWED_STATUSES),
            )
        )
        status_index = -1
    else:
        status_index = STATUS_INDEX[status]

    risk_tier = source_fields.get("risk tier", "").upper()
    if risk_tier not in {"R0", "R1", "R2", "R3"}:
        findings.append(Finding(source_path, "risk tier must be R0, R1, R2, or R3"))
    if not valid_iso_date(source_fields.get("created", "")):
        findings.append(Finding(source_path, "created date must use YYYY-MM-DD"))
    if status_index >= STATUS_INDEX["requirements-approved"] and is_pending(
        source_fields.get("owner", "")
    ):
        findings.append(Finding(source_path, "approved work requires an assigned owner"))

    requirement_list = REQ_HEADING.findall(source_text)
    requirements = set(requirement_list)
    duplicate_requirements = {
        requirement for requirement in requirements if requirement_list.count(requirement) > 1
    }
    if not requirements:
        findings.append(
            Finding(source_path, "no structured requirement headings found; use ### REQ-001: Title")
        )
    for duplicate in sorted(duplicate_requirements):
        findings.append(Finding(source_path, f"{duplicate} is defined more than once"))

    design_rows, duplicate_design = keyed_rows(design_text, re.compile(REQ_ID))
    tasks, duplicate_tasks = parse_tasks(tasks_text)
    validation_rows, duplicate_validation = keyed_rows(
        validation_text, re.compile(REQ_ID)
    )
    task_refs = set().union(*(task.requirements for task in tasks)) if tasks else set()
    design_refs = set(design_rows)
    validation_refs = set(validation_rows)

    if not tasks:
        findings.append(
            Finding(tasks_path, "no structured task records found; use - [ ] T-001 [REQ-001] ...")
        )
    for duplicate in sorted(duplicate_design):
        findings.append(Finding(design_path, f"{duplicate} has duplicate design mappings"))
    for duplicate in sorted(duplicate_tasks):
        findings.append(Finding(tasks_path, f"{duplicate} is defined more than once"))
    for duplicate in sorted(duplicate_validation):
        findings.append(
            Finding(validation_path, f"{duplicate} has duplicate validation rows")
        )

    for requirement in sorted(requirements - design_refs):
        findings.append(Finding(design_path, f"{requirement} has no design mapping"))
    for requirement in sorted(requirements - task_refs):
        findings.append(Finding(tasks_path, f"{requirement} has no implementation task"))
    for requirement in sorted(requirements - validation_refs):
        findings.append(Finding(validation_path, f"{requirement} has no validation evidence"))
    for unknown in sorted((design_refs | task_refs | validation_refs) - requirements):
        findings.append(Finding(spec_dir, f"{unknown} is referenced but not defined"))

    for requirement, cells in design_rows.items():
        if not cells or is_pending(cells[0]):
            findings.append(Finding(design_path, f"{requirement} design mapping is empty"))
    for requirement, cells in validation_rows.items():
        if len(cells) < 2:
            findings.append(
                Finding(validation_path, f"{requirement} validation row is incomplete")
            )

    approvals = approval_rows(source_text + "\n" + design_text)
    if status_index >= STATUS_INDEX["requirements-approved"]:
        require_approval("requirements", approvals, source_path, findings)
    if status_index >= STATUS_INDEX["design-approved"]:
        require_approval("design", approvals, design_path, findings)
    if status_index >= STATUS_INDEX["tasks-approved"]:
        require_approval("tasks", approvals, source_path, findings)

    enforce_completion = strict or status in COMPLETION_STATUSES
    if enforce_completion:
        for task in tasks:
            if not task.complete:
                findings.append(Finding(tasks_path, f"{task.task_id} is incomplete"))
        for requirement, cells in validation_rows.items():
            if any(is_pending(cell) for cell in cells):
                findings.append(
                    Finding(validation_path, f"{requirement} contains pending evidence")
                )
        validation_fields = fields(validation_text)
        if not COMMIT_SHA.fullmatch(validation_fields.get("validated commit", "")):
            findings.append(
                Finding(validation_path, "validated commit must be a full 40-character SHA")
            )
        if is_pending(validation_fields.get("validator", "")):
            findings.append(Finding(validation_path, "validator is missing"))
        if not valid_iso_date(validation_fields.get("validated at", "")):
            findings.append(Finding(validation_path, "validated at must use YYYY-MM-DD"))

    enforce_review = strict or status in REVIEW_STATUSES
    if enforce_review:
        review_fields = fields(review_text)
        if not COMMIT_SHA.fullmatch(review_fields.get("reviewed commit", "")):
            findings.append(
                Finding(review_path, "reviewed commit must be a full 40-character SHA")
            )
        if is_pending(review_fields.get("reviewer", "")):
            findings.append(Finding(review_path, "reviewer is missing"))
        if not valid_iso_date(review_fields.get("reviewed at", "")):
            findings.append(Finding(review_path, "reviewed at must use YYYY-MM-DD"))
        if review_fields.get("decision", "").lower() not in {
            "approved",
            "approved-with-exceptions",
        }:
            findings.append(Finding(review_path, "review decision is not approved"))
        if is_pending(review_fields.get("evidence", "")):
            findings.append(Finding(review_path, "review evidence is missing"))

    return findings
