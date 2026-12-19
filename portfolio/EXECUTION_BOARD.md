# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-18  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### BIBLR-MVP2-MOTION-001 — BIBLR

- **Status:** ACTIVE
- **Objective:** Reuse Biblr editorial intelligence and governed media pipeline to produce an original 60–120 second cinematic pilot, with a 10–20 second motion proof first; two characters, dialogue grounded in sources, acting, continuity, audiovisual synchronization and owner acceptance.
- **Effort target:** 7 hours / 7 days; not a calendar deadline.
- **Repository:** https://github.com/Mayerikson/Biblr
- **Next action:** Reconcile Biblr PR #165 and the portfolio focus transition with the Founder; then run M2-01 only: inspect existing local editorial data/report without paid calls and shortlist the pilot topic.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Biblr closure and cinematic roadmap PR #165 | OPEN_DRAFT; documentation only; commit eda2078ae9f22da38b7b763a76329bb3e4e0f1b1. Not merged. | [link](https://github.com/Mayerikson/Biblr/pull/165) |
| MVP 1 evidence checkpoint PR #164 | OPEN_DRAFT; CI #2226 SUCCESS; operator reports 4 Charon narrations and reviewed illustrated sample. Full film NOT_RUN. | [link](https://github.com/Mayerikson/Biblr/pull/164) |
| Global Topic Intelligence | MERGED; #93/#94/#95/#97/#98 integrated. Real combined operational validation pending. | [link](https://github.com/Mayerikson/Biblr/pull/97) |
| Commercial rights FLUX | OPEN; no general commercial clearance. | [link](https://github.com/Mayerikson/Biblr/issues/160) |
| ICS previous delivery | PAUSED_BY_OWNER, not DONE. Full snapshot preserved in paused_deliveries; original gates and schedule retained for future reconciliation. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |

## Acceptance gates

| Gate | Status |
|---|---|
| Owner direction and WIP transition | PARTIAL — owner authorized; central PR pending integration. |
| Editorial intelligence reconciliation and shortlist | NOT_STARTED |
| License and zero-cost candidate evaluation | NOT_STARTED |
| 10–20-second original motion proof | NOT_STARTED |
| 60–120-second cinematic pilot with sources and QA | NOT_STARTED |
| Owner acceptance, evidence and handoff | PENDING |
| Commercial publication | NOT_APPLICABLE to pilot; not authorized. |

## Scope lock

### Allowed

- Preserve MVP 1 checkpoint and canonical documentation; no further DSS001 generation or audit.
- Verify and reuse Research, Trends, Alerts, Global Topic, Localization, editorial and visual-bible capabilities on integrated main.
- Shortlist candidate themes based on available evidence; Rute and Noemi is the technical candidate, not a verified demand winner.
- Evaluate Antares/Mira, Blender, HyperFrames, Rhubarb and FFmpeg for an isolated motion proof; keep Python and FFmpeg baseline.
- After evidence and rights gates, create a 10–20 second local proof and an original 60–120 second Biblr-produced pilot with owner review.

### Not authorized

- No paid API, provider activation, new recurring expense, publication or commercial use without separate authorization and verified rights.
- No merge of existing draft PRs, no production workflow changes from this portfolio update.
- Do not reopen DSS001, regenerate existing assets, invent approvals or factual claims, copy protected material or expose credentials.
- No concurrent ICS software delivery; preserve its existing authorized bounded manual experiment if still running. No second principal delivery.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| ICS | PAUSED_NOT_ACTIVE | Preserve ICS-AFFILIATE-001 previous snapshot, work, unresolved gates, and preexisting authorized manual experiment; do not start software work until Founder reprioritizes. |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work; do not expand S0-S2 while frozen. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate venture delivery. |

## Governance maintenance

The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
