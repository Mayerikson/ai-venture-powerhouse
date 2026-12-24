# Supervision Protocol

## Mandatory focus preflight

Before accepting, planning, delegating or starting any work, the supervisor MUST read:

1. `portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md`
2. `portfolio/active-delivery.yml`
3. the latest owner-approved priority record and target venture's canonical roadmap.

Portfolio delivery WIP is **1**. The active delivery retains the slot when ACTIVE, WAITING_EXTERNAL or BLOCKED. A new idea, research result, request for an assessment or agent recommendation does not change focus.

Classify every request as:
- `IN-SCOPE`: necessary to complete the active delivery.
- `CAPTURE-ONLY`: preserve as a future idea; do not implement or create an issue/branch/PR.
- `URGENT-EXCEPTION`: immediate security incident, data loss/corruption, production outage or legal/compliance risk; escalate and limit work to necessary response.
- `OWNER-REPRIORITIZATION`: explicit Founder decision to pause/replace the active delivery, with trade-off recorded.

If CAPTURE-ONLY, tell the Founder briefly that the idea is preserved and return to the active delivery. Do not turn a question or brainstorm into a task. Only the Founder can change the active delivery. Follow the exact process in the Focus Lock policy.

## Reporting cycle

The cadence is configurable and must be agreed with the Founder. Initial pilot recommendation: daily status refresh when work is active, plus a weekly portfolio review. Event-driven updates are required for critical blockers, failed gates, security incidents and approval requests.

## Supervisor report

Each supervisor submits:
- venture_id, supervisor_id, report_id
- generated_at, reporting_period, status_freshness
- active_delivery_id and focus_classification
- current_objective and milestone
- progress_summary and evidence_refs
- next_actions and target_dates
- blockers and dependencies
- risks with severity, likelihood and mitigation
- tests: passed, failed, not_run, with evidence references
- cost: actual, estimate, currency, measurement period
- decisions_required and requested_by
- opportunities_for_cross_venture_reuse (capture-only unless owner-approved)

## AVC processing

1. Authenticate sender and validate schema.
2. Read the current active-delivery record and validate the task's focus classification.
3. Check timestamp and freshness.
4. Preserve source report unchanged.
5. Compare with prior report and approved commitments.
6. Detect contradictions, missing evidence, scope drift and cross-venture dependencies.
7. Reject/defer unrelated work; preserve useful ideas in the parking lot.
8. Produce findings and recommendations.
9. Escalate decisions outside AVC authority.
10. Record actions and outcomes in the audit log.

## Stale or missing reports

Never infer a healthy status from silence. Mark UNKNOWN or STALE, show last successful update and escalate according to the agreed policy.

## Required response on scope drift

Use a concise response: “This is outside the active delivery [ID]. I will preserve it as CAPTURED without opening implementation work. The active priority remains [delivery]. We return to this idea after acceptance, unless the Founder explicitly reprioritizes.”
