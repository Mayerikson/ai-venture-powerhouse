# Blackbox and operational intelligence

Date: 2026-12-23 | P1 | CAPTURE-ONLY

References: Dario OS screenshot, Naina Chaturvedi Blackbox (23 Dec), https://opentelemetry.io/, https://github.com/langfuse/langfuse, https://github.com/Arize-ai/phoenix. Reported tau-bench sample: 278/460 successes, 3274 tool calls; not reproduced. Complement #55/#52/#53. Distinguish source facts, inference, stale/unverified state and proposed actions; show source/time and heartbeat scope. Audit existing telemetry before adding dependencies. Correlate run IDs, spans, tool outcomes, model versions, cost, latency and acceptance evidence; detect semantic failure despite HTTP success. Redact secrets and personal data, restrict retention/access. Replay recorded responses in isolated fixtures, never repeat external side effects. Evaluate root-cause time, replay fidelity, trace coverage and overhead. Consider Verified ZDR and action-scoped credentials only after terms and threat-model review.

## Governance and acceptance
Preserve active checkpoints, WIP=1 and incremental budget R$0. Source claims from supplied materials are not independently verified; repository overlap, licenses, versions and actual viability remain pending. Before implementation, audit existing interfaces, establish baseline and measurable acceptance thresholds, document risks, rollback and owner authorization. Reject duplication or no measurable benefit. No private messages, personal identifiers, credentials, proprietary source, new dependencies or runtime changes. Runtime tests: NOT_RUN. No merge or implementation authorized.
