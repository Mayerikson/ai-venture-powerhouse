# Authorization Policy — Bounded Autonomy

## 1. Security model
Use least privilege, deny by default, separation of duties and explicit scope. Authorization is enforced in code at the tool/API boundary; prompts and agent reasoning are not security controls.

## 2. Grant structure
Each grant must include: unique `authorization_id`; approving Founder; principal/agent identity; target venture; permitted action classes; resource/repository allowlist; data classification; tool allowlist; environment; risk ceiling; spend/token ceiling; rate limits; expiry; approval requirements; audit destination; revocation procedure. Grants are time-bounded and versioned.

## 3. Policy outcomes
- `ALLOW`: exact match to active grant and all limits satisfied.
- `REQUIRE_APPROVAL`: critical action, out-of-scope request, higher risk, sensitive data or policy exception. Execution pauses pending explicit approval.
- `DENY`: prohibited action, invalid identity, expired/revoked grant, unavailable audit, exceeded hard limit or attempted privilege escalation.

## 4. Approval by exception
Routine pre-authorized tasks do not require individual approval. Human approval is required for critical actions and anything outside the active grant. Approval must bind to a specific action digest/plan, target, scope, expected effects, rollback plan, approver and expiry. Material changes to the plan invalidate approval and require re-evaluation.

## 5. Cross-venture isolation
A grant for Biblr does not authorize PIA or ICS. The Coordinator may route tasks across ventures only through each target's own grant and supervisor acceptance. No implicit shared data access.

## 6. Critical actions
Production deploy/release; protected-branch merge unless explicitly delegated; destructive migrations/deletions; external publication or messaging; financial transactions/purchases; paid subscriptions; legal/contractual commitments; access to restricted customer/personal/financial data; secret or permission changes; roadmap/strategy/resource commitments.

## 7. Revocation and incident response
Founder or designated security owner can revoke a grant immediately. On suspected compromise, stop writes, revoke credentials/tokens at source, preserve audit evidence, notify the Founder and require reauthorization before resuming.

## 8. Audit requirements
Log authorization decision, policy version, principal, task/correlation IDs, target, tool/action, timestamp, inputs/outputs or secure references, cost, result, evidence and approval reference. Never log raw secrets. Audit records must be tamper-evident and access-controlled.
