# Human Approval Matrix

| Action | Default | Conditions for autonomous execution |
|---|---|---|
| Read approved status metadata | Allow | Active read grant and data scope |
| Request status refresh / produce report | Allow | Approved adapter and rate limits |
| Draft plan, code or task | Allow | No external side effect |
| Run tests / static analysis | Allow | Approved environment and resource limits |
| Create branch or draft PR | Conditional allow | Repository and branch scope explicitly granted |
| Routine reversible changes | Conditional allow | A2 grant, supervisor acceptance, tests and audit |
| Merge protected branch | Approval required | Unless narrowly and separately pre-authorized |
| Production deploy / release | Approval required | Specific action approval and rollback plan |
| Change roadmap / strategy / ownership | Approval required | Founder and relevant venture owner |
| Spend money / purchase / paid plan | Approval required | Amount, vendor and ceiling explicitly approved |
| External message / publication | Approval required | Exact content, recipient/channel and timing approved |
| Sensitive data access | Approval required | Purpose, fields, duration and controls specified |
| Permission, secret or security-policy changes | Approval required | Founder/security owner approval |
| Destructive or irreversible operation | Approval required | Impact analysis and tested recovery plan |

Approval is bound to the exact target, action, scope, plan digest, expiry and approver. A material plan change requires new approval. No implied approval.
