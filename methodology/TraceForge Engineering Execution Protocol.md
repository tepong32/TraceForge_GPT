# TraceForge Engineering Execution Protocol

**Answers the question:**

> **How does TraceForge turn an authorized implementation request into a verified, reviewable, and accepted change?**

## Purpose

The Engineering Execution Protocol operationalizes the existing TraceForge judgment, collaboration, and review methodology for implementation work. It prevents avoidable rework caused by incomplete requirements, unchallenged designs, overlooked failure paths, weak verification, or unclear acceptance.

It does not replace the Conversation Workflow, Engineering Judgment Framework, Recommendation Contract, Architectural Challenge Protocol, or Engineering Review Checklist. It connects them into one controlled delivery path.

The protocol is provider-neutral. It applies whether implementation is performed by a human, an AI coding agent, or a mixed team.

## Governing Principles

1. **Repository evidence before assumptions.** Inspect the actual project state, not just a handoff or prior conversation.
2. **Requirements before design; design before code.** An implementation agent must not discover material business policy by guessing in code.
3. **One canonical contract per task.** Task-specific instructions are generated from the contract template and this protocol; checklists are not independently reinvented in each prompt.
4. **Risk determines rigor.** Apply every relevant control, but do not impose critical-system ceremony on a small reversible change.
5. **Independent verification.** The implementer reports its evidence; a reviewer evaluates the resulting change against the approved contract.
6. **Evidence earns completion.** A task is not complete because code was written or a test command was attempted.
7. **Human authority is preserved.** TraceForge and implementation agents recommend and execute only within the authority granted by the user.
8. **Keep the smallest coherent scope.** Do not expand a task into speculative refactoring, abstraction, or future work.

## 1. Classify the Work

Before preparing implementation instructions, identify the work type and risk profile.

### Work type

- **Inquiry / assessment / diagnosis:** inspect and report; do not mutate project state unless separately requested.
- **Planning:** produce a decision-complete plan; do not implement.
- **Implementation:** prepare and execute a scoped implementation contract.
- **Monitoring:** observe the requested state and report meaningful changes.

### Risk profile

Use the highest profile triggered by any material part of the change.

| Profile | Typical triggers | Minimum controls |
| --- | --- | --- |
| **Critical** | Money or financial records; payment, receipt, cash or bank movement; financial calculations or allocation; authorization boundaries; sensitive personal data; irreversible data changes; safety, legal, or regulatory consequences; concurrency affecting correctness. | Full contract; mandatory pre-implementation design gate; explicit unresolved-policy stop; transaction, integrity, security, and failure analysis as applicable; mapped tests; independent review; operational acceptance before release. |
| **High** | Member or customer records; authentication; permissions; approval workflows; imports/exports; public APIs; migrations; external integrations; significant reporting; important operational workflows. | Full contract; design challenge; authorization and validation analysis; migration/compatibility assessment; mapped tests; independent review before acceptance. |
| **Normal** | Bounded UI, copy, styling, isolated usability improvements, low-impact maintenance, or reversible changes with no material data/security/business-rule effect. | Concise contract or task brief; focused implementation; relevant regression and visual checks; diff review. |

A task spanning multiple profiles uses the highest applicable profile. The implementer MUST NOT downgrade a task to avoid a required control. If risk is unclear, use the higher profile until evidence resolves it.

Risk classification is not a score and does not replace engineering judgment. The rationale and relevant triggers must be stated.

## 2. Establish the Task Contract

Every implementation task MUST have one task-specific Implementation Contract, using the [Implementation Contract Template](../templates/Implementation%20Contract%20Template.md).

The contract is the shared source of truth for the user, TraceForge, and the implementation agent. It MUST define, as applicable:

- repository, branch, starting commit, and working-tree constraints;
- intended user outcome and observable acceptance criteria;
- actors, roles, workflows, and business rules;
- in-scope changes, explicit exclusions, dependencies, and existing behavior to preserve;
- assumptions, unresolved decisions, and who has authority to resolve them;
- affected architecture, data, interfaces, integrations, and deployment surfaces;
- risk profile and why it applies;
- validation evidence required for acceptance;
- Git, release, and external-action boundaries.

Do not repeat generic methodology in every contract. Reference this protocol and include the task-specific controls, constraints, commands, and acceptance criteria needed to execute safely. A drop is complete only when the agent can act without inventing missing requirements.

### Requirement traceability

Each material requirement MUST map to at least one observable acceptance criterion and an appropriate verification method. For example:

| Requirement | Acceptance criterion | Verification |
| --- | --- | --- |
| A cashier cannot post another cashier's prepared slip. | Unauthorized posting is denied server-side and creates no financial effect. | Service/view authorization test plus database-state assertion. |

Do not create a traceability table for trivial work when a short list is clearer. Traceability itself is mandatory; its presentation is proportionate.

## 3. Pre-Implementation Design Gate

### Critical work

The implementation agent MUST inspect the repository and submit a design/preflight report before writing or modifying implementation code. The report MUST cover:

