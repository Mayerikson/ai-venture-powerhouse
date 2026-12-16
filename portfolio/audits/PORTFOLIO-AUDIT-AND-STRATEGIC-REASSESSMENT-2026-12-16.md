# Portfolio Audit & Strategic Reassessment — 2026-12-16

**Status:** decision record / draft for owner confirmation  
**Scope:** PIA, Biblr, AVP and ICS  
**Decision basis:** owner-supplied comparative audit and follow-up answers, plus a limited fresh read-only verification of current GitHub documentation and open PR inventory.  
**No code, runtime, database, credentials, deployment, external account, publication or financial operation was changed.

## 1. Executive decision

The owner's comparative assessment selects **ICS as the sole active commercial experiment**. Biblr, PIA and AVP are to be paused as delivery projects, with their repositories and work preserved. AVP remains the institutional governance/control-plane repository; that does not authorize new runtime integration work while the portfolio is paused.

This is a resource-allocation decision, not a claim that ICS has proven product-market fit.

### Owner-confirmed constraints

- Current revenue from all four projects: **R$ 0**.
- Monthly investment budget: **R$ 0**.
- Sustainable portfolio capacity: **20 hours/week**.
- Target: **R$ 3,500 monthly revenue by December 2027**.
- Desired first financial return: approximately **5–6 months**, not guaranteed.
- Execution model: owner-operated, using AI tools; no additional team planned.
- Affiliate accounts approved: Amazon and Mercado Livre.
- Shopee and TikTok approvals: still in progress.
- Existing Instagram audience: at most approximately 300 followers.
- Product niche: not selected; must be tested rather than assumed.
- Biblr: no complete documentary published yet.

## 2. Weighted comparison supplied by the owner

Scale: 0–5. Weighted total: sum((score / 5) × criterion weight). The scores are strategic judgments, not measured probabilities.

| Criterion | Weight | ICS | Biblr | PIA | AVP |
|---|---:|---:|---:|---:|---:|
| Demand | 25 | 2 | 2 | 1 | 1 |
| Time to return | 20 | 3 | 1 | 1 | 1 |
| Economy / revenue potential | 15 | 3 | 2 | 2 | 1 |
| Differentiation | 10 | 2 | 2 | 2 | 2 |
| Fit with owner capabilities | 10 | 4 | 4 | 4 | 4 |
| Execution within available hours | 10 | 4 | 2 | 2 | 1 |
| Lower risk | 5 | 3 | 2 | 2 | 1 |
| Learning / optionality | 5 | 4 | 4 | 4 | 3 |
| **Weighted total / 100** | **100** | **58** | **42** | **37** | **30** |

### Portfolio disposition

| Rank | Project | Allocation | Disposition | Re-entry condition |
|---:|---|---:|---|---|
| 1 | ICS | 20 h/week | Active — commercial validation only | Continue only against traffic, click, order and commission evidence |
| 2 | Biblr | 0 h/week | Paused | Reconsider after a complete, reviewed and publishable episode or credible audience/commercial signal |
| 3 | PIA | 0 h/week | Paused | Reconsider when multiple active operations justify portfolio intelligence and there is a concrete user/value case |
| 4 | AVP | 0 h/week of product development | Paused as a runtime project; retain governance records | Reconsider operational integration only when at least two projects need real cross-project coordination |

No repository should be deleted. No new product features should be developed in the three paused projects during the validation window, except documentation necessary to preserve state or prevent data loss.

## 3. ICS — four-week commercial validation

**Proposed experiment window:** 2026-12-16 through 2027-01-12  
**Capacity:** 80 hours total, 20 hours/week  
**Incremental budget:** R$ 0  
**Primary question:** can a narrow, repeatable content-and-affiliate workflow generate qualified traffic and confirmed sales?

### Time allocation

| Workstream | Hours/week |
|---|---:|
| Product / niche research and selection | 4 |
| Content production | 10 |
| Distribution | 3 |
| Measurement and optimization | 3 |
| **Total** | **20** |

### Deliverables by 2027-01-12

- Evaluate 30 products.
- Test three candidate categories.
- Publish 15 original pieces of content.
- Target 100 qualified affiliate-link clicks.
- Target three confirmed sales.
- Select one winning category or document a reasoned rejection.

These are management targets for the experiment, not forecasts or market benchmarks.

### Decision gates

- On 2027-01-12, fewer than 50 qualified clicks from 15 pieces means do not expand the product or build additional features; diagnose distribution first.
- At least 100 qualified clicks and zero sales means reject or revise the tested offers/category; do not infer product-market fit from views.
- Three or more confirmed sales means select the strongest category and plan the next bounded cycle.
- If distribution remains insufficient after one 14-day correction, by 2027-01-26, pause ICS and reassess the acquisition strategy.

