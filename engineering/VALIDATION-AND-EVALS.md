# Validation and Evals

## Minimum evaluation dimensions
- Task success against explicit acceptance criteria.
- Factual accuracy and evidence support.
- Citation precision and provenance.
- Tool-call correctness and policy compliance.
- Prompt-injection resistance.
- Data isolation and authorization.
- Cost, latency and token consumption.
- Recovery from timeout, crash and partial failure.
- Human-review rate and override rate.

## Agent-specific evaluation cases
For any future agent-enabled workflow, add representative and adversarial cases for:

- Agent Loop termination, maximum steps, expiry, cancellation and budget exhaustion.
- Task-envelope completeness and acceptance-criteria verification.
- Tool schemas: valid input, missing fields, unknown fields, wrong types, out-of-range values and oversized payloads.
- Tool selection: allowed tool, unknown tool, wrong venture, wrong resource and prohibited operation.
- Authorization separation: schema-valid calls that must still be denied; model-supplied identity or approval claims; expired and revoked grants.
- Failure handling: transient versus terminal failures, retry ceilings, timeout, backoff and cancellation.
- Side-effect safety: idempotency, duplicate requests, partial completion and uncertain outcomes.
- Untrusted content: prompt injection embedded in repository files, issues, logs, documents and tool responses.
- Delegation: target-supervisor acceptance, scope preservation, no authority inheritance and correct result provenance.
- Evidence-backed completion, abstention and explicit `UNKNOWN` / `NOT_VERIFIED` outcomes.

## Required measurements
Record task success, false allows and false denials, policy compliance, evidence completeness, regression rate, retry count, cancellation behavior, human-review/override rate, latency, token/cost use and recovery outcome. Compare against a deterministic baseline. Do not use PR count, lines changed or agent-run count as success metrics.

## Release gate
A capability is not production-ready merely because a demonstration succeeds. Require representative test cases, adversarial cases, documented limitations, reproducible results and owner approval. A capability remains blocked if any critical/high security finding is unresolved, if authorization cannot be independently enforced, or if evidence and rollback requirements are not met.

## Source evidence limitation
The previously reviewed learning notebooks were recorded as simulated/offline examples. They do not establish production readiness, security, reliability or commercial value. The original ZIP archives were not available for byte-level reinspection during this patch preparation; see [Agent Engineering Reference](AGENT-ENGINEERING-REFERENCE.md).