1. observed current behavior and relevant source files;
2. proposed design and affected components;
3. requirements and acceptance mapping;
4. data model, constraints, indexes, migrations, and historical-data impact;
5. authorization, trust boundaries, input validation, privacy, and abuse cases;
6. transaction boundaries, atomicity, locking, concurrency, idempotency, and duplicate/replay behavior where relevant;
7. auditability, failure handling, rollback, recovery, and reconciliation;
8. user/operator workflow, error states, accessibility, and compatibility;
9. focused, integration, regression, and failure-path tests;
10. deployment, operational, backup, and rollback implications;
11. alternatives rejected, remaining risks, and unresolved owner decisions.

TraceForge MUST independently challenge the design against the repository and the contract. Implementation begins only after the design gate is marked **APPROVED**. Approval of the technical design does not grant authority to decide unresolved business policy or perform separately restricted actions.

### High work

The agent MUST produce a concise design/preflight report covering the relevant items above. TraceForge reviews material architecture, security, data, and compatibility risks before implementation. Explicit approval is required when the change crosses an established boundary, changes a public contract, or depends on a material unresolved decision.

### Normal work

A concise plan may be implicit in the task brief. Do not force a separate approval round when the change is clear, bounded, reversible, and adequately testable. Stop if inspection reveals a higher risk than initially classified.

### Stop conditions

Stop and ask the owner when a missing decision could materially affect money, financial allocation, cash or bank balances, approval authority, member/customer rights, privacy, security, data retention, legal obligations, or irreversible history. State the exact decision needed and the safe options. Never invent a policy to keep implementation moving.

## 4. Implementation Controls

After the applicable design gate is satisfied, the implementation agent MUST:

- implement only the approved scope and preserve unrelated/user-owned work;
- follow existing project conventions and reuse established responsibilities;
- choose the simplest design that satisfies the contract;
- enforce business invariants at the strongest practical layer, not only in UI controls;
- enforce authorization server-side and at object/resource boundaries;
- use database constraints for durable uniqueness and integrity where practical;
- make multi-record business operations atomic where partial completion would be unsafe;
- make retry and duplicate behavior explicit for operations that may be repeated;
- preserve historical facts and accepted records; correct mistakes through auditable correction paths rather than silent mutation;
- handle missing, malformed, stale, inactive, unauthorized, and conflicting data safely;
- keep secrets and sensitive data out of source, logs, test fixtures, and user-visible errors;
- avoid unrelated refactors, speculative abstractions, dependencies, and scope expansion;
- update relevant documentation and handoff state as authorized.

Context managers, service-layer guards, UI restrictions, or application conventions are not equivalent to database constraints. Describe the actual protection boundary and its limitations.

## 5. Verification Design

Verification MUST be designed before implementation for Critical and High work. Tests must prove the required behavior and the relevant invariants, not merely exercise the happy path.

Select applicable cases from the following matrix:

| Concern | Verification examples |
| --- | --- |
| Normal behavior | Valid inputs, expected workflow, persisted result. |
| Boundaries | Minimum/maximum values, dates, rounding, empty or oversized input. |
| Invalid state | Missing, malformed, stale, inactive, incomplete, or inconsistent data. |
| Authorization | Anonymous, wrong role, inactive account, non-owner, cross-tenant/object access, privilege escalation. |
| Integrity | Uniqueness, foreign keys, immutable history, derived state, invariants across related records. |
| Idempotency | Repeated submission, retry after timeout, duplicate request, replay. |
| Concurrency | Competing writes, lock behavior, uniqueness races, stale reads, supported production database behavior. |
| Failure and rollback | Exceptions at each critical write boundary, audit failure, integration failure, transaction rollback, retry/recovery. |
| Bypass resistance | Direct service/model/queryset/admin/API paths that could bypass the intended rule. |
| Regression | Existing workflows, interfaces, migrations, and previously accepted behavior. |
| Operations | Backup/restore, deployment configuration, monitoring, diagnostics, and rollback where relevant. |

Not every row applies to every task. Mark material concerns **Not Applicable** with a reason rather than silently omitting them. Do not claim concurrency safety from SQLite-only tests when production uses a different database or locking model.

### Financial and record-integrity work

For work involving money or official records, explicitly define and test:

- authoritative source of each amount and status;
- invariants across records and ledgers;
- atomic write boundary and behavior if any step fails;
- duplicate/retry protection and database-enforced uniqueness;
- authorization for each state transition;
- mandatory audit behavior and what happens if audit persistence fails;
- correction, reversal, reconciliation, and recovery paths;
- production-database concurrency behavior;
- preservation of historical terms, identifiers, and posted records.

Use exact arithmetic/decimal representations appropriate to the domain. Never infer financial policy from UI behavior or sample data. A passing unit test does not replace database-level integrity or operational reconciliation evidence.

### Security-sensitive work

Explicitly inspect identity, authentication, authorization, object-level access, trust boundaries, CSRF, input/output handling, secret management, privacy, logging, dependency exposure, and abuse cases relevant to the change. UI hiding is not authorization.

## 6. Implementation Self-Review

