# ADR-012 — Reprioritize ICS to Affiliate Commercial Vertical Slice

- **Status:** Accepted
- **Decision date:** 2026-12-15
- **Decision owner:** Founder
- **Portfolio WIP:** 1

## Context

The portfolio previously had ICS-OR-001-HOMOLOGATION as its sole active delivery, focused on Opportunity Radar remediation and homologation. The Founder reports that the emergency three-day commercial preparation has already been executed as a bounded manual experiment: products were selected and checked, and a 15-day WhatsApp experiment is running. The Founder approved a 15-day development window from 2026-12-16 through 2026-12-30 and an operational readiness target of 2027-01-02.

The portfolio must not confuse a manual commercial experiment with the software delivery that can systematize it. The Opportunity Radar remains useful and is retained as a component/dependency; it is not discarded.

## Decision

Replace ICS-OR-001-HOMOLOGATION as the sole principal delivery with **ICS-AFFILIATE-001 — Commercial Vertical Slice & January Readiness**.

The delivery will reuse existing ICS backend/domain services and proceed in five phases:

1. Dec 16–18: reconcile PRs #44/#49, verify the four authorized Manus corrections in #49, preserve #44, validate native Windows ACL behavior and map existing services.
2. Dec 19–21: Product Intelligence and import of the already selected products, with provenance and non-destructive duplicate review.
3. Dec 22–24: sourced Content Engine packages and asset/claim provenance.
4. Dec 25–27: auditable human approval and OpenPost draft integration where security, license, provider and zero-cost gates permit; otherwise manual publishing fallback.
5. Dec 28–30: affiliate outcome import/reconciliation, dashboard, regression, backup/restore, end-to-end evidence and readiness report.

Dec 31 and Jan 1 are contingency days. The target is not a guarantee.

## Preserved work and constraints

- The existing 15-day WhatsApp commercial experiment continues separately. Its actual results will be recorded when available; no results are presumed.
- The selected product list is reused; no automatic reselection.
- Opportunity Radar 001 remains a component of ICS.
- PR #49 remains Draft pending verification/review and separate owner approval.
- PR #44 remains independent and must not be modified as part of PR #49 remediation.
- PR #25 is stale relative to main; inspect and selectively port only if needed. Never merge blindly.
- OpenPost remains independent and draft-first; manual publishing is fallback.
- Incremental budget remains R$ 0. No paid services, external activation, autonomous publication, DMs, purchases or financial transactions without separate explicit approval.
- Preserve the modular monolith, existing backend and SQLite. PostgreSQL/cloud usage requires separate technical validation and zero-cost proof.

## Consequences

- ICS becomes the sole active principal delivery; Biblr remains queued, PIA frozen and AVP the governance control plane.
- The prior Opportunity Radar-only delivery is superseded as the portfolio priority, but its technical work, audit evidence and security gates remain required dependencies.
- The ICS issue #51 is the canonical execution checklist; AVP active-delivery.yml is the portfolio source of truth.
- No PR merge is authorized by this reprioritization.

## References

- [ICS issue #51](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51)
- [Opportunity Radar PR #49](https://github.com/Mayerikson/intelligence-commerce-studio/pull/49)
- [Gate Hardening PR #44](https://github.com/Mayerikson/intelligence-commerce-studio/pull/44)
- [OpenPost readiness issue #12](https://github.com/Mayerikson/intelligence-commerce-studio/issues/12)
- [ICS MVP scope issue #13](https://github.com/Mayerikson/intelligence-commerce-studio/issues/13)
