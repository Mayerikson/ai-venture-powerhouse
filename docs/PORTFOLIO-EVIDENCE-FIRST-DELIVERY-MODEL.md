# Evidence-First Delivery Model — Portfolio 2027

**Reference date:** 2026-12-15  
**Status:** Operating proposal for owner review; documentation only  
**Scope:** ICS, Biblr, PIA and AVP  
**Related records:** `PORTFOLIO-INNOVATION-REVIEW-2027-SECOND-BATCH.md`, `PORTFOLIO-INNOVATION-REVIEW-2027-THIRD-BATCH.md`, and the current portfolio priority decision.

## 1. Purpose

Improve delivery value without interrupting work already in progress or creating a new methodology project.

The six guiding principles are:

- Less new architecture.
- Fewer new tools.
- More homologation.
- More real demonstrations.
- More commercial validation.
- More completed deliveries.

These principles are a filter for new work, not an instruction to stop current execution, reduce the approved project scope, or postpone an already authorized milestone.

**Immediate constraint:** do not create a new platform, runtime, integration, recurring ceremony, migration or tool adoption solely to implement this model. Record ideas and evidence in the owning repository; implementation remains subject to the existing owner-approval and project gates.

## 2. How to apply the principles

### 2.1 Architecture: require a demonstrated reason

Before proposing a new service, abstraction, database, agent, queue or subsystem, record:

1. The concrete defect, limitation or risk in the current implementation.
2. Evidence that the existing architecture cannot meet the acceptance criterion.
3. The smallest change that resolves the problem.
4. Operational, security, migration and rollback consequences.
5. Why a simpler change inside the existing project is insufficient.

Architecture work is justified when it removes a demonstrated blocker or addresses a material security, reliability, data-integrity or scale risk. A novel pattern or interesting technology is not sufficient by itself.

### 2.2 Tools: adopt only against a requirement

A tool proposal must identify:

- The task that cannot be handled adequately by the current stack.
- The measurable capability gap.
- License, cost, data-access and maintenance implications.
- A bounded test with a success criterion.
- The removal path if the test does not prove value.

Prefer existing dependencies and capabilities. Do not add a tool just because it is popular, agent-compatible or present in a research report. A read-only experiment must remain read-only unless a separate authorization explicitly changes that boundary.

### 2.3 Homologation: test the acceptance path, not just the code

For each delivery, distinguish:

- **Automated verification:** tests, lint, type checks, builds and CI.
- **Integration verification:** persistence, restart, backup/restore, permissions, failure handling and real infrastructure where required.
- **Demonstration:** an observable end-to-end scenario using synthetic or authorized data.
- **Operational acceptance:** the actual environment, users, access controls, recovery and support expectations.
- **Commercial acceptance:** evidence that a real intended user has the problem and values the proposed outcome.

A passing unit-test suite is not proof of production readiness. A successful demonstration is not proof of market demand. Report each gate separately as PASS, PARTIAL, BLOCKED or NOT RUN, with the exact evidence and limitations.

### 2.4 Demonstrations: show a complete user outcome

Prefer one small, reproducible end-to-end demonstration over several unfinished feature branches.

A demonstration record should include:

- The user/problem and intended outcome.
- The exact repository commit or build tested.
- The scenario and data classification.
- Steps performed and expected result.
- Screenshots, logs or test artifacts where useful.
- Failures, limitations and manual steps.
- Reviewer and acceptance decision.

Never use synthetic data to imply customer adoption, external-provider validation or real-world performance.

### 2.5 Commercial validation: test demand before productizing

For a commercial hypothesis:

1. Identify one target user segment and one specific problem.
2. Describe the outcome in language the user understands.
3. Present a manual or existing-product-assisted offer before building a new module.
4. Record actual conversations, objections, requested outcomes and willingness-to-pay evidence.
5. Separate stated interest from a paid commitment, repeat use or measurable conversion.
6. Decide to continue, change the offer, defer or stop.

Do not report hypothetical revenue, assumed conversion or untested willingness to pay as results. Set sample size, time window and decision threshold before each experiment; do not invent universal targets for all projects.

### 2.6 Completed delivery: close the loop

A work item is complete only when:

- Its acceptance criteria are met.
- Relevant automated and integration checks have passed, or exceptions are explicitly documented.
- A user-visible demonstration or an evidence-based reason why one is not applicable exists.
- Documentation and handoff are updated.
- Known limitations and rollback/recovery steps are recorded.
- The owner or designated reviewer has accepted the result.

A merged PR, passing CI or completed coding session alone does not establish user or commercial acceptance.

## 3. Lightweight idea-intake record

New ideas may be documented without becoming implementation commitments. Use this record:

| Field | Required content |
|---|---|
| Problem | Who experiences what difficulty? |
| Evidence | Observation, test, user feedback or source; label assumptions |
| Expected value | User, technical, operational or commercial benefit |
| Existing capability | What can the current system already do? |
| Proposed smallest test | The cheapest reversible way to disprove or support the idea |
| Cost and risk | Time, maintenance, security, privacy, provider and licensing implications |
| Acceptance criterion | Observable result that would justify proceeding |
| Disposition | Record only, experiment later, approved, rejected or blocked |
| Owner approval | Explicit decision and date before implementation |

