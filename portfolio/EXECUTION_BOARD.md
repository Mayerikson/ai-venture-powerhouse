# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-17  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### ICS-AFFILIATE-001 — ICS

- **Status:** ACTIVE
- **Objective:** Deliver an evidence-backed, human-approved ICS commercial workflow from the owner's already selected products through product intelligence, content preparation, approval, distribution draft/manual fallback and affiliate outcome reconciliation.
- **Approved calendar window:** 2026-12-16 through 2026-12-30; operational readiness target 2027-01-02.
- **Repository:** https://github.com/Mayerikson/intelligence-commerce-studio
- **Next action:** Complete exact-HEAD validation and independent review for PR #164, which currently has five checks in progress. Review and merge PR #163 through the approved PR process after its five checks pass. Preserve all six offers as blocked from catalog promotion until the owner verifies each official listing and separate evidence supports product/variant, price, seller, commission, program/channel eligibility and media rights. Keep the existing experiment intact, maintain R$ 0 incremental spend, and do not publish or provision providers.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| ICS-AFFILIATE-001 approved delivery issue | OPEN_P0_OWNER_APPROVED; sole principal delivery 2026-12-16 to 2026-12-30; readiness target 2027-01-02. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |
| Opportunity Radar PR #49 | CLOSED_MERGED in current GitHub state; conflicts with Issue #51 instruction to keep Draft/no merge without separate approval. No merge performed in this session. Audit trail/authorization discrepancy to reconcile. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/49) |
| Gate Hardening PR #44 | CLOSED_MERGED in current GitHub state; conflicts with Issue #51 instruction to keep independent/no merge without explicit approval. No merge performed in this session. Audit trail/authorization discrepancy to reconcile. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/44) |
| Campaign Source Intake PR #56 | CLOSED_MERGED; four hosted Linux/Windows CI jobs PASS; original workbook still not imported into operational runtime. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/56) |
| Product Intelligence intake PR #53 | Feature work is present in integrated mainline; strict CSV/XLSX intake, preview/confirmation and candidate-only import are available. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/53) |
| Superseded campaign intake PR #54 | OPEN_DRAFT; superseded as integration path by PR #56; preserve, do not merge. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/54) |
| ICS documentation/operating model PR #52 | OPEN_DRAFT; documentation only; records agent-operated business model and delivery plan. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/52) |
| AVP reprioritization PR #19 | OPEN_DRAFT; contains proposed canonical WIP transition to ICS-AFFILIATE-001; main must reflect Issue #51. | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/19) |
| Manus audit | Original report recovered in Library; P2 authorization documentation PASS; P2 partial re-import PASS; P2 Windows ACL PARTIAL; P3 smoke evidence PARTIAL. | Not linked |
| Windows 10 native evidence | 175/175 tests, MVP/Research integration and smoke PASS; ACL verifier TRUE. Tested SHA 0297fe90... is DIVERGED from main snapshot 0dfe646... (3 commits ahead, 39 behind, 54 changed paths); cannot attribute to integrated tree. Windows 11 NOT_RUN. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/blob/feat/opportunity-radar-001-local-mvp/docs/validation/evidence/ics-affiliate-001/windows-10-2026-12-15.md) |
| Owner-reported WhatsApp experiment | RUNNING_15_DAY_MANUAL_EXPERIMENT; preserve; exact dates/results not independently verified. | Not linked |
| Original ICS campaign workbook — source intake verified | FOUND_IN_LIBRARY; ICS_Campanha_Afiliados_15-31_Dez_2026.xlsx; SHA-256 d7eaf58ca04f943a868ca55a5b795620e0b310d30bd9af9ec48658cc93a7ac31; 18,547 bytes; six tabs; six affiliate source links (4 Mercado Livre, 2 Amazon); 17 schedule rows; 1 Amazon Beauty ranking reference (not a product). All six product names, prices, commission percentages and sellers blank; category is provisional 'Beleza (confirmar)'. No product identities resolved and no catalog promotion authorized. A second 'Plano Simples' workbook has a different 3-post/week schedule and same six short links; preserve both schedules as conflicting source artifacts pending owner decision. | Not linked |
| Original workbook parser validation + PR #56 CI | PASS — exact original XLSX bytes parsed: 6 tabs, 6 source links, 17 schedule rows, 1 ranking reference, 8 scripts, 3 partner messages; six product names/prices/commissions UNKNOWN; zero catalog promotions. PR #56 hosted CI: Ubuntu + Windows Python 3.12 jobs both PASS. Persistent local runtime import remains NOT RUN because it requires operator session/upload/confirmation. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/56) |
| Owner-scoped Product Evidence Intake API — PR #159 | MERGED into main 79d4ea4ad393af1cf080335c994147ba82f72d01; exact-HEAD Studio Linux/Windows, complete baseline/integration Linux/Windows, PostgreSQL contract and cloud smoke: 6/6 PASS. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/159) |
| Owner verification navigation — PR #161 | MERGED into main 928e3a0b9b9f1a4c25f1f7e29d6dc24c057c9102; exact-HEAD Studio Linux/Windows, complete baseline/integration Linux/Windows and cloud smoke: 5/5 PASS. Navigation uses the canonical workbook SHA-256 and stable source ID; manual identity verification only. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/161) |
| Timezone-aware campaign verification — PR #162 | OPEN, HEAD ccff00dd5c38d6869046eb08a14ad1e3d48906db; stacked on PR #161. Requires explicit UTC offset for manual identity-verification timestamps and rejects naive timestamps without source mutation. Exact-HEAD CI pending. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/162) |
| Superseded timezone-validation PR #162 | CLOSED as superseded; no duplicate merge. The timezone-aware correction was recreated independently in PR #163. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/162) |
| Timezone-aware campaign verification — PR #163 | OPEN, HEAD 00aad51bb7f546e28c518bbfaa650295e732c0a5; all 5 exact-HEAD checks PASS (Studio Linux/Windows, complete baseline/integration Linux/Windows, PostgreSQL contract). Requires explicit UTC offset and rejects naive timestamps before source mutation. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/163) |
| Live identity-status presentation — PR #164 | OPEN, HEAD 460de6151126251c7e5854f8be4cc3579e1b96fd; all five exact-HEAD checks were IN_PROGRESS at last inspection. Displays manually verified identity separately from remaining commercial evidence; no evidence mutation or catalog promotion. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/164) |

