# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-19  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### BIBLR-MVP2-MOTION-001 — BIBLR

- **Status:** ACTIVE
- **Objective:** Reuse Biblr editorial intelligence and governed media pipeline to produce an original 60–120 second cinematic pilot, with a 10–20 second motion proof first; two characters, dialogue grounded in sources, acting, continuity, audiovisual synchronization and owner acceptance.
- **Effort target:** 7 hours / 7 days; not a calendar deadline.
- **Repository:** https://github.com/Mayerikson/Biblr
- **Next action:** M2-01 only: obtain an owner-provided Google Trends CSV export or explicit authorization for a free public Google Trends RSS collection. If Alerts are included, receive the feed URL privately. Then run the existing offline reports and produce an evidence-backed shortlist.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Biblr closure and cinematic roadmap PR #165 | MERGED; merge commit 5f4f40248046c843a30945358aee581972ed82c2; CI #2243 SUCCESS. MVP 1 frozen; MVP 2 scope canonical. | [link](https://github.com/Mayerikson/Biblr/pull/165) |
| MVP 1 evidence checkpoint PR #164 | OPEN_DRAFT; CI #2226 SUCCESS; operator reports 4 Charon narrations and reviewed illustrated sample. Full film NOT_RUN. | [link](https://github.com/Mayerikson/Biblr/pull/164) |
| Global Topic Intelligence | MERGED; #93/#94/#95/#97/#98 integrated. Real combined operational validation pending. | [link](https://github.com/Mayerikson/Biblr/pull/97) |
| Commercial rights FLUX | OPEN; no general commercial clearance. | [link](https://github.com/Mayerikson/Biblr/issues/160) |
| ICS previous delivery | PAUSED_BY_OWNER, not DONE. Full snapshot preserved in paused_deliveries; original gates and schedule retained for future reconciliation. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |
| GitHub-first continuity and SQLite checkpoint exporter PR #166 | MERGED; merge commit 504543fd39bc74e0b92d77ba83f88ed4c363e17a; PR CI #2262 SUCCESS (959 tests); GitHub-first operating model and safe SQLite checkpoint exporter integrated. | [link](https://github.com/Mayerikson/Biblr/pull/166) |
| M2-01 Trends/Alerts data readiness checkpoint PR #167 | MERGED; commit 34879404cd7671dcabba48c7621cdeae0e02e16b; PR CI #2276 SUCCESS (960 tests). Uploaded SQLite has no Trends/Alerts schema or records; M2-01B BLOCKED. | [link](https://github.com/Mayerikson/Biblr/pull/167) |
| Uploaded SQLite data readiness | SHA-256 3b3e8a5fdd5272eae9ed56ce54787a9a41c6f568774881feeb595b7b9b12715b; integrity ok; 8 research sources / 22 evidences; Trends snapshots 0; Alerts feeds/entries 0. | [link](https://github.com/Mayerikson/Biblr/blob/main/video-biblico-pipeline/docs/checkpoints/DSS001-operational-checkpoint-2026-12-18.json) |

## Acceptance gates

| Gate | Status |
|---|---|
| Owner direction and WIP transition | COMPLETE — owner approved; Biblr PR #165 and AVP PR #39 merged; BIBLR-MVP2-MOTION-001 is the canonical WIP=1 delivery. |
| Editorial intelligence reconciliation and shortlist | BLOCKED — uploaded SQLite has no Trends snapshots or Alerts feeds/entries; no demand shortlist can be validated. |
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
- Do not merge unrelated or superseded draft PRs. In-scope internal PR merges are authorized after acceptance criteria pass, required CI is green and no external side effect or reserved human decision remains.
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
