# Portfolio Innovation Review 2027 — Perplexity assessment

**Date:** 2026-12-15  
**Status:** research synthesis and recommendations; not an implementation authorization  
**Source:** owner-provided Perplexity report, “Portfolio Innovation Intelligence — 2027”  
**Institutional owner:** AI Venture Powerhouse (AVP)

## 1. Executive decision

The report reviewed 14 ideas. The portfolio should not turn them into 14 new workstreams. Repository inspection shows that several recommendations already exist as standards, plans, metrics or governance requirements.

The practical direction is:

1. Keep the current delivery milestones protected: ICS Opportunity Radar local/offline MVP homologation; Biblr first complete episode; PIA real-PostgreSQL validation and its current vertical slice; AVP local/read-only institutional foundation.
2. Reuse existing standards before creating new systems.
3. Start only small, measurable, low-cost pilots that do not interrupt those milestones.
4. Keep each venture's canonical data, code, backlog and runtime independent. Share concepts and sanitized schemas, not databases or raw project data.
5. Do not create new dashboards, agents, databases, model routers, scraping systems or paid infrastructure based on this report alone.

This document records recommendations. It does not approve implementation, budget, new integrations, permissions, or changes to any venture roadmap.

## 2. Repository fit review

The following existing documents were inspected on 2026-12-15.

### PIA — Portfolio Intelligence Agent

- `docs/operations/EVALUATION.md`: already defines evaluation cases, fixtures, rubrics, versioned baselines, human review, adversarial tests, citation evaluation, cost and latency, and release blockers.
- `docs/operations/OBSERVABILITY.md`: already lists cost per task, latency, token/cost use, freshness, time-to-triage, provenance and policy metrics.
- `docs/governance/SECURITY-PRIVACY.md`: already establishes project separation, classification, deny-by-default sharing, sanitization and privacy controls.
- `README.md`: says the PIA is not yet an operational MVP and PostgreSQL-backed validation of S0–S2 remains pending.

**Implication:** do not create a second evaluation or observability subsystem. The next useful step is to validate the existing PIA foundation against its actual database and current milestone.

### ICS — Intelligence Commerce Studio

- `docs/AI-GOVERNANCE.md`: already requires bounded execution budgets, provider/model controls, benchmarks, human oversight and prompt-injection controls.
- `docs/OBSERVABILITY-STANDARD.md`: already specifies `run_id`, tokens, cost, duration, cost per task/asset, alerts and privacy controls.
- `docs/EVALUATION-STANDARD.md`: already defines task-specific eval cases, rubrics, metrics, model/prompt/dataset versioning and regression gates.
- `README.md`: prioritizes the internal affiliate/commercial pilot and states that live marketplace connectors and end-to-end flow are not yet complete.

**Implication:** do not add a FinOps dashboard or a second eval framework now. Finish homologating the current Opportunity Radar local/offline MVP before expanding scope.

### AVP — AI Venture Powerhouse

- `engineering/AI-ENGINEERING-HARNESS.md`: already defines identity, task/context, tool registry, policy, bounded execution, evidence validation, evaluation, audit and observability.
- `engineering/VALIDATION-AND-EVALS.md`: already requires task success, factual support, citations, policy compliance, injection resistance, isolation, cost, latency, recovery and owner approval.
- `engineering/AI-ENGINEERING-STANDARD.md`: already requires evaluation datasets, regression tests, traceability, cost/latency budgets, failure handling and audit.
- `governance/AUTHORIZATION-POLICY.md`: already includes data classification in grants and denies by default across ventures.

**Implication:** the proposed quality-first principle and basic AI harness are not greenfield work. Improve adoption of existing standards; do not create a new software factory or autonomous agent platform.

### Biblr

