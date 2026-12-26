# <Feature> - Requirements

## Document Information
| Item | Details |
|------|---------|
| **Feature** | <name> (prefix: <FEATURE>) |
| **Application** | <app name> |
| **Current Version** | 1.0 |
| **Last Updated** | <YYYY-MM-DD> |
| **Status** | Draft |
| **Stage** | MVP (AI-validated) or Scale (expert review required) |
| **Expert reviewer** | [to be provided] |
| **Stakeholders** | [to be provided] |

## Version History
| Version | Change Label | Date | Author | Changes Summary |
|---------|--------------|------|--------|-----------------|
| 1.0 | Initial | <YYYY-MM-DD> | | Initial requirements |

## Current State Summary
What exists today (code, data, systems). If nothing, write "Greenfield".

## Business Context
As a <role>, I want <capability>, so that <benefit>.

### Users and Roles
| Role | Description | Can do |
|------|-------------|--------|
| | | |

### Inputs Used
Reference rows from `intake.md` (source, what it provided).

## Functional Requirements (EARS Notation)

### User Stories and Core Functionality

**<FEATURE>-REQ-1**: <Title>
- **Added**: v1.0
- **Story**: As a <role>, I want <action>, so that <benefit>.
'''
WHEN <trigger>
THE SYSTEM SHALL <response>
​IF <error condition>
THEN THE SYSTEM SHALL <error behavior>
'''
- **Acceptance criterion**: <testable statement>

### Data Requirements

**<FEATURE>-REQ-n**: <Entity and validation rules>
'''
THE SYSTEM SHALL store <entity> with <fields and types>
AND SHALL reject <invalid input> with <error>
'''
### Integration Requirements

**<FEATURE>-REQ-n**: <External system or API>
'''
WHEN <trigger>
THE SYSTEM SHALL call <system> using <auth>
AND handle <failure> by <behavior>
'''
### User Interface Requirements

**<FEATURE>-REQ-n**: <Screen or flow>

'''
WHEN <user action>
THE SYSTEM SHALL show <content>
AND show <empty state / error state / loading state>
'''
## Non-Functional Requirements

**<FEATURE>-NFR-1**: Performance
'''
WHEN a user performs <action>
THE SYSTEM SHALL respond within [to be provided] at the 95th percentile
'''
**<FEATURE>-NFR-2**: Availability and recovery
'''
THE SYSTEM SHALL meet [to be provided] availability, RTO [to be provided], RPO [to be provided]
'''
**<FEATURE>-NFR-3**: Scalability
'''
THE SYSTEM SHALL support [to be provided] concurrent users
'''
**<FEATURE>-NFR-4**: Security
'''THE SYSTEM SHALL authenticate users with <method>
AND authorize actions by role
AND validate all input at the API boundary
AND SHALL NOT store secrets in code, logs or the frontend
'''
**<FEATURE>-NFR-5**: Observability
'''
THE SYSTEM SHALL write structured logs with a request ID
AND expose a health endpoint and request metrics
'''
**<FEATURE>-NFR-6**: Accessibility and browser support
'''
THE SYSTEM SHALL meet [to be provided, for example WCAG 2.1 AA] in [browsers to be provided]
'''
**<FEATURE>-NFR-7**: Testing
'''
THE SYSTEM SHALL have automated tests for every requirement's acceptance criterion
'''

## Security Classification
- [ ] Public
- [ ] Internal
- [ ] PII
- [ ] Financial
- [ ] Tokens / Secrets
- [ ] Regulated / Customer IP

External interfaces: public UI or API, partner exchange, customer data ingestion (tick those that apply).
Threat model required: yes or no, and why.

## Acceptance Criteria
- [ ] Every <FEATURE>-REQ meets its acceptance criterion
- [ ] Automated tests pass
- [ ] [feature-specific end-to-end check]

## Out of Scope
-

## Dependencies
- **Platform**:
- **External systems**:
- **Data**:

## Assumptions
List each **[Assumed]** item here and in Open Items.

## Constraints
- Stack: Python 3.12 + FastAPI, Node.js 20 + React/Vite/TypeScript, PostgreSQL (default; change here if needed)
-

## Open Items
| ID | Question | Impact | Owner | Status |
|----|----------|--------|-------|--------|
| Q-1 | | | | open |

## Success Metrics
-

## Change Log (This Version)
### What Changed
### Rationale
### Impact

## Approval
- [ ] Product Owner: [Name] - Date: [YYYY-MM-DD]
- [ ] Technical Lead: [Name] - Date: [YYYY-MM-DD]


