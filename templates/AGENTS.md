# AGENTS.md

## Project objective

Deliver a runnable, testable, deployable, maintainable MVP. Do not produce pseudo-code or disconnected demo fragments as finished work.

## Instruction priority

1. Current explicit user instruction
2. This `AGENTS.md`
3. `project/CURRENT.md`
4. `project/TASKS.md`
5. Relevant files under `docs/`
6. Existing verified behavior

Record unresolved conflicts in `project/ISSUES.md`.

## Scope control

- Only one primary task may be `IN_PROGRESS`.
- Do not implement unapproved features.
- Do not change the selected technology stack without an ADR and explicit approval.
- Do not perform unrelated refactoring, upgrades, renames, or formatting.
- Prefer the smallest runnable vertical slice.

## Start gate

Before coding, read the current task, its acceptance criteria, related documents, related code, git status, and unresolved issues. State included and excluded scope plus verification commands.

## Definition of done

A task is `DONE` only when applicable acceptance criteria pass, tests/builds have run, documentation is synchronized, and evidence is recorded. If verification cannot run, keep the task `IN_PROGRESS`, `BLOCKED`, or `REVIEW`.

## Security

Never commit secrets, passwords, tokens, production connection strings, or private keys. Use environment variables and maintain `.env.example`.

## Database

Use versioned migrations. Keep schema documentation synchronized. Define constraints and indexes deliberately. Never repair ordinary development problems by deleting production data.

## API

Document authentication, authorization, request, response, error codes, and idempotency. Do not silently break contracts.

## Testing

Do not delete, disable, or weaken tests to obtain a passing build. Report exact commands, failures, and unverified items.

## Daily close

Stop feature work, review the diff, run checks, update `CURRENT.md`, `TASKS.md`, `DAILY.md`, `CHANGELOG.md`, and `ISSUES.md`, then state one next action without starting it.