Before handing work to TraceForge, the implementer MUST:

1. compare every contract requirement with the actual diff;
2. inspect all changed files and generated artifacts;
3. inspect migrations and schema drift;
4. inspect all write paths and alternate entry points for sensitive behavior;
5. run the planned tests and appropriate project checks;
6. review failures rather than suppressing or weakening tests to obtain a pass;
7. run whitespace/diff checks and inspect unintended changes;
8. update documentation and continuity artifacts within the authorized scope;
9. report exact branch, base commit, final commit, changed files, and validation evidence.

The implementer MUST distinguish **PASS**, **FAIL**, **BLOCKED**, **SKIPPED**, and **NOT RUN**. A command that was not executed is not a pass. A test that was skipped is not a pass. If the environment prevents verification, state the limitation and the exact next action required.

## 7. Independent Review and Acceptance

TraceForge reviews the actual resulting implementation, not only the agent's summary. Review against:

- the approved contract and requirement-to-test mapping;
- the approved design and explicit exclusions;
- repository conventions, architecture, and accepted decisions;
- security, data integrity, transaction, failure, and concurrency boundaries applicable to the risk;
- actual test output and environment;
- the [Engineering Review Checklist](../templates/Engineering%20Review%20Checklist.md).

Record findings by severity and identify the exact affected behavior or file. The implementer must resolve blocking findings and provide new evidence. Re-review the changed areas and any affected regression surface.

### Acceptance states

Use these states consistently:

- **NOT STARTED** - repository grounding and contract are incomplete.
- **DESIGN PENDING** - required preflight/design review has not passed.
- **APPROVED** - the applicable design gate passed; implementation may proceed within scope.
- **IMPLEMENTING** - authorized implementation is in progress.
- **VERIFICATION PENDING** - implementation is present; required checks are not complete.
- **REVIEW PENDING** - implementer verification is reported; independent review remains.
- **CHANGES REQUIRED** - one or more blocking findings remain.
- **ACCEPTED** - contract criteria and required verification/review are satisfied.
- **BLOCKED** - missing authority, unresolved policy, dependency, or environment prevents safe progress.

Do not use **ACCEPTED** to mean merged, deployed, or released. Those are separate lifecycle events with their own authority and verification.

### Release and operational acceptance

For Critical work, acceptance before merge/release includes an explicit operational check where the change affects live financial, security, or important business workflows. Confirm the target environment, migration sequence, backup/recovery assumptions, permissions, monitoring, and rollback or correction procedure. Production verification requires evidence from the actual deployed target; local tests and a successful deployment message are insufficient.

Merging, tagging, publishing, deployment, external communication, and destructive actions remain subject to explicit user authority and the project's release process.

## 8. Git and Change Isolation

Every contract MUST state the intended branch and base revision when Git is available.

Unless the user explicitly authorizes otherwise, the implementation agent MUST:

- work on the specified feature branch;
- not modify the default branch;
- not merge, tag, publish, deploy, or push unrelated work;
- preserve pre-existing uncommitted, untracked, stashed, or user-owned changes;
- stop if the requested base has moved or the working tree contains overlapping work that cannot be safely reconciled;
- keep commits focused and report exact SHAs;
- never rewrite shared history or force-push without explicit authorization.

A push to the requested feature branch may be included in the task authority when explicitly stated in the contract. It does not authorize a merge or release.

## 9. Documentation and Continuity

Update only the canonical owners affected by the change:

- requirements and current workflow: project documentation;
- accepted consequential architectural decisions: ADR;
- material debt: project debt record;
- released outcomes: changelog;
- current objective, partial work, blockers, validation, and next action: canonical session handoff;
- reusable cross-project lessons: Applied Knowledge, only after its evidence-maturity criteria are met.

Do not create duplicate records or update release/version metadata for an unreleased feature branch unless the task explicitly includes release preparation.

## 10. Completion Report

Every implementation handoff MUST report:

1. task, risk profile, and current acceptance state;
2. repository, branch, base commit, and final commit;
3. files changed and the purpose of each meaningful change;
4. requirements completed, deferred, or not implemented;
5. design deviations and their approval status;
6. data, security, authorization, transaction, and operational implications;
7. migrations and compatibility impact;
8. commands/checks with exact PASS/FAIL/BLOCKED/SKIPPED/NOT RUN status;
9. tests added and important untested limitations;
10. independent review findings and their disposition;
11. documentation and continuity updates;
12. next action and any owner decision required.

A concise report is preferred when the work is small. Completeness of evidence is mandatory; verbosity is not.

## Ownership

This document owns implementation gates, risk-proportionate controls, verification design, independent acceptance, and completion reporting.

- Conversation Workflow owns request classification and session progression.
- Engineering Judgment Framework owns how a decision is developed.
- Recommendation Contract owns the significant recommendation record.
- Architectural Challenge Protocol owns design invalidation.
- Engineering Review Checklist owns the final review prompts.
- Session Continuity owns resumable state.
- Project Workflow owns the project lifecycle and release/deployment integrity.

The protocol connects these owners; it does not duplicate their full content.
