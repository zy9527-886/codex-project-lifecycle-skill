#!/usr/bin/env python3
"""Initialize lifecycle-governance templates in a target software project."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = REPO_ROOT / "templates"
EMPTY_DIRS = ("frontend", "backend", "deploy", "scripts")


def copy_tree(source: Path, target: Path, force: bool) -> tuple[int, int]:
    created = skipped = 0
    for source_file in source.rglob("*"):
        relative = source_file.relative_to(source)
        target_path = target / relative
        if source_file.is_dir():
            target_path.mkdir(parents=True, exist_ok=True)
            continue
        target_path.parent.mkdir(parents=True, exist_ok=True)
        if target_path.exists() and not force:
            skipped += 1
            continue
        shutil.copy2(source_file, target_path)
        created += 1
    return created, skipped


def initialize(target: Path, force: bool = False) -> tuple[int, int]:
    target.mkdir(parents=True, exist_ok=True)
    created, skipped = copy_tree(TEMPLATE_ROOT, target, force)
    for directory in EMPTY_DIRS:
        path = target / directory
        if not path.exists():
            path.mkdir(parents=True)
            (path / ".gitkeep").write_text("", encoding="utf-8")
            created += 1
    return created, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Target project directory")
    parser.add_argument("--force", action="store_true", help="Overwrite generated files")
    args = parser.parse_args()
    created, skipped = initialize(args.target.resolve(), args.force)
    print(f"Initialized {args.target.resolve()}")
    print(f"Created or replaced: {created}; preserved existing: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
