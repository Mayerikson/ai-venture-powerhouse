# Enterprise Governance & Capital Allocation Framework V1.0 — reconciliation
Date: 2026-12-25. Classification: IN-SCOPE bounded supporting governance. Baseline AVP main e781ebae739008ab06a55e2f982f440fa92f7035. Authorization: explicit Founder instruction in this session, recorded in supporting_governance_change in active-delivery.yml. Effective on integration; no automatic merge.

## Existing controls and gaps
| Existing source | Preserve | Gap / proposed increment |
|---|---|---|
| AGENTS.md and OPERATING-PLAYBOOK.md | Market-First, capture-only, daily start, controlled execution, review and checkpoint | Committee perspectives, evidence confidence, investment score distinct from probability; comparative reinvestment review |
| FOCUS-LOCK-AND-DELIVERY-CONTROL.md | WIP=1, scope, acceptance, stop rules, Founder authority | Section 5 currently proposes next already-approved delivery; require fresh portfolio comparison before activation even if planned |
| active-delivery.yml and EXECUTION_BOARD.md | Single authoritative state, generated board, historical decisions | Record transition review and bounded resource authorization without parallel state |
| scripts/portfolio_governance.py | Existing deterministic validation and activity report | Validator requires exactly one principal entry, including DONE; design transition semantics before changing schema. Activity starts day after transition, so same-day drift is not covered |
| PIA independent assurance | Functional independence; frozen development | Risk-based review using existing evidence, no new PIA implementation |
| Existing roadmaps and audit baselines | Preserve history and evidence | Incremental reconciliation of legacy capabilities, traceability and exceptions; do not repeat Enterprise 360 wholesale |

## Cross-portfolio constraints
BIBLR-MVP3-ENGINE-001 remains ACTIVE, sole principal delivery; ICS paused, PIA frozen, AVP control plane. No change to priority, scope, deadline, stop rule or budget. R$0 incremental; no new project, deployment, publication, automatic merge or development outside AVP. Prior Biblr checkpoint review identified a stale central next action relative to merged sessions 01–08; do not infer audiovisual acceptance. Reconcile that discrepancy separately with current evidence and Founder review. Private audit reports and current resource consumption not independently verified in this increment.

## Design decisions for review
One existing governance system, not new agents or databases. Roadmap serves the company, not the reverse. Investment, focus, scope, evidence and reinvestment gates must compose with existing controls. Committee may reject ideas; research investment requires measurable knowledge value and stop rule. No invented probability or scores. Use deterministic checks where feasible; procedural rules are not technical security boundaries. Review completed/frozen deliveries and compare Biblr, ICS, necessary governance and no-investment option before allocating the next slot. Preserve historical records and separate documented, tested, integrated, accepted and commercial results.

## Verification and handoff
This increment changes only the supporting authorization field and this handoff. Existing board renderer does not consume that field; no manual board edit. Full validator/unit tests and CI must be checked before integration; not claimed passed here. No change to active delivery or other repositories. No measured Founder hours supplied. Next action: review and validate this reconciliation PR before Founder-authorized merge; only then draft the integrated committee and reinvestment policy.
