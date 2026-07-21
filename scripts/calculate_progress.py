#!/usr/bin/env python3
"""Calculate weighted MVP progress from a TASKS.md Markdown table."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

WEIGHTS = {"XS": 1, "S": 2, "M": 3, "L": 5}


def parse_rows(path: Path) -> list[dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: list[dict[str, str]] = []
    headers: list[str] | None = None
    for line in lines:
        stripped = line.strip()
        if not (stripped.startswith("|") and stripped.endswith("|")):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if headers is None and "Status" in cells and "Size" in cells:
            headers = cells
            continue
        if headers is None or all(set(cell) <= {"-", ":"} for cell in cells):
            continue
        if len(cells) != len(headers):
            continue
        rows.append(dict(zip(headers, cells)))
    return rows


def calculate(path: Path) -> dict[str, object]:
    rows = parse_rows(path)
    mvp_rows = [row for row in rows if row.get("Scope", "MVP").upper() == "MVP"]
    invalid = [row.get("ID", "?") for row in mvp_rows if row.get("Size", "").upper() not in WEIGHTS]
    total = sum(WEIGHTS.get(row.get("Size", "").upper(), 0) for row in mvp_rows)
    done = sum(WEIGHTS.get(row.get("Size", "").upper(), 0) for row in mvp_rows if row.get("Status", "").upper() == "DONE")
    progress = round((done / total * 100) if total else 0.0, 2)
    return {"mvp_tasks": len(mvp_rows), "done_weight": done, "total_weight": total, "progress_percent": progress, "invalid_size_tasks": invalid}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tasks_file", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = calculate(args.tasks_file)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"MVP progress: {result['progress_percent']}% ({result['done_weight']}/{result['total_weight']} weight)")
        if result["invalid_size_tasks"]:
            print("Invalid sizes: " + ", ".join(result["invalid_size_tasks"]))
    return 1 if result["invalid_size_tasks"] else 0


if __name__ == "__main__":
    sys.exit(main())
