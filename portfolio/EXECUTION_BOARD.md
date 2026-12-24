# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-24  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### BIBLR-ENGINE-HOMOLOGATION-001 — BIBLR

- **Status:** ACTIVE
- **Objective:** Homologate the existing Biblr audiovisual engine for short narrated videos: rights and quality gates that hold before publication, captions visible in the picture, vertical framing without unwanted cropping, and one real episode assessed by the Founder.
- **Approved calendar window:** 2026-12-24 through 2027-01-07; operational readiness target 2027-01-07.
- **Repository:** https://github.com/Mayerikson/Biblr
- **Next action:** Merge Biblr B3 (PR #349), then choose the story of the vertical episode and approve its script.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Baseline of the engine | Biblr main 3eb95fd9. Full test suite passed locally on 2026-12-24 in an isolated Linux copy (2,044 tests collected). | [link](https://github.com/Mayerikson/Biblr/commit/3eb95fd950b4c50e42608ae002b5c0c3ba2718e7) |
| Vertical rendering | SYNTHETIC PASS: 30 s at 1080x1920 from generated pictures and tones. No real vertical episode located. | Not linked |
| Captions | FAIL against this objective: captions exist only as a separate track, not in the picture. | Not linked |
| Three horizontal shorts | Produced in the cloud and technically checked by the project itself. Artistic assessment NOT_ASSESSED. | [link](https://github.com/Mayerikson/Biblr/pull/345) |
| Commercial rights of FLUX through Cloudflare | OPEN; commercial use blocked. | [link](https://github.com/Mayerikson/Biblr/issues/160) |
| B1 — rights and quality gates | MERGED; Biblr main 30fc7b4, CI SUCCESS. | [link](https://github.com/Mayerikson/Biblr/pull/347) |
| B2 — visible captions and framing | MERGED on 2026-12-24 as 381ddbe; CI SUCCESS on the pull request. | [link](https://github.com/Mayerikson/Biblr/pull/348) |
| Local voice on the Founder computer | Technical PASS on Windows with Python 3.13. Founder scores 3, 3 and 3 of 5: below the acceptance level of 4. | Not linked |
| Charon voice | Founder score 4 of 5. Commercial rights pending; internal assessment only. | [link](https://github.com/Mayerikson/Biblr/blob/main/video-biblico-pipeline/docs/VOICE-PROFILE-CHARON.md) |
| B3 — unpaid Charon route | OPEN; off by default; waiting for the Founder. | [link](https://github.com/Mayerikson/Biblr/pull/349) |

## Acceptance gates

| Gate | Status |
|---|---|
| Reprioritization recorded and WIP=1 preserved | PASS — PR #73 merged on 2026-12-24. |
| B1 — rights and quality gates | PASS — Biblr PR #347 merged, CI SUCCESS. |
| B2 — visible captions and framing | PASS — Biblr PR #348 merged, CI SUCCESS. |
| Real vertical episode on the Founder computer | NOT_STARTED |
| Artistic assessment by the Founder, at least 4 of 5 in story, picture, voice and rhythm | NOT_ASSESSED |
| Commercial validation | NOT_APPLICABLE to this delivery; a commercial offer needs its own Founder decision. |

## Scope lock

### Allowed

- B1: a generated image without a recorded license, or an episode report with a critical failure, blocks live publication.
- B2: optional burned-in captions and a choice between cropping and showing the whole picture, both off by default.
- Tests, evidence and handoff for B1 and B2 in small pull requests; align the Biblr documents that still describe an older active delivery.
- One real vertical episode of up to 60 seconds on the Founder computer, narrated by Charon through the unpaid Gemini tier, measuring time and human effort. Original text only, without personal, confidential or client data.
- Human assessment by the Founder of story, picture, voice and rhythm.

### Not authorized

- No paid API, new provider, deployment, publication or incremental spending; the budget stays at R$ 0. Exception: the existing Charon gateway may be updated and enabled only for the authorized episode, then disabled.
- No client text in the unpaid Gemini tier, and no use beyond the authorized episode without a new Founder decision.
- No automatic merge. The Founder merges each pull request.
- No second pipeline, new database, dashboard or agent. Do not connect the unused modules without a demonstrated need.
- No client material in GitHub or GitHub Actions. Client scripts and photos enter only if a commercial offer is selected by a separate Founder decision.
- Do not use Piper as an approved voice, or FLUX through Cloudflare for commercial work while Biblr issue #160 is open.
- Do not choose a niche, claim demand or declare artistic approval without evidence and a human assessment.
- No ICS or PIA development while this delivery holds the slot.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| ICS | PAUSED_NOT_ACTIVE | ICS-AFFILIATE-001 is PAUSED_BY_OWNER, not DONE. No software work. The bounded manual WhatsApp experiment already authorized may finish; record its result, even if zero. |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work; do not expand S0-S2 while frozen. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate venture delivery. |

## Paused deliveries

| Delivery | Project | Status | Reason |
|---|---|---|---|
| ICS-AFFILIATE-001 | ICS | PAUSED_BY_OWNER | The Founder moved the single slot to BIBLR-ENGINE-HOMOLOGATION-001 on 2026-12-24, six days before the end of the approved window. Not DONE: Issue #6 in progress, Issue #7 partial, Issue #8 blocked by both. |
| BIBLR-MVP2-MOTION-001 | BIBLR | PAUSED_BY_OWNER | Founder explicitly reprioritized the sole principal delivery to ICS-AFFILIATE-001 on 2026-12-22. Biblr MVP 2 is paused, not completed; preserve its checkpoints, branches, evidence and unresolved M2-01B dependency. |

## Waiting for the Founder

- **PFD-2:** Is the Home, Kitchen and Practical Organization niche approved? ICS records an owner approval on 2026-12-17 and no approved niche on 2026-12-22.
- **PFD-3:** Are the six campaign entries a real campaign or test fixtures? ICS Issue #51 contains both versions.
- **PFD-4:** Are the merges of ICS PR #44 and #49 ratified?
- **PFD-5:** Which stop rule applies to ICS-AFFILIATE-001 when it resumes? The 2026-12-16 reassessment proposed review points on 2027-01-12 and 2027-01-26; they were never adopted here.

## Founder decisions

| ID | Date | Decision | Status | Source |
|---|---|---|---|---|
| FD-001 | 2026-12-09 | Bounded autonomy with exception-based human approval. | IN_FORCE | portfolio/ROADMAP-2027.md |
| FD-002 | 2026-12-15 | ICS-AFFILIATE-001 replaces ICS-OR-001-HOMOLOGATION as the single delivery. | SUPERSEDED by FD-004 | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |
| FD-003 | 2026-12-17 | Home, Kitchen and Practical Organization is the first pilot niche of ICS. | DISPUTED, see PFD-2 | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51#issuecomment-7824122617) |
| FD-004 | 2026-12-18 | Biblr MVP 1 is closed as a proof of concept and MVP 2 becomes the single delivery. | SUPERSEDED by FD-006 | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/39) |
| FD-005 | 2026-12-18 | PIA becomes independent assurance only. | IN_FORCE | [link](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/main/docs/decisions/ADR-013-PIA-INDEPENDENT-ASSURANCE.md) |
| FD-006 | 2026-12-22 | ICS-AFFILIATE-001 resumes as the single delivery and Biblr MVP 2 is paused. | SUPERSEDED by FD-010 | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/47) |
| FD-007 | 2026-12-24 | Keep the four repositories and the original mission of each; no fifth project; WIP=1 for development deliveries. | IN_FORCE | [link](https://github.com/Mayerikson/ai-venture-powerhouse/pull/67) |
| FD-008 | 2026-12-24 | Proven revenue, recurrence, margin and automation come first. A first sale does not define the strategy, and products do not become permanent manual operations. | IN_FORCE | Founder instruction, Enterprise Transformation Program |
| FD-009 | 2026-12-24 | AVP receives bounded operational work through small pull requests. The AVC runtime is preserved and frozen until a benefit is proven. | IN_FORCE | Founder instruction, AVP operational transformation |
| FD-010 | 2026-12-24 | BIBLR-ENGINE-HOMOLOGATION-001 becomes the single delivery and ICS-AFFILIATE-001 is paused. Answers PFD-1. | IN_FORCE | Founder instruction, Biblr operational transformation |
| FD-011 | 2026-12-24 | Charon through the unpaid Gemini tier narrates one original vertical episode of up to 60 seconds in BIBLR-ENGINE-HOMOLOGATION-001. | IN_FORCE | Founder instruction, Biblr operational transformation |

## Governance maintenance

The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
