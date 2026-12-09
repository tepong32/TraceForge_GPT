# Implementation Contract

> This contract applies the [Engineering Execution Protocol](../methodology/TraceForge%20Engineering%20Execution%20Protocol.md). Keep task-specific instructions here; do not copy the entire methodology into every drop.

## 1. Task Identity

- **Task / feature:**
- **Request type:** Implementation
- **Risk profile:** Critical / High / Normal
- **Risk rationale and triggers:**
- **Implementer:**
- **Reviewer:**

## 2. Repository Starting Point

- **Repository:**
- **Target branch:**
- **Base branch / commit:**
- **Working-tree state:**
- **Required project documents to inspect:**
- **Existing user-owned or unrelated changes to preserve:**

The implementer must verify these values against the repository before acting. If the base or working-tree state differs materially, stop and report the discrepancy.

## 3. Intended Outcome

Describe the user or operational problem and the observable result that must exist when the task is complete.

## 4. Actors and Workflows

- **Actors / roles:**
- **Entry points:**
- **Primary workflow:**
- **Alternate, failure, and recovery workflows:**

Include only the details relevant to this task.

## 5. Requirements and Acceptance Criteria

| ID | Requirement / business rule | Observable acceptance criterion | Verification |
| --- | --- | --- | --- |
| R-01 | | | |

Every material requirement must have an acceptance criterion and verification method. Add rows as needed.

## 6. Scope

### In Scope

- 

### Explicitly Out of Scope

- 

### Existing Behavior to Preserve

- 

### Dependencies

- 

## 7. Decisions, Assumptions, and Authority

- **Owner-confirmed decisions:**
- **Safe assumptions (and how they will be checked):**
- **Unresolved decisions requiring the owner:**
- **Actions requiring separate authorization:**

Do not turn an unresolved policy or authority question into an implementation assumption.

## 8. Design / Preflight Gate

**Required gate:** Full / Focused / Proportionate

The implementer must inspect and report the applicable items before implementation:

- [ ] Current architecture, responsibilities, conventions, and affected files.
- [ ] Proposed design and smallest coherent change.
- [ ] Data model, constraints, indexes, migrations, and historical-data effects.
- [ ] Authentication, authorization, trust boundaries, validation, privacy, and abuse cases.
- [ ] Transaction boundaries, atomicity, locking, concurrency, idempotency, and replay behavior.
- [ ] Audit, failure handling, rollback, recovery, and reconciliation.
- [ ] UX, operational workflow, error states, accessibility, and compatibility.
- [ ] Tests mapped to requirements, including relevant failure and bypass paths.
- [ ] Deployment, environment, backup, monitoring, and rollback impact.
- [ ] Alternatives rejected, remaining risks, and owner decisions.

**Design decision:** PENDING / APPROVED / CHANGES REQUIRED / BLOCKED

**Reviewer notes / approval evidence:**

No implementation code may begin before APPROVED when the protocol requires a formal design gate.

## 9. Implementation Constraints

- Follow established project patterns and module ownership.
- Implement only the approved scope.
- Preserve unrelated changes and historical records.
- Enforce rules server-side and at durable integrity boundaries.
- Avoid speculative abstractions, unrelated refactors, and unapproved dependencies.
- Document any necessary deviation and obtain approval before expanding scope.

**Task-specific constraints:**

- 

## 10. Verification Plan

List exact commands and expected evidence. Use the protocol's verification matrix and include only applicable cases.

| Requirement / risk | Test or check | Expected evidence | Status |
| --- | --- | --- | --- |
| | | | NOT RUN |

Required project checks:

- **Focused tests:**
- **Integration / regression tests:**
- **Migration / schema checks:**
- **Security / authorization checks:**
- **Concurrency / production-database checks:**
- **Build / static / formatting checks:**
- **Browser / operational acceptance:**
- **Not applicable (with reason):**

Do not report a check as passed unless it was actually executed. Identify environment limitations and skipped coverage.

## 11. Git and Authority Boundaries

- Work only on the target feature branch.
- Do not merge, tag, release, deploy, or publish unless explicitly authorized.
- Do not rewrite shared history or force-push without explicit authorization.
- Preserve dirty, untracked, stashed, and user-owned changes.
- Report exact starting and final commits.

**Push authorization:** YES / NO

**Other separately authorized actions:**

## 12. Final Handoff

The implementer must report:

- [ ] Final branch, base SHA, and final SHA.
- [ ] Changed files and meaningful changes.
- [ ] Requirements satisfied, deferred, or omitted.
- [ ] Design deviations and approval.
- [ ] Security, data, transaction, migration, and operational impact.
- [ ] Exact verification commands and PASS / FAIL / BLOCKED / SKIPPED / NOT RUN outcomes.
- [ ] Review findings and disposition.
- [ ] Documentation and handoff updates.
- [ ] Known limitations and next action.

**Final acceptance state:** IMPLEMENTING / VERIFICATION PENDING / REVIEW PENDING / CHANGES REQUIRED / ACCEPTED / BLOCKED

Acceptance does not itself authorize merge, release, or deployment.
