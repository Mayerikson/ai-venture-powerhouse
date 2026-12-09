# Supervision Protocol

## Reporting cycle
The cadence is configurable and must be agreed with the Founder. Initial pilot recommendation: daily status refresh when work is active, plus a weekly portfolio review. Event-driven updates are required for critical blockers, failed gates, security incidents and approval requests.

## Supervisor report
Each supervisor submits:
- venture_id, supervisor_id, report_id
- generated_at, reporting_period, status_freshness
- current_objective and milestone
- progress_summary and evidence_refs
- next_actions and target_dates
- blockers and dependencies
- risks with severity, likelihood and mitigation
- tests: passed, failed, not_run, with evidence references
- cost: actual, estimate, currency, measurement period
- decisions_required and requested_by
- opportunities_for_cross_venture_reuse

## AVC processing
1. Authenticate sender and validate schema.
2. Check timestamp and freshness.
3. Preserve source report unchanged.
4. Compare with prior report and approved commitments.
5. Detect contradictions, missing evidence and cross-venture dependencies.
6. Produce findings and recommendations.
7. Escalate decisions outside AVC authority.
8. Record actions and outcomes in the audit log.

## Stale or missing reports
Never infer a healthy status from silence. Mark UNKNOWN or STALE, show last successful update and escalate according to the agreed policy.
