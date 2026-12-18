# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-17  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### BIBLR-DSS001 — BIBLR

- **Status:** BLOCKED
- **Objective:** Homologate the complete existing 27-scene DSS001 documentary: editorial closure, 60–120 second sample, audiovisual review and full MP4 playback, with approved Charon, image provenance, synchronized subtitles and cinematic motion.
- **Effort target:** 30 hours / 30 days; not a calendar deadline.
- **Repository:** https://github.com/Mayerikson/Biblr
- **Next action:** Establish the actual zero-cost Charon dispatch prerequisites under issue #104 (rights and owner-controlled external authority) before generating the four-scene sample.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Editorial checkpoint PR #157 | Head ffe3ef11908d2659d79c09c5af030f905d700fab; previously reported 956 Python tests PASS, 3/3 PR workflows. 27 scenes preserved. | [link](https://github.com/Mayerikson/Biblr/pull/157) |
| Charon authority and rights | BLOCKED: owner-controlled external service and rights/scoped approval required; reference master recovered. | [link](https://github.com/Mayerikson/Biblr/issues/104) |
| FLUX hosted commercial rights | BLOCKED; no live calls. | [link](https://github.com/Mayerikson/Biblr/issues/160) |

## Acceptance gates

| Gate | Status |
|---|---|
| Recover existing assets | PARTIAL — reference master recovered; owner confirms no later production. |
| Editorial 27 scenes | PARTIAL — references corrected; human source and content review pending. |
| 60–120 second sample | BLOCKED — provider gates. |
| Audiovisual sample homologation | NOT_STARTED |
| Full documentary rendered and watched | NOT_STARTED |

## Scope lock

### Allowed

- Recover existing assets without regenerating them.
- Close only factual editorial issues on the existing 27 scenes.
- Produce a 60–120 second audiovisual sample with Charon and definitive licensed images, respecting applicable gates.
- Homologate sample and produce, render and watch the complete documentary.

### Not authorized

- No new architecture, unrelated modules, or repeated audits.
- No paid calls, secret disclosure, fabricated approvals, gate bypass or publication.
- Do not activate providers until actual rights, cost and authority gates are satisfied.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| ICS | SUSPENDED_NOT_ACTIVE | Preserve ICS-AFFILIATE-001 checkpoint íntegro em suspended_deliveries; bounded manual experiment unchanged; resume after documentary homologation and Founder transition. |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work; do not expand S0-S2 while frozen. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate venture delivery. |

## Governance maintenance

The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
