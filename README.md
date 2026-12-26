# Spec-driven app starter for Claude Code

Turns a developer's prompt and input files into three linked documents (requirements, design, tasks), then into code, one approved step at a time.

Default stack: Python (FastAPI) backend, Node.js (React + Vite) frontend, PostgreSQL. A feature can change it in its Constraints section.

Picture of the flow: `spec-driven-workflow.drawio` (open with the draw.io extension).

## What is in this kit

'''
CLAUDE.md                 loaded every session: stack, layout, rules
.claude/skills/
spec-intake/SKILL.md        /spec-intake <feature>
spec-requirements/SKILL.md  /spec-requirements <feature>
spec-design/SKILL.md        /spec-design <feature>
spec-tasks/SKILL.md         /spec-tasks <feature>
spec-implement/SKILL.md     /spec-implement <feature> <task number>
spec-validate/SKILL.md      /spec-validate <feature> <requirements|design|code>
spec-check/SKILL.md         /spec-check <feature>
templates/                requirements.md, design.md, tasks.md
inputs/README.md          what developers can supply
scripts/check_traceability.py  checks every REQ is in the design and the tasks
'''
Each step lives in its own skill, so its instructions load only when the developer runs that command. `CLAUDE.md` holds only the rules every step needs.

## Setup

1. Copy `CLAUDE.md`, `.claude/`, `templates/`, `inputs/` and `scripts/` into the root of the app repository.
2. Open the repository with Claude Code and run `/context` once. `CLAUDE.md` should appear under Memory files and the seven `spec-` commands in the `/` menu.
3. Commit the kit.

## Daily use

| Step | Developer does | Command | Output |
|---|---|---|---|
| 0 | Writes a short prompt, puts files in `inputs/<feature>/`, then answers Claude's questions (2 or 3 at a time, "default" accepts the suggestion) | `/spec-intake <feature>` | `specs/<feature>/intake.md` with a readiness checklist |
| 1 | Approves intake, then answers any gap questions | `/spec-requirements <feature>` | `requirements.md` |
| 2 | Answers open items, approves requirements | `/spec-design <feature>` | `design.md` |
| 3 | Reviews API, data model and screens, approves design | `/spec-tasks <feature>` | `tasks.md` |
| 4 | Approves tasks, then reviews each change | `/spec-implement <feature> 1`, then 2, 3, ... | Code, tests, ticked task |
| Check | Runs after requirements, design and the last task | `/spec-validate <feature> <requirements|design|code>` | `validation.md` with findings and the expert-review list |

## MVP first, experts for scale

The kit assumes the developer may not know every area of app development, so:
- **Claude interviews the developer.** `/spec-intake` works through a 13-item checklist (purpose, users, data, login, sensitive data, size, where it runs and so on). It asks in plain language, suggests a default for each question, warns about risky answers, and refuses to move on while a row is `unanswered`.
- **Claude validates its own work.** `/spec-validate` acts as an independent reviewer of the requirements, the design and the code, and reports pass, fail or not checked with evidence.
- **Experts take over for scale.** The design has a section 14 (scale-up and expert review), and `validation.md` ends with a list of reviews an expert must do before scaling: security, load test, architecture, privacy and compliance, cost, monitoring, accessibility, and backup and recovery. The AI validation is not a security audit or an architecture sign-off.

To approve a document, set `Status: Approved` at its top, or tell Claude "approved". The next command refuses to run on an unapproved document.

Prompt starter for step 0: see `inputs/README.md`.

## Claude subscription tips

- The files are the memory, not the chat. Start a new session for each step.
- Run one task per `/spec-implement`. Small steps stay inside the plan's usage limits and are easy to review.
- Commit after every approved document and every passing task.
- Run `/spec-check <feature>` before approving a design or task list.

## claude.ai without Claude Code

Skills as slash commands need Claude Code. In a claude.ai Project, upload `templates/`, the input files and the text of each `SKILL.md`, paste `CLAUDE.md` into the project instructions, and ask for one step at a time ("Run the spec-requirements step for feature chat"). The traceability script has to be run by hand.

## Bigger apps

One `specs/<feature>/` folder per feature (`auth`, `chat`, `reports`). App-wide decisions go in `specs/_shared/`. IDs carry the feature prefix, for example `AUTH-REQ-3`.
