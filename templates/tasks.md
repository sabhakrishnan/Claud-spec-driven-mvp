
# <Feature> - Tasks

| Item | Details |
|------|-------|
| **Requirements** | `requirements.md` v<x.y> |
| **Design** | `design.md` v<x.y> |
| **Status** | Draft |

Order: scaffolding, data model, backend by feature, frontend by screen, integration tests, docs.
Each task is one reviewable change. Mark `[x]` only after its done-check passes.

| # | Task | Requirements | Design sections | Done-check |
|---|------|--------------|-----------------|------------|
| [ ] 1 | Scaffold `backend/` and `frontend/`, lint, test runners | <FEATURE>-NFR-7 | 3.1, 11 | `pytest` and `npm test` run with zero tests |
| [ ] 2 | Data model and first migration | <FEATURE>-REQ-n | 7 | `alembic upgrade head` succeeds on an empty database |
| [ ] 3 | <endpoint> | <FEATURE>-REQ-n | 6 | `pytest backend/tests/test_<x>.py` passes |
| [ ] 4 | <screen> | <FEATURE>-REQ-n | 5 | `npm test -- <x>` passes |
| [ ] 5 | End-to-end test of the main flow | | 2.1 | `<command>` passes |
| [ ] 6 | README: run, test, configure | | 11 | A new developer runs the app from the README |

## Coverage check
- Every requirement ID appears in at least one task: yes / no
- Every design section 2 to 11 appears in at least one task: yes / no