- `README.md`: explicitly protects the first complete 8–15 minute episode as the current priority and freezes unrelated new product fronts unless they unblock that delivery.
- The Perplexity report states that Biblr already has per-run budgets, caching, idempotency and retry limits. That claim was not independently verified in this repository-fit pass and must be checked against the active implementation before being treated as complete.

**Implication:** do not introduce a wiki, model-distillation project, voice product or cross-platform automation before the first episode is homologated and published.

## 3. Disposition of the 14 ideas

Classification is a portfolio recommendation, not an authorization.

| # | Idea | Perplexity class | Portfolio disposition |
|---|---|---|---|
| 1 | MTTSI / time-to-source and decision provenance | A | **Pilot manually.** Record only 10 consequential decisions with three timestamps: question opened, source validated, decision made. Use existing PIA/ICS evidence and decision records. No new panel or database. |
| 2 | AI cost governance / cost per accepted task | A | **Reuse and measure.** Check actual log coverage in ICS and Biblr; add missing fields only inside the owning project. Measure cost per task accepted, not tokens alone. No central FinOps product or dashboard now. |
| 3 | Data classification and model routing | A | **Policy first.** Propose a four-level vocabulary (public, internal, confidential, restricted) mapped to existing project policies and authorization grants. Human classification first; no automatic model routing yet. |
| 4 | Knowledge capture / LLM Wiki | C | **Defer.** Biblr already has extensive Markdown documentation and must finish the first episode. PIA already has a knowledge model. Revisit only when a measured context-loss problem remains. |
| 5 | Minimal AI evaluation harness | B | **Reuse existing evals; align later.** PIA, ICS and AVP already have evaluation standards. After current milestones, define a portable case-file convention if it removes real duplication. Keep test execution and datasets in each repo. |
| 6 | Quality-first software engineering | A | **Already substantially specified.** Apply existing AVP/venture engineering standards. Do not add duplicate checklists or gates that delay low-risk work. |
| 7 | Supervised coding agents | C | **Read-only pilot only, later.** PIA/AVP already specify bounded, approval-gated engineering intelligence. No write permissions, commits, PR creation or auto-merge without a separate authorization. |
| 8 | Shadow traffic for migrations | D | **Defer.** No current runtime migration justifies the complexity. Reassess only when a concrete migration is approved. |
| 9 | Local models / DistillKit / distillation | D | **Defer.** Biblr is already model-portable according to its project strategy. Measure cost and quality per task before GPU spending or distillation experiments. |
| 10 | Scraping and external enrichment | C/E | **Keep APIs first.** Only public sources where terms and law permit. Do not scrape authenticated marketplace panels, bypass controls or use scraping as a substitute for an unavailable affiliate API. |
| 11 | Tolaria / Paperless-ngx | D | **Defer.** Existing Markdown/Git and PIA knowledge architecture are sufficient until document volume or OCR becomes a measured bottleneck. |
| 12 | Listmonk / Voice Studio / dubbing | D | **Defer.** Biblr already has a narration pipeline; ICS does not yet have a validated audience/offer for a new email stack. |
| 13 | Open-source consulting as a side business | E | **Do not start now.** This is a separate business with sales and support obligations, not a capability required by the four projects. |
| 14 | Antares / dedicated security research agent | D | **Defer.** Continue using existing security standards and tests. Reassess only if a specific threat or audit gap justifies it. |

## 4. Recommended near-term actions

### P0 — Protect current delivery

- **ICS:** complete independent review, browser/mobile visual verification, Windows 10 validation and branch reconciliation for the Opportunity Radar local/offline MVP before merge or cloud work.
- **Biblr:** keep the first complete episode as the protected milestone.
- **PIA:** complete the already-planned real PostgreSQL validation; do not start S3 or private connectors.
- **AVP:** keep the local foundation and read-only-first governance boundaries; no new autonomous execution.

### P1 — Low-cost pilots that do not change architecture

