from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from calculate_progress import calculate
from check_project_state import validate
from init_project import initialize


class LifecycleToolTests(unittest.TestCase):
    def test_initialize_creates_required_structure(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "project"
            created, skipped = initialize(target)
            self.assertGreater(created, 10)
            self.assertEqual(skipped, 0)
            self.assertTrue((target / "AGENTS.md").exists())
            self.assertTrue((target / "docs/09-security.md").exists())
            self.assertTrue((target / "project/RELEASE-CHECKLIST.md").exists())
            self.assertTrue((target / "frontend/.gitkeep").exists())

    def test_initialize_preserves_existing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "project"
            initialize(target)
            agents = target / "AGENTS.md"
            agents.write_text("custom", encoding="utf-8")
            _, skipped = initialize(target)
            self.assertGreater(skipped, 0)
            self.assertEqual(agents.read_text(encoding="utf-8"), "custom")

    def test_progress_counts_only_done_mvp_tasks(self):
        result = calculate(ROOT / "examples/media-sharing-website/example-tasks.md")
        self.assertEqual(result["total_weight"], 15)
        self.assertEqual(result["done_weight"], 10)
        self.assertEqual(result["progress_percent"], 66.67)

    def test_generated_project_is_valid(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "project"
            initialize(target)
            errors, _ = validate(target)
            self.assertEqual(errors, [])

    def test_multiple_active_tasks_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "project"
            initialize(target)
            tasks = target / "project/TASKS.md"
            tasks.write_text(
                "| ID | Task | Milestone | Priority | Status | Size | Scope | Dependencies | Acceptance evidence |\n"
                "|---|---|---|---|---|---|---|---|---|\n"
                "| T-001 | A | M1 | P1 | IN_PROGRESS | S | MVP | - | - |\n"
                "| T-002 | B | M1 | P1 | IN_PROGRESS | S | MVP | - | - |\n",
                encoding="utf-8",
            )
            errors, _ = validate(target)
            self.assertTrue(any("Multiple IN_PROGRESS" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
