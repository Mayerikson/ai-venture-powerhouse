# Active Delivery — Portfolio WIP 1

> Canonical machine-readable state: [active-delivery.yml](active-delivery.yml)  
> Generated execution view: [EXECUTION_BOARD.md](EXECUTION_BOARD.md)  
> Detailed delivery evidence: [ICS Issue #51](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51)

**Owner:** Founder / portfolio owner  
**Portfolio WIP limit:** 1 principal delivery  
**Last reconciled:** 2026-12-17  
**Policy:** [FOCUS-LOCK-AND-DELIVERY-CONTROL.md](FOCUS-LOCK-AND-DELIVERY-CONTROL.md)

## Current delivery

| Field | Value |
|---|---|
| Delivery ID | ICS-AFFILIATE-001 |
| Venture | Intelligence Commerce Studio (ICS) |
| Status | ACTIVE |
| Calendar window | 2026-12-16 through 2026-12-30 |
| Operational readiness target | 2027-01-02 |
| Incremental budget | R$ 0 |
| Current main | `79d4ea4ad393af1cf080335c994147ba82f72d01` |
| Current objective | Deliver an evidence-backed, human-approved affiliate workflow from preserved source offers through product intelligence, content preparation, approval, draft/manual distribution and outcome reconciliation. |
| Current PRs | [#159 merged](https://github.com/Mayerikson/intelligence-commerce-studio/pull/159) · [#161 open](https://github.com/Mayerikson/intelligence-commerce-studio/pull/161) · [#162 open](https://github.com/Mayerikson/intelligence-commerce-studio/pull/162) |
| Next action | Complete independent review and merge of #161 through the approved PR process, then validate #162 after its prerequisite. Keep all six offers UNRESOLVED until owner-led verification and separate evidence are complete. |

## Current acceptance boundaries

- PR #159 is integrated; its six exact-HEAD checks passed.
- PR #161 is open; all five exact-HEAD checks passed; PR remains open pending independent review and merge.
- PR #162 is open and stacked on #161; it requires timezone-aware verification timestamps. Exact-HEAD CI is pending.
- All six affiliate offers remain UNRESOLVED. Identity verification does not establish price, seller, commission, program eligibility, channel eligibility or media rights.
- OpenPost remains draft-only. No publication, DMs, purchases, financial transactions or provider provisioning.
- No zero-cost production combination covering compute, PostgreSQL, OIDC and recovery has been accepted.
- Preserve the existing 15-day experiment and source records. Do not restart product selection.
- PRs #44 and #49 remain a historical authorization discrepancy in the GitHub audit trail; do not infer approval or perform a revert from this record.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| BIBLR | QUEUED_NOT_ACTIVE | Preserve roadmap and evidence; no principal delivery until ICS-AFFILIATE-001 is accepted or the Founder reprioritizes. |
| PIA | FROZEN_NOT_ACTIVE | Security maintenance and completion of already-open urgent security work only; do not expand S0–S2. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate commercial delivery. |

## Control rule

This document is a human-readable summary. The canonical source is `portfolio/active-delivery.yml`. The generated board is `portfolio/EXECUTION_BOARD.md`. Update the canonical source first and regenerate the board through `python scripts/portfolio_governance.py --write`. Never infer completion from commit counts or PR activity.