Keep speculative ideas in the relevant innovation review or backlog. Do not open implementation PRs for them until the acceptance criterion, owner approval and repository fit are clear.

## 4. Project-specific application

### ICS — active P0

**Near-term emphasis:** complete the current Opportunity Radar MVP review and homologation before expanding its feature surface.

- Demonstrate the eight-page local/offline workflow end to end with synthetic data.
- Check desktop and mobile usability in a real browser; the current offline report explicitly says visual browser/mobile smoke was not run.
- Reconcile the branch/base relationship and review PR #49 independently from the authorization hardening in PR #44.
- Keep external research, inference, commercial APIs and LIVE01 disabled until their separate authorization and validation gates are satisfied.
- For commercial validation, test whether a defined affiliate/operator segment values an evidence-backed opportunity brief. Start manually; do not build a new SaaS surface before demand is observed.
- Keep experimental signal detection separate from the official Opportunity Radar score until independently evaluated and approved.

**Evidence of progress:** reproducible workflow, reviewed PRs, observed user task completion and documented commercial feedback—not feature count alone.

### Biblr — queued P1

**Near-term emphasis:** protect the first complete episode milestone.

- Do not add a new editorial platform or research subsystem to the critical path.
- Demonstrate the existing pipeline on the approved first-episode sample and then the complete episode.
- Verify source provenance, asset rights, consent, voice, synchronization, captions and quality gates.
- Preserve human editorial approval and distinguish technical render success from editorial acceptance and publication authorization.
- Revisit source-integrity automation only after the first episode or when a documented source-integrity defect blocks it.

**Evidence of progress:** a reproducible, reviewed episode and complete rights/provenance records.

### PIA — controlled freeze pending S0–S2 acceptance

**Near-term emphasis:** resolve the real PostgreSQL 17 S0–S2 acceptance gate.

- Do not add prediction modules, dashboards, schema or new integrations before the existing gate is accepted.
- Reproduce and diagnose the failing PostgreSQL candidate check on the exact candidate SHA.
- Record database version, migration state, commands, sanitized logs and criterion-by-criterion results.
- Verify backup/restore, authorization denials, atomicity, persistence, restart and recovery as required by the existing S0–S2 plan.
- Keep the Recommendation Calibration Ledger as a manual proposal only; do not implement a schema or runtime change now.

**Evidence of progress:** successful, reproducible PostgreSQL acceptance and explicit owner decision—not additional modules.

### AVP — governance and portfolio coordination

**Near-term emphasis:** make decisions and evidence visible without becoming a fifth product runtime.

- Maintain the canonical portfolio priorities, decision records and innovation reviews.
- Track each venture's current gate, evidence, blockers and next owner decision.
- Use read-only reporting where already authorized; do not imply that the AVC is connected to project repositories or can execute external actions unless that integration is implemented and verified.
- Keep software supply-chain assurance as a bounded, read-only proposal pending explicit approval; do not install scanners or trigger repository-wide changes under this document.
- Avoid duplicating venture-specific backlogs or moving their source of truth into AVP.

**Evidence of progress:** current, traceable portfolio status and explicit decisions with clear authority boundaries.

## 5. Review cadence without new ceremony

Use the existing portfolio review and project workflows. Do not introduce mandatory daily meetings or a new sprint framework.

At the existing weekly portfolio review, answer:

1. What was actually completed since the previous review?
2. What evidence supports that completion?
3. Which acceptance or operational gate remains blocked?
4. What did a real user, operator or reviewer demonstrate or report?
5. Which new idea should be recorded, deferred or rejected?
6. What is the single most important next decision for each active project?

A short review is sufficient. Do not create status activity when no new evidence or decision exists.

## 6. Decision and safety boundaries

- This document does not change the approved 2027 priority order, project roadmaps, milestones, PR states or existing owner decisions.
- It does not authorize merges, deployments, publication, external API calls, purchases, scans, migrations, new dependencies or access to private data.
- It does not suspend or reprioritize work already authorized in the owning project.
- Existing security, privacy, licensing, budget and human-approval policies remain controlling.
- Project-specific implementation details and acceptance criteria remain in their canonical repositories.
- Any conflict between this proposal and an approved project decision must be resolved by the owner; this proposal does not override that decision.

## 7. Proposed success indicators

Use only indicators that can be backed by evidence:

- Share of completed work items with acceptance evidence.
- Number of blocked gates with a named cause and next decision.
- Demonstrations completed and accepted by the intended reviewer.
- Commercial experiments with recorded user behavior and explicit outcomes.
- New tools or architecture proposals rejected/deferred because the current stack was sufficient.
- Rework caused by unclear acceptance criteria or missing validation.

Do not optimize for PR count, commit count, number of tools, lines of code or features shipped in isolation.

## 8. Review requested

Owner review is requested for the proposed operating guidance. Until accepted, it is a documentation proposal only. The existing project execution and authorization decisions remain unchanged.
