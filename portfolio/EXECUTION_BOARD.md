# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-17  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### BIBLR-CORE-001 — BIBLR

- **Status:** ACTIVE
- **Objective:** Complete and validate the Biblr audiovisual MVP through the approved C0–C7 sequence, using DSS001 as the first documentary production, with traceable research, human source/claim approval, rights-cleared assets, voice validation, rendering, quality control and a reproducible handoff.
- **Effort target:** 20 hours / 7 days; not a calendar deadline.
- **Repository:** https://github.com/Mayerikson/Biblr
- **Next action:** Owner runs the existing DSS001 local source-capture runbook with a backup of the current SQLite Research Store, then exports DSS001-capture.json and DSS001-review-queue.json for evidence-based continuation.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Biblr canonical repository main baseline | Current main SHA confirmed during reprioritization; latest source/research documentation includes PR #155 integration. | [link](https://github.com/Mayerikson/Biblr/commit/19b4ef4d7307ce6c906b99f9a522d2453ee33949) |
| DSS001 public source-access reconciliation PR #157 | OPEN; documentation-only; status check 'testes' SUCCESS on head 4e04df412f2ad691dedae003fd5132ee249b4ca7; not equivalent to local Research Store capture or human source/claim approval. | [link](https://github.com/Mayerikson/Biblr/pull/157) |
| Piper Voice lifecycle PR #154 | OPEN; consolidation branch based on older main ce210418; requires rebase/base reconciliation, CI, independent review and local Windows Piper validation; not merged. | [link](https://github.com/Mayerikson/Biblr/pull/154) |
| Bible Content Protection roadmap PR #156 | OPEN; post-MVP roadmap documentation only; not part of C0–C7 critical path. | [link](https://github.com/Mayerikson/Biblr/pull/156) |
| ICS delivery issue #51 | Preserved; software delivery paused by explicit Founder reprioritization on 2026-12-17. Existing artifacts and bounded manual experiment are not cancelled. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51) |

## Acceptance gates

| Gate | Status |
|---|---|
| C0–C7 baseline reconciled against current main, tests and local state | PARTIAL — current repository and PR state inspected; full local C0–C7 gate reconciliation NOT_RUN. |
| DSS001 eight-source capture and hash-preserving Research Store persistence | NOT_RUN — public access check exists; local ingestion not evidenced. |
| Human source verification and append-only claim approval | PENDING — mandatory per-source and per-claim decisions remain. |
| Scene 12 scholarly evidence closure | BLOCKED — precise scholarly locators for both claims remain unresolved. |
| Rights-cleared asset registry and visual continuity | PENDING — documentary audits exist; per-asset rights clearance not complete. |
| Voice lifecycle and rights validation | PARTIAL — local Piper lifecycle PR open; Windows homologation and rights review NOT_RUN. |
| Human episode approval bound to current content/evidence hashes | NOT_RUN. |
| DSS001 render, subtitles, audio mix and technical QC | NOT_RUN. |
| Reproducible end-to-end dry-run and owner acceptance | PENDING. |

## Scope lock

### Allowed

- Continue only the approved Biblr C0–C7 MVP sequence; verify the exact current state of each gate before implementation.
- Use DSS001 as the first production candidate; preserve the existing SQLite Research Store, source manifest, evidence hashes and append-only human review ledgers.
- Run and validate the existing local DSS001 source-capture and review-queue workflow; distinguish captured, UNVERIFIED, VERIFIED, APPROVED and blocked states.
- Resolve the remaining factual evidence gaps for individual claims, including the Isaiah 53:11 and 2:9b–10 scene-12 claims, before editorial approval.
- Continue voice lifecycle work only where it is a dependency of the C0–C7 sequence; validate Piper locally and keep external Charon/TTS fail-closed until separately authorized.
- Complete media rights/provenance, human approval, render and QA gates in sequence; use synthetic/offline tests where real production prerequisites are absent.
- Maintain HANDOFF.md, CHANGELOG.md, tests and evidence with exact SHA references for every material change.
- Preserve BCP as an approved post-MVP roadmap item; do not implement it during this delivery.

### Not authorized

- No paid APIs, hosting, voice generation, model downloads or recurring services; incremental budget remains R$ 0 absent new approval.
- No real TTS dispatch, external service activation, public publication, social posting or distribution without the relevant explicit approval and valid gates.
- No automatic approval of sources, claims, assets, voices or episodes; human review and hash-bound append-only decisions remain mandatory.
- No merge of open Biblr PRs solely because checks pass; inspect base/head, diff, required checks and independent review first.
- Do not treat browser access checks as Research Store ingestion or mark sources VERIFIED from metadata alone.
- Do not use institutional images/audio/video without asset-specific rights and attribution evidence.
- Do not expand into BCP, Affiliate Commerce, Audience Intelligence or unrelated features before C0–C7 completion.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| ICS | PAUSED_NOT_ACTIVE | ICS-AFFILIATE-001 is paused by explicit Founder reprioritization on 2026-12-17. Preserve all work, PRs, selected products and the existing bounded manual WhatsApp experiment; no further principal ICS software delivery until the Founder reactivates it. |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work; do not expand S0-S2 while frozen. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance and reconcile the single WIP state; no separate venture delivery. |

## Governance maintenance

The portfolio governance board is the control plane for the active delivery. It does not authorize merges, spending, external activation or actions outside the recorded scope.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
