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

## External reference
Batente-Harness is an external reference for study, not an approved dependency. Assess its architecture, license, security posture and maintenance before adopting any component. Do not import its runtime or bundled assets by default.

## Safety rule
No model-generated instruction may override code-enforced authorization or policy.
