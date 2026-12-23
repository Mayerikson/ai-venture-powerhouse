# Institutional Roadmap 2027

**Ordem vigente · 13/12/2026.** A [ADR-0005](../decisions/ADR-0005-PORTFOLIO-PRIORITY-2027.md) concentra desenvolvimento no ICS. As etapas técnicas do AVP abaixo ficam congeladas até autorização expressa. O controle documental de prioridades continua vigente.

Planning baseline; checkboxes indicate documentation decisions, not deployed capabilities.

## Phase 0 — Governance baseline
- [x] Independent centralized AVC architecture.
- [x] Bounded autonomy and exception-based human approval selected by Founder (2026-12-09).
- [x] Authorization policy, approval matrix, delegation policy and technical implementation plan documented.
- [ ] Verify private repository visibility and publish reviewed documentation.
- [ ] Confirm canonical venture repositories, owners, branches and supervisor baselines.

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
