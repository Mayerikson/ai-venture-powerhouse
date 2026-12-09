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