The experiment is intended to validate acquisition and conversion, not to reach R$ 3,500 monthly revenue within four weeks.

### Measurement standard

Record, separately:
- Published content and platform.
- Qualified views / reach and retention where available.
- Link clicks and click-through rate.
- Orders, approved orders, cancellations and returns.
- Commission approved and actually paid.
- Revenue per hour of owner effort.

Do not treat views, clicks, pending orders, estimated commissions or dashboard projections as received revenue.

## 4. Current GitHub cross-check — limited verification

This section is a fresh, read-only check of current main documentation and open PR search results. It is not a new full code audit or a local execution test.

### PIA

- Current README still explicitly states that PIA is not yet an operational MVP.
- It identifies S0–S2 as incorporated, but real PostgreSQL validation and ADR-010 approval remain pending.
- The README's CI reference still points to commit 60f3a36; treat that reference as potentially stale until checked against the current main workflow run.
- Open PR search returned **9** items at the time of this check.

### Biblr

- Current README sets the immediate priority as homologating and publishing the first complete 8–15 minute PT-BR episode, with real voice/assets and 3–5 vertical derivatives.
- BIBLR_AI_HANDOFF.md still identifies itself as last updated 2026-12-02, so it is not a reliable sole continuity pointer.
- Open PR search returned **7** items at the time of this check.
- The owner confirms no complete documentary has yet been published.

### AVP

- Current docs/STATUS.md describes a local FastAPI/SQLite runtime foundation and explicitly says Biblr, PIA and ICS integrations remain NOT_CONNECTED.
- Open PR search returned **3** items at the time of this check.
- AVP therefore remains governance documentation plus a local runtime foundation, not a proven integrated portfolio coordinator.

### ICS

- Current HANDOFF.md is dated 2026-12-16 and records the current ContentEngine and its boundaries; it states that publication, live affiliate outcome reconciliation and full cloud operation are not yet established.
- PROJECT-STATUS.md still references baseline bf3683aa and issue #51 as canonical tracker. Reconcile those pointers against the latest main and issue state before relying on them.
- The current open PR search returned **20** items, including the newly opened Voice Lab checkpoint PR #82. The earlier owner-supplied audit counted 18 ICS open PRs; this limited current search is two higher.
- Total open PR search results across the four repositories: **39** (PIA 9, Biblr 7, AVP 3, ICS 20). This is a current search snapshot, not a historical branch count.

### Important schedule conflict requiring reconciliation

AVP PR #19, still open as a Draft at the time of this check, records an earlier ICS delivery window of 2026-12-16 to 2026-12-30 and a readiness target of 2027-01-02. The owner's newer comparative audit proposes a four-week validation cycle through 2027-01-12, with a possible pause decision by 2027-01-26.

These schedules are not identical. This audit records the newer proposal but does **not** silently rewrite or close PR #19. The owner/portfolio control record must reconcile the delivery dates and acceptance criteria before either plan is treated as canonical.

## 5. Governance controls for the validation period

1. Portfolio WIP limit remains one active commercial delivery: ICS.
2. No additional feature development in Biblr, PIA or AVP during the experiment.
3. No paid service, cloud resource, advertising spend or subscription without a separate explicit approval and a zero-cost alternative assessment.
4. No PR is merged merely because it is documented here. Existing PRs retain their own review, CI and approval gates.
5. Keep the source repositories independent. This cross-portfolio decision record does not transfer code or ownership between them.
6. Update the decision only when there is new evidence: sales, commissions paid, qualified clicks, publishing capability, material cost or a change in owner capacity.

## 6. Source and confidence labels

- **Owner-reported:** revenue, budget, available hours, target, account approvals, audience size, niche status and documentary publication status.
- **Source-derived:** weighted scores, project descriptions, proposed four-week experiment and decision gates from the owner-provided audit and follow-up conversation.
- **Fresh GitHub verification:** current README/handoff/status excerpts and open PR search counts listed in section 4.
- **Not verified in this check:** current local worktrees, database state, live marketplace eligibility, account commissions, external publication, current CI for every main SHA, complete test execution, and actual sales/conversion.

## 7. Decision status

**Recommended operating decision:** ICS only, 20 hours/week, R$ 0 incremental budget; Biblr, PIA and AVP paused as development projects.

**Approval status:** this document records the owner's supplied assessment and the resulting recommendation. It does not authorize PR merges, external account actions, paid infrastructure or publication.

**Next portfolio review:** after the 2027-01-12 experiment checkpoint, or earlier if a material commercial result changes the decision.
