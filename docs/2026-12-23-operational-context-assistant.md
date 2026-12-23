# Context-aware operational intelligence assistant
Status: CAPTURE-ONLY | P1 evaluation | Runtime: NOT_RUN | Incremental budget: R$0.

## Purpose
Inspired by the user-provided CRM assistant screenshot and discussion (23 Dec 2026). The screenshot illustrates screen awareness and claimed read-only account diagnostics; implementation was not independently verified. Build on existing observability and checkpoint contracts, not a generic chatbot or second orchestration engine.

## Proposed architecture
UI context (route, selected project/job, authorized user scope) -> read-only context resolver -> existing structured telemetry/checkpoint/artifact adapters -> deterministic diagnostic rules -> bounded model explanation -> evidence-linked answer. Treat logs, documents and page content as untrusted data, never instructions. Enforce server-side tenant/project authorization, redact secrets, minimize retention, and distinguish unavailable, stale, contradictory and verified data. No arbitrary shell/browser access or configuration changes by default. Separate any future write action behind explicit authorization, preview, audit and rollback.

## Biblr pilot questions
Why is my video not produced? Which stage consumes most tokens? Why was a thumbnail rejected? Is a free model alternative available? What was the last video's actual cost? What blocks publication? Which market has stronger demand evidence? What is implemented versus pending?
Read existing checkpoints, job state, logs, model availability, quota, cost ledger, artifacts, editorial decisions and market evidence where authorized. Never invent costs, progress or ETA; distinguish actual charges from estimates and free-tier availability from guarantees. Return status, observed timestamp, evidence references, blocker, next safe action and uncertainty. Progress derives from actual events: queued/running/blocked/failed/completed/unknown, heartbeat freshness and completed/total known steps; no fake percentages or background activity claims.

## Portfolio reuse
ICS: campaign/product/creative/CRM diagnostics and conversion evidence. AVP: cross-project checkpoints, cost and governance. PIA: source freshness, calculation and report provenance; no financial execution. Biblr is a proposed first validation target, not a roadmap change.

## Acceptance and sequencing
Audit current interfaces and open PRs first, especially AVP #49/#51/#52/#53 and Biblr current checkpoint. Compare deterministic status view versus model-assisted diagnosis on authorized fixtures: correct blocker identification, evidence coverage, freshness, false claims, abstention, cross-tenant denial, injection resistance, zero unauthorized writes, latency and cost per accepted diagnosis. Include missing logs, stale heartbeat, failed render, exhausted quota and conflicting records. Set thresholds before testing; reject if no measurable benefit. Start with existing read-only CLI/API and only then consider a contextual UI panel. No installation, paid API, runtime change or merge authorized; preserve WIP=1 and active MVP scope.