1. **MTTSI manual sample:** capture 10 important decisions in the existing weekly portfolio review. Fields: decision ID, question timestamp, source-found timestamp, source-validated timestamp, decision timestamp, source reference and outcome. Report median and range; do not set a target before baseline exists.
2. **Cost telemetry audit:** inspect current run logs in ICS and Biblr. Produce a gap list for model/provider, model version, prompt/dataset version, input/output tokens (when available), estimated cost, duration, retries, run ID and accepted outcome. Do not change runtime until the audit proves a field is missing.
3. **Data-classification proposal:** define labels and handling rules in AVP governance, then map them to each venture's existing controls. This remains a policy proposal until owner approval.

### P2 — After current milestones

- Define a minimal, portable eval-case format (for example YAML/JSON fixtures plus rubric metadata) only if it can be adopted without a shared runtime or shared raw datasets.
- Add project-specific eval cases where the existing suites show a real coverage gap.
- Reassess LLM Wiki, read-only coding agents, local-model experiments and document tools against measured bottlenecks.

## 5. Proposed data-classification vocabulary

This is a draft for review, not an approved policy.

| Level | Typical examples | Default model/data handling |
|---|---|---|
| Public | Published material and intentionally public sources | External model may be allowed subject to source rights and project policy |
| Internal | Non-public project plans, technical notes and routine operational metadata | Only approved providers and scoped contexts |
| Confidential | Commercial strategy, unpublished financials, partner information and non-public customer/business data | Restricted provider/tool allowlist; minimize and redact |
| Restricted | Credentials, secrets, sensitive personal data, payment/authentication data and highly sensitive records | Do not send to external models; use dedicated secure handling or deny processing |

Classification must be attached to the data/task context, not inferred solely by the model. Unknown classification defaults to the more restrictive treatment. Each venture remains responsible for its own data and access controls.

## 6. Metrics and acceptance

### MTTSI

- Start with 10 consequential decisions.
- Record the three meaningful stages: question, validated source, decision.
- Report median and range, plus missing-source and unresolved cases.
- Do not claim improvement until a comparable baseline exists.

### Cost per accepted task

- Formula: total attributable model/tool cost for a run divided by tasks accepted under explicit criteria.
- Keep failed, abandoned and rejected runs visible; do not hide them in an average.
- Separate measured provider cost from estimates and local-model electricity/hardware estimates.
- Never optimize cost by weakening evidence, safety or output quality.

### Data classification

- Every new external-model workflow has an assigned classification and allowed provider tier.
- Unknown classification fails closed.
- Policy enforcement must be code/configuration controlled where actions are possible; prompts are not a security boundary.

### Evaluation

- Each project retains its own fixtures, data and release gates.
- A common case schema is only a metadata convention, not a shared database or central runtime.
- Use human-reviewed real cases and adversarial cases; synthetic-only success does not prove production quality.

## 7. Estimates and evidence limitations

The source report estimated effort (for example, 16–24 hours for an MTTSI panel/process, 24–40 hours for cost governance, 8–16 hours for classification, and 40–80 hours for an evaluation harness). These are Perplexity estimates, not verified project estimates. They must not be converted into commitments until each owning repository is inspected and a bounded scope is approved.

The report named tools such as Tolaria, DistillKit, Scrapling, Firecrawl, Listmonk and Antares. This review did not independently verify their current maintenance, licenses, security posture, pricing or compatibility. No tool adoption is recommended on the basis of the report alone.

No external API, paid service, new account, deployment, scraping, credential, model routing, database sharing or code implementation was activated by this review.

## 8. Owner decisions required

Before implementation, the owner must explicitly approve:

1. Whether to start the 10-decision MTTSI manual pilot.
2. Whether AVP should draft the four-level classification policy for review.
3. Whether to run a read-only cost-telemetry coverage audit (no code changes).
4. When the current project milestones permit a common eval-case convention.

Until then, the recommendations remain recorded research. Existing project priorities, backlogs, authorization grants and budgets are unchanged.
