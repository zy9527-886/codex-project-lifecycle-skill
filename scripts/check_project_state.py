#!/usr/bin/env python3
"""Validate lifecycle-governance files and task-state consistency."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from calculate_progress import parse_rows

REQUIRED = [
    "AGENTS.md", "README.md",
    "docs/01-product.md", "docs/02-requirements.md", "docs/03-architecture.md",
    "docs/04-database.md", "docs/05-api.md", "docs/06-ui.md", "docs/07-deployment.md",
    "docs/08-testing.md", "docs/09-security.md", "docs/decisions/ADR-000-template.md",
    "project/ROADMAP.md", "project/TASKS.md", "project/CURRENT.md", "project/CHANGELOG.md",
    "project/ISSUES.md", "project/DAILY.md", "project/RELEASE-CHECKLIST.md",
]
ALLOWED_STATUS = {"BACKLOG", "READY", "IN_PROGRESS", "BLOCKED", "REVIEW", "DONE", "CANCELLED"}
ALLOWED_SIZE = {"XS", "S", "M", "L"}


def current_task_id(path: Path) -> str | None:
    match = re.search(r"^\s*-\s*Task ID:\s*(\S+)\s*$", path.read_text(encoding="utf-8"), re.MULTILINE)
    return match.group(1) if match else None


def validate(project_root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for relative in REQUIRED:
        if not (project_root / relative).exists():
            errors.append(f"Missing required file: {relative}")
    tasks_path = project_root / "project/TASKS.md"
    current_path = project_root / "project/CURRENT.md"
    if not tasks_path.exists() or not current_path.exists():
        return errors, warnings
    rows = parse_rows(tasks_path)
    ids = [row.get("ID", "") for row in rows]
    duplicates = sorted({item for item in ids if item and ids.count(item) > 1})
    if duplicates:
        errors.append("Duplicate task IDs: " + ", ".join(duplicates))
    active = []
    for row in rows:
        task_id = row.get("ID", "?")
        status = row.get("Status", "").upper()
        size = row.get("Size", "").upper()
        if status not in ALLOWED_STATUS:
            errors.append(f"{task_id}: invalid status {status or '<empty>'}")
        if size not in ALLOWED_SIZE:
            errors.append(f"{task_id}: invalid size {size or '<empty>'}; split XL tasks")
        if status == "IN_PROGRESS":
            active.append(task_id)
        if status == "DONE" and not row.get("Acceptance evidence", "").strip():
            warnings.append(f"{task_id}: DONE without acceptance evidence")
    if len(active) > 1:
        errors.append("Multiple IN_PROGRESS tasks: " + ", ".join(active))
    current = current_task_id(current_path)
    if current and current != "NONE":
        if current not in ids:
            errors.append(f"CURRENT.md references unknown task: {current}")
        elif active != [current]:
            errors.append(f"CURRENT.md task {current} does not match IN_PROGRESS task list {active}")
    elif active:
        errors.append(f"CURRENT.md has no active task but TASKS.md has IN_PROGRESS: {active}")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()
    errors, warnings = validate(args.project_root.resolve())
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"Project state invalid: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"Project state valid: 0 errors, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
