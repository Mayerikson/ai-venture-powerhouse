# Portfolio Execution Board

 > Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-15  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### ICS-AFFILIATE-001 — ICS

- **Status:** ACTIVE
- **Objective:** Deliver an evidence-backed, human-approved ICS commercial workflow from the owner's already selected products through product intelligence, content preparation, approval, distribution draft/manual fallback and affiliate outcome reconciliation.
- **Approved calendar window:** 2026-12-16 through 2026-12-30; operational readiness target 2027-01-02.
- **Repository:** https://github.com/Mayerikson/intelligence-commerce-studio
- **Next action:** Run the original campaign workbook through the new preview/confirmation flow in the actual ICS runtime; verify that six source-link records and 17 schedule rows persist with zero catalog products created, then record destination identity evidence only where direct listings are accessible.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| ICS-AFFILIATE-001 approved delivery issue | OPEN_P0_OWNER_APPROVED | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |
| Affiliate Engine prior PR #25 | OPEN_DRAFT_STALE; 8 commits ahead and 47 behind main at audit; inspect selectively, never merge blindly | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/25) |
| OpenPost readiness | OPEN; deployment/license/security/zero-cost gates pending | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/12) |
| ICS MVP vertical slice | OPEN; implementation scope reference | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/13) |
| Owner-reported WhatsApp experiment | RUNNING_15_DAY_MANUAL_EXPERIMENT; owner-reported on 2026-12-15; detailed outcome and exact run dates pending | Not linked |
| Opportunity Radar PR #49 | OPEN_DRAFT; current head 01f02c3c; 57 commits ahead and 0 behind main; both offline workflows PASS on current head; no merge; native Win10/11 current-head validation pending | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/49) |
| Gate Hardening PR #44 | OPEN_DRAFT; unchanged at head 336fe263; independent; no merge | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/44) |
| Product Intelligence intake PR #53 | MERGED INTO PR #49 FEATURE BRANCH ONLY; strict XLSX/CSV intake, preview/confirmation and shared Studio import service; not merged to main | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/53) |
| Recovered campaign source artifacts | FOUND IN LIBRARY; six original affiliate-link records preserved; names and destination identities unresolved; category provisional; price/commission/seller UNKNOWN; conflicting schedules retained separately | Not linked |
| Product Intelligence campaign source intake PR #54 | OPEN_DRAFT_STACKED_ON_PR49; current head 66ed51c56e8457689f50b27726d88098455306e1; six-tab workbook intake, immutable source provenance, manual destination verification and candidate-only gate implemented; Studio offline CI PASS Linux/Windows on code snapshot 72cfd526; full baseline/integration Ubuntu PASS, Windows pending; no merge | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/54) |

## Acceptance gates

| Gate | Status |
|---|---|
| Four authorized PR #49 remediation areas present and verified by current-head hosted CI; PR #44 preserved | PASS — current PR #49 head 01f02c3c; both offline workflows passed; PR #44 head unchanged |
| Native Windows 10/11 ACL validation on current PR #49 head | PARTIAL — earlier Windows 10 snapshot only; current head and Windows 11 NOT_RUN |
| Existing selected products imported with provenance and no destructive deduplication | BLOCKED_RUNTIME_ACCESS — source importer implemented; original workbook not yet imported into actual ICS runtime; six destination identities remain UNKNOWN; no catalog records created |
| Product Intelligence intake and deterministic score/evidence handling | PASS — source workbook intake, idempotent provenance persistence, evidence-backed identity verification and separate candidate-only gate implemented; hosted Studio tests PASS Linux/Windows; full baseline Windows pending |
| Sourced, versioned content package with claims and asset provenance | NOT_STARTED |
| Human approval bound to content hash/version and destination | NOT_STARTED |
| OpenPost draft flow or documented manual fallback | NOT_STARTED |
| Affiliate result import and reconciliation with correct status distinctions | NOT_STARTED |
| Dashboard, regression, backup/restore and end-to-end demonstration | NOT_STARTED |
| Operational readiness report for 2027-01-02 and owner acceptance | PENDING |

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
