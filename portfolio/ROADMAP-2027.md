# Institutional Roadmap 2027

Planning baseline; checkboxes indicate documentation decisions, not deployed capabilities.

## Current order

Decisions and the active delivery live in [active-delivery.yml](active-delivery.yml); this page does not repeat them.

| Order | Goal | Advances when |
|--:|---|---|
| 1 | One canonical state, boundaries and Founder decision log in AVP | The governance check passes and `--activity` shows no work outside the slot |
| 2 | One proven sale or commission received | Money received, delivery accepted and hours recorded |
| 3 | Repeat with a second paying customer or cycle | Margin and hours measured in both |
| 4 | Automate what was repeated | The same manual step happened in three paid deliveries |

**Phases 1 to 5 below are on hold (FD-009).** They resume only when two ventures need real coordination that a file exchange cannot serve.

## Phase 0 — Governance baseline
- [x] Independent centralized AVC architecture.
- [x] Bounded autonomy and exception-based human approval selected by Founder (2026-12-09).
- [x] Authorization policy, approval matrix, delegation policy and technical implementation plan documented.
- [x] Repository visibility verified on 2026-12-23: the four repositories are public. Commercial, financial and personal data stay out of them.
- [x] Canonical repositories confirmed in [PORTFOLIO-REGISTER.md](PORTFOLIO-REGISTER.md). Supervisor agents remain specifications.

## Phase 1 — Read-only connectivity
- [ ] Register supervisor identities and capabilities.
- [ ] Define versioned status and communication contracts.
- [ ] Implement authenticated read-only adapters.
- [ ] Consolidate status, blockers, risks, costs and evidence with freshness metadata.

## Phase 2 — Policy and audit foundation
- [ ] Implement venture-specific grants and policy-as-code.
- [ ] Implement ALLOW / REQUIRE_APPROVAL / DENY decisions at tool boundary.
- [ ] Implement approval binding, expiry and revocation.
- [ ] Implement tamper-evident audit and secret redaction.
- [ ] Pass negative tests for cross-venture access and privilege escalation.

## Phase 3 — Sandbox bounded autonomy
- [ ] Enable A1/A2 in sandbox with strict ceilings.
- [ ] Require supervisor acceptance, checkpoints, tests and rollback.
- [ ] Generate diffs and draft PRs; no auto-merge/deploy.
- [ ] Complete security and reliability evaluation.

## Phase 4 — Controlled repository operations
- [ ] Enable per-venture branch/PR writes only under separate grants.
- [ ] Enforce CI, code-owner review and audit evidence.
- [ ] Keep critical actions approval-gated.

## Phase 5 — Evidence-based expansion
- [ ] Review quality, cost, reliability, incidents and policy compliance.
- [ ] Expand one permission class at a time through Founder-approved ADRs.

## Portfolio commitments
Use the latest approved PEC baseline as source of truth. Record conflicting historical allocations as discrepancies and resolve through an ADR; do not silently overwrite.

## Proposed portfolio capabilities — documentation only

- OpenPost Adoption: see `docs/OPENPOST-ADOPTION-INSTITUTIONAL.md`. Evaluation only; no account connection or publication permission.
- Portfolio Engineering Intelligence: see `docs/PORTFOLIO-ENGINEERING-INTELLIGENCE.md`. Staged proposal aligned to the AI Engineering Harness; no agent execution or repository-write grant.
- Agent Engineering Reference: see `engineering/AGENT-ENGINEERING-REFERENCE.md`. Candidate patterns and evaluation guidance only; no Hermes/Cron/subagent/plugin/MCP adoption, new runtime, dependency or permission grant.

These proposals preserve venture autonomy, canonical sources, the AVC's bounded authority, target-supervisor acceptance and Founder approval for critical actions. They do not change existing phase completion or venture commitments.