## Acceptance gates

| Gate | Status |
|---|---|
| Workstream A — baseline and reconciliation | PARTIAL — PR #159 and #161 are integrated; PR #163 has 5/5 exact-HEAD checks PASS and remains open for review; PR #164 is open with all five exact-HEAD checks in progress. |
| Manus P2 authorization documentation | PASS — local/offline approval distinguished from cloud/LIVE01 and other excluded actions. |
| Manus P2 partial re-import contract | PASS — omitted optional fields preserved; explicit divergence rejected; regression test present. |
| Manus P2 Windows ACL | PARTIAL — implementation/hosted CI and Windows 10 verifier PASS; tested SHA is divergent from main; Windows 11 NOT_RUN; raw SDDL evidence incomplete. |
| Manus P3 HTTP smoke evidence | PARTIAL — expanded CI evidence records SHA/environment/endpoints/status/exit code and no DB without token; exact command/manifest chain incomplete. |
| Native Windows 10/11 on integrated current head | NOT_VERIFIED — Windows 10 evidence belongs to a divergent snapshot; Windows 11 NOT_RUN. |
| Product Intelligence — selected products imported with provenance | PARTIAL — six source offers are exposed in Owner Workspace; identity status can be reflected from the exact imported source record. All offers remain blocked from catalog promotion until separate commercial facts and rights have attributable evidence and owner approval. |
| Sourced, versioned content package with claims and asset provenance | NOT_STARTED |
| Human approval bound to content hash/version and destination | NOT_STARTED |
| OpenPost draft flow or documented manual fallback | NOT_STARTED |
| Affiliate result import and reconciliation with correct status distinctions | NOT_STARTED |
| Dashboard, regression, backup/restore and end-to-end demonstration | NOT_STARTED |
| Operational readiness report for 2027-01-02 and owner acceptance | PENDING |
| Owner-scoped evidence intake API | PASS — PR #159 merged; owner-scoped read-only API and Owner Workspace panel passed six exact-HEAD checks. |
| Manual listing verification navigation | PASS — PR #161 merged; exact-HEAD checks 5/5 PASS. Identity verification remains a human attestation only. |
| Timezone-aware identity verification timestamps | CI PASS 5/5 — PR #163 open; explicit timezone offset is enforced before source mutation. Review/merge pending. |
| Live identity-status presentation | PENDING — PR #164 open; five exact-HEAD checks in progress. |

## Scope lock

### Allowed

- Preserve and reconcile existing Opportunity Radar and Gate Hardening work; verify the four previously authorized Manus corrections in PR #49 without modifying PR #44.
- Import and structure the products already selected and checked by the owner; do not restart product selection absent a documented evidence gap or owner decision.
- Implement Product Intelligence intake, evidence/provenance, deterministic scoring and history using existing ICS domain services.
- Implement assisted, sourced Content Engine outputs with claims, asset provenance, disclosure and human review.
- Implement auditable Approval Engine bound to content version/hash and destination.
- Prepare OpenPost draft integration only if documented API, deployment, license, security and zero-cost gates pass; otherwise deliver a documented manual publishing fallback.
- Implement authorized affiliate result import/reconciliation and a dashboard distinguishing clicks, attributed orders, approved/cancelled orders and pending/approved/paid commissions.
- Preserve SQLite and validate any PostgreSQL adapter before cloud use; deliver regression, backup/restore, end-to-end evidence and handoff.
- Continue the already-running 15-day WhatsApp commercial experiment separately and use its actual results as evidence; do not interrupt it.

### Not authorized

- No merge of PR #44 or #49 without separate explicit Founder approval.
- Do not modify PR #44 as part of PR #49 remediation.
- No paid services, APIs, hosting, ads, contractors or incremental cash spending without new explicit approval; target incremental budget remains R$ 0.
- No autonomous publication, DMs, purchases, account changes or financial transactions.
- No unauthorized scraping, fabricated demand/claims/reviews, unlicensed media or credentials in GitHub.
- No public SaaS, multi-tenancy, billing, broad multi-agent runtime or unrelated venture delivery.
- Do not claim LIVE01, marketplace integration or commercial success without direct evidence.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| BIBLR | QUEUED_NOT_ACTIVE | Preserve roadmap and evidence; no principal delivery until ICS-AFFILIATE-001 is accepted or Founder reprioritizes. |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work; do not expand S0-S2 while frozen. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate venture delivery. |

## Governance maintenance

The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
