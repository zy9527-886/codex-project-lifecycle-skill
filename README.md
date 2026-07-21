# Codex Project Lifecycle Skill

[中文说明](README.zh-CN.md)

A reusable Codex skill and project-governance template for taking a website from product discovery to production without losing scope, progress visibility, or verification discipline.

![Project structure](assets/project-structure.png)

## What it solves

Long-running AI-assisted projects often fail in predictable ways: too many partially completed features, undocumented architecture changes, stale API/database documents, unverified “done” claims, and no clear next task. This repository turns project management into files and executable checks that Codex can read on every session.

## Included

- `SKILL.md`: reusable lifecycle workflow for Codex
- `templates/AGENTS.md`: project-level rules
- `templates/docs/`: product, requirements, architecture, database, API, UI, deployment, testing, security, and ADR templates
- `templates/project/`: roadmap, task board, current task, daily log, issues, changelog, and release checklist
- `scripts/init_project.py`: initialize governance files in a project
- `scripts/check_project_state.py`: detect missing files and inconsistent task state
- `scripts/calculate_progress.py`: calculate weighted MVP progress
- `examples/`: example task and current-task documents
- GitHub Actions validation and automated tests

## Quick start

```bash
git clone https://github.com/<your-user>/codex-project-lifecycle-skill.git
cd codex-project-lifecycle-skill
python scripts/init_project.py /path/to/your-project
```

Existing files are preserved by default. Use `--force` only when you intentionally want to replace generated governance files.

```bash
python scripts/init_project.py /path/to/your-project --force
```

Then ask Codex:

```text
Use the codex-project-lifecycle-manager skill.
Read AGENTS.md, project/CURRENT.md, project/TASKS.md, and relevant docs.
Work only on the single current task. Run verification before changing its status.
Update project state files when finished. Do not start the next task.
```

## Daily workflow

Start the day:

```text
Use the codex-project-lifecycle-manager skill in DAILY_START mode.
Check project health, define today's one main objective, update CURRENT.md and DAILY.md, and do not code yet.
```

End the day:

```text
Use the codex-project-lifecycle-manager skill in DAILY_CLOSE mode.
Stop new feature work, review the diff, run tests/build, update all project status files, calculate weighted progress, and name tomorrow's first action.
```

## Validation

```bash
python -m unittest discover -s tests -v
python scripts/check_project_state.py examples/sample-project
python scripts/calculate_progress.py examples/media-sharing-website/example-tasks.md
```

The state checker exits non-zero for hard errors such as multiple `IN_PROGRESS` tasks, missing required files, a mismatched `CURRENT.md`, or an `XL` task.

## Task table format

`TASKS.md` uses a Markdown table with these columns:

```text
ID | Task | Milestone | Priority | Status | Size | Scope | Dependencies | Acceptance evidence
```

Allowed statuses: `BACKLOG`, `READY`, `IN_PROGRESS`, `BLOCKED`, `REVIEW`, `DONE`, `CANCELLED`.

Allowed sizes: `XS`, `S`, `M`, `L`. `XL` must be split.

## Installation as a Codex skill

Copy or symlink this repository into the skills location used by your Codex environment, or copy the `SKILL.md`, `scripts/`, `references/`, and `templates/` directories into a dedicated skill directory named `codex-project-lifecycle-manager`.

Keep project-specific constraints in the target repository's `AGENTS.md`; keep reusable workflow guidance in the skill.

## License

MIT
