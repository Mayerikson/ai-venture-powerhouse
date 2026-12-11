# AI Engineering Harness

## Purpose
Define the institutional harness around model execution: context, tools, policy, evaluation, state, observability and approval.

## Required layers
1. Identity and request authentication.
2. Task specification and context assembly.
3. Tool registry with typed schemas and risk classes.
4. Policy engine: allow, require approval, deny.
5. Execution runtime with budgets, timeouts and checkpoints.
6. Evidence and citation validation.
7. Evaluation and regression harness.
8. Audit and observability.

## Execution lifecycle
A future agent-enabled task should follow a bounded lifecycle:

1. Authenticate the requester and resolve the accountable owner.
2. Validate the task envelope, target venture, resource scope and expiry.
3. Assemble only context the principal is authorized to access.
4. Propose a plan within the declared tool registry.
5. Evaluate each exact operation through policy before execution.
6. Execute with budgets, timeouts, idempotency and checkpoints.
7. Validate the result and required evidence.
8. Stop, return a terminal state and emit an auditable record.

The model cannot choose or modify its own identity, grant, policy, resource scope or budget. A policy denial is terminal for that operation. A scheduled trigger must re-check current authorization and does not renew an expired grant. Delegated tasks require target-supervisor acceptance and do not inherit additional permissions.

## External reference
Batente-Harness is an external reference for study, not an approved dependency. Assess its architecture, license, security posture and maintenance before adopting any component. Do not import its runtime or bundled assets by default.

Owner-provided agent-learning packages are cataloged in [Agent Engineering Reference](AGENT-ENGINEERING-REFERENCE.md). Their notebook examples were previously recorded as simulated/offline; this is not production validation. Hermes Agent, Cron, subagents, plugins and MCP are not adopted by this document.

## Safety rule
No model-generated instruction may override code-enforced authorization or policy.
