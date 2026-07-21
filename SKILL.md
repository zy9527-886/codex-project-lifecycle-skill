---
name: codex-project-lifecycle-manager
description: Use when starting, planning, implementing, reviewing, stabilizing, or releasing a software project that needs explicit scope control, milestone tracking, task acceptance criteria, daily progress visibility, and anti-stall safeguards.
---

# Codex Project Lifecycle Manager

## Overview

Manage a software project as a sequence of small, verifiable vertical slices. Keep requirements, architecture, implementation, tests, deployment, and progress records synchronized.

Core rule: **one active primary task, one measurable acceptance gate, one recorded result.**

## Required Repository Structure

Use the templates shipped with this skill to create:

```text
your-project/
├─ AGENTS.md
├─ README.md
├─ docs/
│  ├─ 01-product.md
│  ├─ 02-requirements.md
│  ├─ 03-architecture.md
│  ├─ 04-database.md
│  ├─ 05-api.md
│  ├─ 06-ui.md
│  ├─ 07-deployment.md
│  ├─ 08-testing.md
│  ├─ 09-security.md
│  └─ decisions/ADR-000-template.md
├─ project/
│  ├─ ROADMAP.md
│  ├─ TASKS.md
│  ├─ CURRENT.md
│  ├─ CHANGELOG.md
│  ├─ ISSUES.md
│  ├─ DAILY.md
│  └─ RELEASE-CHECKLIST.md
├─ frontend/
├─ backend/
├─ deploy/
└─ scripts/
```

Initialize it with:

```bash
python scripts/init_project.py /path/to/your-project
```

## Operating Modes

Choose exactly one mode before acting:

| Mode | Use when | Main output |
|---|---|---|
| `INIT` | A repository lacks governance files | Initialize templates |
| `DISCOVERY` | Product purpose or users are unclear | Product scope and non-goals |
| `DESIGN` | Architecture, data, API, UI, or deployment needs definition | Design documents and ADRs |
| `PLAN` | Work must be decomposed | Roadmap, tasks, dependencies, acceptance criteria |
| `IMPLEMENT` | One ready task should be completed | Minimal code change plus tests |
| `REVIEW` | A task claims completion | Diff review and acceptance evidence |
| `STABILIZE` | Build, tests, migrations, or core flow are broken | Recovery tasks only |
| `DAILY_START` | Beginning a work session | Today's single main objective |
| `DAILY_CLOSE` | Ending a work session | Verified status and next first action |
| `RELEASE` | Preparing production deployment | Completed release gate |

## Instruction Priority

1. Current explicit user instruction
2. Root `AGENTS.md`
3. Nearest directory-specific `AGENTS.md`
4. `project/CURRENT.md`
5. `project/TASKS.md`
6. Relevant files under `docs/`
7. Existing verified behavior
8. Minimal reasonable assumption

Never silently resolve conflicts. Record unresolved conflicts in `project/ISSUES.md`.

## Start-of-Task Gate

Before implementation:

1. Read `AGENTS.md`, `CURRENT.md`, the matching task, relevant docs, current code, git status, and open issues.
2. Confirm dependencies and testable acceptance criteria.
3. State objective, included scope, excluded scope, likely files, risks, and verification commands.
4. Refuse to start an `XL` task; split it first.

## Implementation Rules

- Keep only one primary task `IN_PROGRESS`.
- Prefer vertical slices: database → backend → tests → frontend → integration.
- Make the smallest coherent change.
- Do not add speculative infrastructure or post-MVP features.
- Do not perform unrelated refactors, upgrades, renames, or formatting.
- Never hide unfinished behavior behind mock production data or fake success responses.
- Never delete/disable tests to obtain a green build.
- Never commit secrets.
- Create a separate issue/task for unrelated problems.

## Definition of Done

A task is `DONE` only when all applicable acceptance criteria are met and evidence is recorded.

Minimum evidence:

- exact verification commands executed
- build/test results
- changed files
- documentation updates
- unresolved or unverified items

If verification cannot run, keep the task `IN_PROGRESS`, `BLOCKED`, or `REVIEW`.

## Project Health

- `GREEN`: build passes, core flows work, one active task, no P0 issue.
- `YELLOW`: noncritical failures, stale docs, blockers, scope growth, or excessive review queue.
- `RED`: build/core flow broken, inconsistent migrations, exposed secrets, disabled tests, or multiple half-built major tasks.

When `RED`, switch to `STABILIZE` and stop feature development.

## Daily Start

1. Read latest daily entry and current task.
2. Check git status, dependencies, blockers, and baseline health.
3. Select one main objective and at most two secondary objectives.
4. Record today's non-goals and verification commands.
5. Set the first concrete action.

## Daily Close

1. Stop adding functionality.
2. Review diff and changed files.
3. Run relevant tests, build/type checks, and secret checks.
4. Update `CURRENT.md`, `TASKS.md`, `DAILY.md`, `CHANGELOG.md`, and `ISSUES.md`.
5. Recalculate progress using task weights.
6. Name exactly one first action for the next session.

## Progress Calculation

Use weights: `XS=1`, `S=2`, `M=3`, `L=5`. `XL` is invalid.

Only `DONE` MVP tasks count:

```text
progress = DONE MVP weight / total MVP weight × 100
```

Run:

```bash
python scripts/calculate_progress.py /path/to/project/project/TASKS.md
python scripts/check_project_state.py /path/to/project
```

## Release Gate

Do not declare release complete until product flow, build, tests, authorization, migrations, backups, secrets, HTTPS, health checks, logs, smoke tests, and rollback steps pass the project checklist.

## Completion Report

End every managed task with:

- task ID, title, resulting status
- completed capabilities and changed files
- commands and results
- risks, blockers, and unverified items
- project health and weighted progress
- exactly one recommended next primary task

Do not begin the next task without instruction.
