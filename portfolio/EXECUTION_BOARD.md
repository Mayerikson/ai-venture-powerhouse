# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-25  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### BIBLR-MVP3-ENGINE-001 — BIBLR

- **Status:** ACTIVE
- **Objective:** Make the Biblr engine produce one short horizontal video from a theme, in the approved Atlas style and with the Charon voice, stopping only for the Founder to approve the script and the final video.
- **Approved calendar window:** 2026-12-25 through 2027-01-24; operational readiness target 2027-01-24.
- **Repository:** https://github.com/Mayerikson/Biblr
- **Next action:** In a new Biblr conversation, propose manifesto differences for scenes 2–9 from checkpoint #372; wait for Founder approval before editing, preserve script, prove scene-data equivalence without rendering. Stop for review; Session 09 audio only after integration and authorization clarification.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Baseline | Biblr main bee6886. | [link](https://github.com/Mayerikson/Biblr/commit/bee6886) |
| Session 00 | MERGED on 2026-12-25; revision 2. | [link](https://github.com/Mayerikson/Biblr/pull/355) |
| G0 — score 4 for the Atlas style | MERGED in PR #356; Founder score 4/5. Hand-directed scenes do not prove the complete engine. | [link](https://github.com/Mayerikson/Biblr/blob/main/video-biblico-pipeline/docs/mvp3/G0-DECISION-2026-12-25.md) |
| Charon voice | Selected in the Voice Lab with score 4. Commercial rights pending. | [link](https://github.com/Mayerikson/Biblr/blob/main/video-biblico-pipeline/docs/VOICE-PROFILE-CHARON.md) |
| Market-First opinion | Internal customer: the Founder. External demand not proven. | [link](https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/handoffs/2026-12-25-biblr-mvp3-market-first.md) |
| Session 01 | MERGED in PR #357; routing demonstrated per checkpoint. | [link](https://github.com/Mayerikson/Biblr/pull/357) |
| Session 08 visual clips | PRs #370–371 integrated; checkpoint reports nine scenes scored 4/5 and 55 seconds silent. Media not independently inspected. | [link](https://github.com/Mayerikson/Biblr/blob/4a764996d097ee443f47e1172f9f493cd327dcd2/video-biblico-pipeline/docs/mvp3/sessions/CHECKPOINT-SESSAO-08.md) |
| Session 08 checkpoint | PR #372 integrated; Biblr main 4a764996. Sessions 09–14 NOT_STARTED. | [link](https://github.com/Mayerikson/Biblr/pull/372) |
| Charon authorization discrepancy | FD-016 in force; scope references superseded FD-011 and checkpoint requests horizontal episode confirmation. No permission expanded; resolve before voice call. | [link](https://github.com/Mayerikson/Biblr/blob/4a764996d097ee443f47e1172f9f493cd327dcd2/video-biblico-pipeline/docs/mvp3/sessions/CHECKPOINT-SESSAO-08.md) |

## Acceptance gates

| Gate | Status |
|---|---|
| Reprioritization recorded and WIP=1 preserved | PASS — FD-015 integrated; WIP=1 retained. |
| G0 — a test with real movement scores 4 or more | PASS — PR #356 integrated; recorded Founder score 4/5. |
| Session 01 — tasks qualified and routing shown | PASS — PR #357 integrated; checkpoint records routing. |
| Atlas style produced by the engine from scene data | PARTIAL — nine silent scenes recorded; manifesto reconciliation and full engine acceptance pending. |
| Charon called by the engine without manual audio work | NOT_STARTED — authorization discrepancy and quota verification pending. |
| One full video from a theme, scored 4 or more by the Founder | NOT_STARTED — final narrated video not accepted. |

## Scope lock

### Allowed

- MVP3 sessions in order, one per conversation, each stopping for Founder review. Session 01 first: qualify only the tasks this video needs and show the routing.
- Turn the Atlas prototype into an engine style driven by scene data, reusing the existing pipeline, captions, sound and FFmpeg renderer.
- Let the engine call the Charon voice already selected in the Voice Lab, without manual audio work.
- One original horizontal episode of up to 60 seconds, narrated by Charon through the unpaid Gemini tier, under the conditions of FD-011: original text only, without personal, confidential or client data.
- Tests, evidence and handoff in small pull requests.

### Not authorized

- No paid API, deployment, publication or incremental spending; the budget stays at R$ 0. Exception: the existing Charon gateway may be updated and enabled only for the authorized episode, then disabled.
- No automatic merge. The Founder merges each pull request.
- No commercial use of the Charon voice until its rights are confirmed.
- No music, react or dubbing module now. They stay as future expansions of the same base.
- No second pipeline, new database, dashboard or agent without a demonstrated need.
- Do not claim external demand without evidence, or artistic approval without a Founder score.
- No ICS or PIA development while this delivery holds the slot.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| ICS | PAUSED_NOT_ACTIVE | Paused by the Founder on 2026-12-25. No development. His personal December campaign continues outside this delivery (FD-014). |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work; do not expand S0-S2 while frozen. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate venture delivery. |

## Paused deliveries

| Delivery | Project | Status | Reason |
|---|---|---|---|
| ICS-AFFILIATE-001 | ICS | PAUSED_BY_OWNER | The Founder made Biblr the priority on 2026-12-25. ICS is paused, not DONE and not cancelled: niche approved, ten candidates on hold, no product approved, R$ 0 proven. |
| BIBLR-ENGINE-HOMOLOGATION-001 | BIBLR | PAUSED_BY_OWNER | The Founder closed Biblr MVP 2 on 2026-12-24: the engine delivers pictures with camera movement, not the video he wanted. Not DONE: no vertical episode was produced and no artistic score was given. |
| BIBLR-MVP2-MOTION-001 | BIBLR | PAUSED_BY_OWNER | Founder explicitly reprioritized the sole principal delivery to ICS-AFFILIATE-001 on 2026-12-22. Biblr MVP 2 is paused, not completed; preserve its checkpoints, branches, evidence and unresolved M2-01B dependency. |

## Waiting for the Founder

- **PFD-4:** Are the merges of ICS PR #44 and #49 ratified?
- **PFD-CHARON-MVP3:** Before Session 09 voice call, reconcile FD-016 horizontal episode with superseded FD-011 reference and checkpoint; confirm applicable limits without expanding permissions.

## Founder decisions

| ID | Date | Decision | Status | Source |
|---|---|---|---|---|
| FD-001 | 2026-12-09 | Bounded autonomy with exception-based human approval. | IN_FORCE | portfolio/ROADMAP-2027.md |
| FD-002 | 2026-12-15 | ICS-AFFILIATE-001 replaces ICS-OR-001-HOMOLOGATION as the single delivery. | SUPERSEDED by FD-004 | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |
| FD-003 | 2026-12-17 | Home, Kitchen and Practical Organization is the first pilot niche of ICS. | CONFIRMED by FD-013 | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51#issuecomment-7824122617) |
| FD-004 | 2026-12-18 | Biblr MVP 1 is closed as a proof of concept and MVP 2 becomes the single delivery. | SUPERSEDED by FD-006 | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/39) |
| FD-005 | 2026-12-18 | PIA becomes independent assurance only. | IN_FORCE | [link](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/main/docs/decisions/ADR-013-PIA-INDEPENDENT-ASSURANCE.md) |
| FD-006 | 2026-12-22 | ICS-AFFILIATE-001 resumes as the single delivery and Biblr MVP 2 is paused. | SUPERSEDED by FD-010 | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/47) |
| FD-007 | 2026-12-24 | Keep the four repositories and the original mission of each; no fifth project; WIP=1 for development deliveries. | IN_FORCE | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/67) |
| FD-008 | 2026-12-24 | Proven revenue, recurrence, margin and automation come first. A first sale does not define the strategy, and products do not become permanent manual operations. | IN_FORCE | Founder instruction, Enterprise Transformation Program |
| FD-009 | 2026-12-24 | AVP receives bounded operational work through small pull requests. The AVC runtime is preserved and frozen until a benefit is proven. | IN_FORCE | Founder instruction, AVP operational transformation |
| FD-010 | 2026-12-24 | BIBLR-ENGINE-HOMOLOGATION-001 becomes the single delivery and ICS-AFFILIATE-001 is paused. Answers PFD-1. | SUPERSEDED by FD-012 | Founder instruction, Biblr operational transformation |
| FD-011 | 2026-12-24 | Charon through the unpaid Gemini tier narrates one original vertical episode of up to 60 seconds in BIBLR-ENGINE-HOMOLOGATION-001. | SUPERSEDED by FD-012; never used | Founder instruction, Biblr operational transformation |
| FD-012 | 2026-12-24 | Biblr MVP 2 is closed without the intended video result, and ICS-AFFILIATE-001 resumes as the single delivery for commercial operation. Answers PFD-5 with the review on 2027-01-12 and the pause on 2027-01-26. | SUPERSEDED in part by FD-015: MVP 2 stays closed; ICS is paused | Founder instruction, ICS operational transformation |
| FD-013 | 2026-12-24 | Home, Kitchen and Organization is the niche of ICS. Answers PFD-2. It approves no product, channel or publication. | IN_FORCE | Founder instruction, ICS operational transformation |
| FD-014 | 2026-12-24 | The December campaign is a personal test run by the Founder, outside ICS. Its links are real, but its results are not collected or counted. Answers PFD-3. | IN_FORCE | Founder instruction, ICS operational transformation |
| FD-015 | 2026-12-25 | BIBLR-MVP3-ENGINE-001 becomes the single delivery and ICS-AFFILIATE-001 is paused. | IN_FORCE | Founder instruction, Biblr MVP3 activation |
| FD-016 | 2026-12-25 | Atlas is the approved visual style (4 of 5), Charon the preferred voice and horizontal the first format. The unpaid Gemini tier is limited to one original episode of up to 60 seconds. | IN_FORCE | Founder instruction, Biblr MVP3 activation |

## Governance maintenance

The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
