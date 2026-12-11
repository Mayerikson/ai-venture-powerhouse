# ADR-0004 — ICS Data Intelligence Pilot 001

- **Status:** Accepted by owner — 2026-12-10
- **Decision owner:** Mayerikson
- **Scope:** AI Venture Powerhouse portfolio governance
- **Beneficiary:** Intelligence Commerce Studio (ICS)
- **Adoption model:** bounded pilot
- **Integration:** isolated Python service via versioned API
- **Incremental budget:** R$ 0

## Context

ICS needs better analysis of authorized product, content and affiliate performance data without expanding its approved MVP 001 scope or introducing Python dependencies into its TypeScript application.

The upstream `business-science/ai-data-science-team` repository provides a Python library of data-science agents and a Streamlit application. The inspected snapshot is version `0.0.0.9017`; its README identifies the project as Beta, and its license is MIT. It uses LangChain/LangGraph and includes agents that generate Python code executed in a subprocess. Its subprocess restrictions are not accepted as a sufficient production security boundary.

The `business-science/awesome-generative-ai-data-scientist` repository is a curated resource catalog, not an application or runtime dependency.

## Decision

1. Adopt AI Data Science Team only as a bounded pilot for ICS Affiliate Pilot 001.
2. Keep the capability in a separate Python service and repository, provisionally named `Mayerikson/ics-data-intelligence-service`. This repository has not yet been created.
3. Keep ICS as the system of record for product scorecards, content assets, approvals and commercial outcomes. Integrate only through a versioned, authenticated API adapter.
4. Evaluate selected upstream capabilities for data loading/inspection, exploratory analysis, Pandas analysis, data-wrangling suggestions and visualization. Pin an exact reviewed upstream commit and all transitive dependencies before use.
5. Keep deterministic Pandas calculations authoritative for all financial and funnel metrics. Agent output is advisory and cannot invent, overwrite or approve metrics.
6. Do not adopt the upstream Streamlit application as the ICS UI. Do not adopt H2O/MLflow, model training, the SQL execution agent, broad marketplace connectors or the full upstream application in this pilot.
7. Treat the Awesome list as a research index only. Do not install or copy listed resources without separate license, security, maintenance and value review.
8. Start with synthetic fixtures, then manually imported CSV exports from an authorized affiliate/platform dashboard. No scraping or platform-control bypass.
9. Keep LLM analysis optional and disabled by default. If a compliant zero-incremental-cost inference option is unavailable, continue deterministic analysis and mark the agent stage BLOCKED. No paid fallback is authorized.
10. Preserve human approval for product selection, external publication, messaging, account changes, purchases and spending. The service has no external-action tools.

## Target architecture

- ICS remains a TypeScript modular monolith.
- The proposed Data Intelligence Service is a separate Python application with its own repository, dependencies, container, environment, API credentials, storage and release lifecycle.
- ICS communicates through HTTPS and a versioned JSON API. No shared database and no direct access to OpenPost.
- The service receives only explicitly uploaded, schema-validated datasets or approved aggregate payloads.
- PIA may receive only owner-approved, sanitized portfolio summaries after its own S1 identity/authorization gate. No raw ICS affiliate exports are shared.
- Biblr is not in scope.

## Security and data constraints

- The upstream subprocess sandbox is not accepted as the sole isolation control. The pilot worker must run in an ephemeral, non-root container with network egress disabled, read-only filesystem, bounded CPU/memory/time, temporary storage and no secrets or production database mounts.
- Do not expose path-based file loading, arbitrary SQL, pickle, generated-code execution or arbitrary tools through the API.
- Initial ingestion is CSV only, with strict schema, file-size and row-count validation.
- Exclude customer names, emails, addresses, buyer IDs, private messages, identity documents, credentials and tokens.
- Keep affiliate tracking credentials and secret tokens outside analytics payloads. Use opaque local product/content references.
- Delete raw uploads after processing. Retain only run metadata, source hash, validation results and owner-approved aggregates for a short, documented pilot window.
- Any uncertainty about source rights, platform terms, privacy or data classification blocks ingestion.

## Required validation gates

1. MIT license and transitive dependency review complete; exact upstream commit pinned.
2. Synthetic fixtures and versioned CSV/API contracts implemented.
3. 100% of deterministic golden metric tests pass; missing values remain UNKNOWN.
4. Every numeric insight maps to a computed metric, source reference and capture timestamp.
5. Zero unresolved critical/high security findings; no worker network egress, secrets or production mounts.
6. Raw uploads and temporary files are removed after processing.
7. Zero incremental cost demonstrated.
8. At least one authorized report is reconciled before commercial evaluation.
9. Owner reviews at least five insight cards (target mean usefulness/actionability >= 4/5) before agent mode is considered useful.
10. Owner makes the final GO / REVISE / STOP decision.

Passing technical tests does not prove commercial value or profitability. Do not claim causal uplift from a small observational sample.

## Institutional roles

- **ICS:** owns the pilot, commercial data and final product/content decisions.
- **PIA:** read-only portfolio oversight using only owner-approved sanitized summaries; no connector until PIA S1 security/authorization is implemented.
- **AVC:** records the decision and coordinates milestones; no new permission grants or cross-venture access.
- **Biblr:** no work is assigned in this pilot.

## Implementation state

Decision and documentation only. The independent service repository, API, data import, connector, deployment and agent execution do not exist yet.

## Canonical handoffs

- ICS technical plan, validation and AI handoff: https://github.com/Mayerikson/intelligence-commerce-studio/pull/15
- PIA sanitized oversight handoff: https://github.com/Mayerikson/Portfolio-Intelligence-Agent/pull/26

## Source references

- https://github.com/business-science/ai-data-science-team
- https://github.com/business-science/awesome-generative-ai-data-scientist
- ICS MVP 001 scope: https://github.com/Mayerikson/intelligence-commerce-studio/blob/main/docs/MVP-001-SCOPE.md
- PIA cross-portfolio reuse: https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/main/docs/decisions/ADR-007-CROSS-PORTFOLIO-KNOWLEDGE-REUSE.md
