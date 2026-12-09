# Technical Implementation Plan — AI Venture Coordinator

## Objective
Connect the independent Biblr, PIA and ICS supervisors to a central Coordinator with bounded autonomy and exception-based human approval, without consolidating venture codebases or granting unrestricted cross-venture access.

## Target components
1. **Coordinator runtime:** receives Founder requests, classifies tasks, plans and coordinates supervisors.
2. **Supervisor adapters:** authenticated API/MCP interfaces for each venture; begin read-only.
3. **Agent registry:** identities, capabilities, owner, venture, health and supported contract versions.
4. **Communication gateway:** authenticated, schema-validated messages; correlation IDs, replay protection and timeouts.
5. **Authorization service:** policy-as-code decision point (`ALLOW`, `REQUIRE_APPROVAL`, `DENY`) and scoped grants.
6. **Tool gateway:** enforcement point; injects authenticated principal and resource scope, never trusts model-supplied identity.
7. **Approval service:** approval UI/API bound to exact action plan and digest; expires and invalidates on material changes.
8. **Task orchestrator:** queues, retries, checkpoints, idempotency and cancellation.
9. **Audit/observability:** append-only/tamper-evident action ledger, traces, metrics, costs and alerts.
10. **Evaluation harness:** policy compliance, task quality, regressions, prompt-injection resistance and cost tests.

## Phased rollout
### Phase 0 — Documentation and inventory
- Freeze this charter, authorization policy, task envelope and ADR.
- Confirm canonical repositories, owners, default branches, environments and supervisor endpoints.
- Inventory current agent capabilities, data classifications and tool permissions.
- No agent writes enabled.

### Phase 1 — Read-only connectivity
- Implement supervisor status contracts and authenticated adapters.
- Validate identity, schema, timestamps, provenance and freshness.
- Add registry and communication gateway.
- Test isolation: each supervisor exposes only its own approved metadata.

### Phase 2 — Authorization and audit foundation
- Implement grants, policy evaluation, revocation and approval workflow.
- Enforce checks at every tool/API boundary.
- Add immutable/tamper-evident audit records and secret redaction.
- Test expired grants, wrong venture, tool escalation, prompt injection and unavailable audit service.

### Phase 3 — Sandbox bounded execution
- Permit A1/A2 tasks only in sandbox and allowlisted branches.
- Require supervisor acceptance, resource ceilings, idempotency and rollback.
- Generate diffs and draft PRs; no automatic merge or production deploy.
- Run evaluation suite and human red-team review.

### Phase 4 — Controlled repository operations
- Enable narrowly scoped branch/PR writes per venture after separate grant approval.
- Require CI, tests, code-owner review and audit evidence.
- Keep production deploy, spending, external publication and destructive actions approval-gated.

### Phase 5 — Expansion by evidence
- Review reliability, false allows/denials, incident rate, cost and task success.
- Expand one action class and one venture at a time.
- Record every material policy change in an ADR and versioned grant.

## Minimum acceptance criteria
- No cross-venture access without target-specific grant.
- 100% of tool calls produce an authorization decision and audit event.
- Expired/revoked grants fail closed.
- Agent cannot change its own grant or bypass tool gateway.
- Approval binds to exact action plan; modified plan is re-approved.
- Critical actions never execute without required approval.
- All autonomous writes are attributable, bounded, tested and reversible.
- Secrets are absent from repository, prompts, logs and artifacts.

## Operational prerequisites
Use separate service identities per venture; short-lived credentials; secret manager; TLS; environment separation; protected branches; CI; rate/cost limits; backup and recovery. Do not share personal access tokens among agents.

## Out of scope for this documentation update
This plan does not claim that agents are connected, credentials provisioned, endpoints deployed, permissions granted or execution tested. Those are subsequent implementation tasks.
