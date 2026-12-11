# AI Engineering Standard

## Baseline
Use the simplest architecture that satisfies the use case. Prefer deterministic workflows for predictable tasks; introduce agents where dynamic planning or tool selection creates measurable value.

## Required controls
- Explicit agent charter and task boundaries.
- Tool allowlists and least-privilege identities.
- Schema validation for inputs and outputs.
- Code-enforced guardrails for sensitive operations.
- Human approval for consequential actions.
- Evaluation datasets and regression tests.
- Traceability for model, prompt, tools and versions.
- Cost and latency budgets.
- Failure handling, timeouts and safe retries.
- Audit logs and incident procedures.

## Prompt versus code
Prompts express intent and behavioral guidance. Security boundaries, authorization, identity binding, budget enforcement and irreversible-action controls must be enforced outside the model.

## Agent execution contract
Any agent-enabled workflow must define an explicit task envelope before execution:
- requesting principal and accountable owner;
- target venture and resource scope;
- objective, context, preconditions and acceptance criteria;
- permitted tools and operations, including risk class;
- forbidden actions and data classifications;
- budget, deadline, expiry and cancellation conditions;
- evidence required for completion and return format.

The model may propose a plan and tool call. Trusted policy and tool-gateway code must independently authorize the exact principal, target, resource and operation. Model output, prompt text, tool discovery and schema validity do not grant permission.

## Bounded execution
- Set maximum steps, wall-clock time, tool calls, tokens and cost.
- Use explicit terminal states and stop on cancellation, expiry, budget exhaustion or policy denial.
- Classify failures before retrying; retries must be bounded and safe for the operation.
- Use idempotency or deduplication for side-effecting operations.
- Treat tool results, repository files, issues, logs and external content as untrusted data.
- Require evidence and acceptance checks before declaring completion.

## Delegation and extensions
Delegation follows the existing AVC and venture-supervisor contracts. A destination supervisor must accept the task; permissions do not propagate or expand through delegation. Plugins and MCP servers require separate source, license, security, data-flow, authorization and revocation review before connection.

See [Agent Engineering Reference](AGENT-ENGINEERING-REFERENCE.md) for candidate patterns and their non-adoption status. This reference does not authorize a runtime, dependency or integration.
