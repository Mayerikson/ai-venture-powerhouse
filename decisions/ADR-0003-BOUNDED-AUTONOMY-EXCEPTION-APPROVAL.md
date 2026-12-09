# ADR-0003 — Bounded Autonomy with Exception-Based Approval

- **Status:** Accepted by Founder (2026-12-09)
- **Decision owner:** Mayerikson
- **Scope:** AI Venture Powerhouse and AI Venture Coordinator

## Context
The Founder wants the Coordinator to supervise Biblr, PIA and ICS and to carry out routine work without interrupting for every action, while retaining control over critical and out-of-scope changes.

## Decision
Adopt bounded autonomy with human approval only for critical actions or actions outside active permissions. The Coordinator may execute a task without per-task approval only when an active, explicit, venture-specific grant covers the principal, action, resource, data, tools, environment and limits. The target supervisor must accept delegated work.

## Guardrails
- Deny by default; no grant means no execution.
- No self-authorization or privilege escalation.
- Biblr, PIA and ICS permissions remain isolated.
- Critical actions remain approval-gated.
- Tool/API layer enforces policy independently of model prompts.
- All actions are auditable; autonomous writes require tests and rollback.
- Approval is bound to exact plan; material changes invalidate it.

## Consequences
Routine work can proceed with less friction. The system requires policy-as-code, identity management, approval service, audit infrastructure and disciplined grant lifecycle. Initial rollout remains read-only, followed by sandbox and controlled PR operations.
