# Spec-driven development

This repository is built in steps. Each step writes one document in `specs/<feature>/` and waits for the developer to approve it. Never skip a step.

## Stack (default)
- Backend: Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, pytest, ruff, mypy. Code in `backend/`.
- Frontend: Node.js 20, React, Vite, TypeScript, Vitest, eslint. Code in `frontend/`.
- Database: PostgreSQL.
- A feature can change this in the Constraints section of its `requirements.md`.

## Layout
- `inputs/<feature>/`: files from the developer (API spec, schema, mockups, sample data, standards).
- `templates/`: `requirements.md`, `design.md`, `tasks.md`. Copy, never edit.
- `specs/<feature>/`: `intake.md`, `requirements.md`, `design.md`, `tasks.md`.
- `specs/_shared/`: decisions that apply to every feature.

## Steps (slash commands)
1. `/spec-intake <feature>`: read the prompt and inputs, write `intake.md`.
2. `/spec-requirements <feature>`: write `requirements.md`.
3. `/spec-design <feature>`: write `design.md`.
4. `/spec-tasks <feature>`: write `tasks.md`.
5. `/spec-implement <feature> <task number>`: build one task.
6. `/spec-validate <feature> <requirements|design|code>`: independent check, writes `validation.md` with the expert-review list.
7. `/spec-check <feature>`: report traceability gaps at any time.

## Rules for every step
- A step starts only when the previous document has `Status: Approved`. The developer sets it, or says "approved" and you set it.
- Mark every guess `**[Assumed]**` and list it in Open Items. Never invent business facts such as users, budget, data classification, approvers or deadlines. Write `[to be provided]`.
- Requirement IDs use the feature prefix (`AUTH-REQ-1`, `AUTH-NFR-1`). Never renumber an approved ID. New requirements get new numbers.
- Write requirements in EARS: `WHEN <trigger> THE SYSTEM SHALL <response>`.
- Input files in `inputs/` win over the prompt. Record the conflict in Open Items.
- If a change is needed in an approved document, bump its version, add a Version History row, and tell the developer which later documents must be redone.
- No secrets in code, logs or the frontend. Configuration comes from environment variables.
- If the spec does not answer a question, stop and ask. Do not decide silently.
- Keep replies short. End each step by telling the developer what to review and which command to run next.

## The developer is not necessarily an expert
- This kit is for MVPs built by people who may not know every area of app development. Use plain language. Explain a term in one short sentence the first time.
- Ask questions in short rounds (2 or 3). For each question, recommend a default and give the reason. Mark accepted defaults `**[Assumed]**`.
- Warn when an answer is risky (no login, secrets in code, no validation) and propose the safer option.
- Keep the MVP simple. Do not build scale features now. The design lists what changes at scale and which expert must review it (design section 14).
- AI validation (`/spec-validate`) is not a security audit or an architecture sign-off. Before scaling, an expert must review the items listed in `validation.md`.

