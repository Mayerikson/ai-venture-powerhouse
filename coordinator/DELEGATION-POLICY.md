# Delegation and Bounded Autonomy Policy

## Policy rule
The AVC operates under bounded autonomy with human approval by exception. It may execute only task classes explicitly pre-authorized by the Founder and accepted by the target venture supervisor. Default decision is **deny** when scope or risk is unclear.

## Mandatory task envelope
Every delegated task carries: `task_id`, `correlation_id`, requesting principal, target venture/supervisor, objective, scope, exclusions, allowed tools, repository/resource allowlist, data classification, risk tier, acceptance criteria, evidence requirements, owner, deadline, retry/timeout limits, cost/token ceiling, reversibility, authorization ID and policy version.

## Execution flow
1. AVC classifies the request and constructs the task envelope.
2. Policy engine evaluates identity, grant, scope, risk, limits and expiry.
3. If allowed, AVC delegates; target supervisor accepts or rejects.
4. Supervisor delegates to specialist agents under local controls.
5. Tools enforce authorization independently of model prompts.
6. Results, diffs, test evidence and costs are recorded.
7. AVC checks acceptance criteria and reports completion or escalates.

## Autonomy classes
- **A0 — Observe:** read approved metadata and report.
- **A1 — Prepare:** draft plans, code changes or PRs without merging or deployment.
- **A2 — Execute bounded:** perform allowlisted, reversible routine actions in sandbox/non-production or approved branches.
- **A3 — Critical:** production, money, publication, external commitments, sensitive data, destructive changes or permission changes; requires explicit human approval.

A0-A2 are not blanket permissions: each still requires a matching grant. A3 is approval-gated.

## Mandatory escalation
Escalate when scope is exceeded, policy is ambiguous, tests fail, evidence is missing, cost/time limits are reached, a security signal appears, the supervisor rejects the task, or an action becomes less reversible than planned. Stop further writes on escalation.

## No implied approval
Silence, previous approvals for different tasks, task completion suggestions from agents and successful authentication do not constitute authorization.
