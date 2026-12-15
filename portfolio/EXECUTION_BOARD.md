# Portfolio Execution Board

> Generated from portfolio/active-delivery.yml. Edit the YAML source, not this file.

**Last reconciled:** 2026-12-15  
**Portfolio WIP:** 1 principal delivery  
**Enforcement:** progressive

## Active delivery

### ICS-OR-001-HOMOLOGATION — ICS

- **Status:** ACTIVE
- **Objective:** Reconcile the merged Opportunity Radar, Gate Hardening and Campaign Source Intake work against their approved acceptance criteria, preserve the zero-cost/offline boundary, and obtain explicit owner acceptance before opening the next principal delivery.
- **Effort target:** 18 hours / 3 days; not a calendar deadline.
- **Repository:** https://github.com/Mayerikson/intelligence-commerce-studio
- **Next action:** Close the remaining ACL/SHA and smoke-evidence gaps, then record the authenticated local workbook-import demonstration and request explicit Founder acceptance; do not start hybrid infrastructure yet.

## Evidence and linked PRs

| Evidence | State | Reference |
|---|---|---|
| Opportunity Radar PR #49 | CLOSED_MERGED_2026-12-15; Windows 10 evidence recorded separately; exact tested-SHA-to-merge provenance still to reconcile. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/49) |
| Gate Hardening PR #44 | CLOSED_MERGED_2026-12-15; technical offline report AC01–AC08 PASS; independent review and LIVE01 NOT_RUN. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/44) |
| Campaign Source Intake PR #56 | CLOSED_MERGED_2026-12-15; four hosted CI jobs PASS; original workbook import into operational database NOT_RUN. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/pull/56) |
| Manus audit | Original audit artifact recovered in Library as 'Markdown colado(20261215-142743).md'; findings mapped: authorization documentation PASS; Windows ACL PARTIAL; partial re-import PASS; smoke evidence PARTIAL. | Not linked |
| Opportunity Radar offline CI | PASS_REPORTED_IN_PR; 172 Linux / 175 Windows tests, integration, restart/restore and unauthenticated Streamlit smoke. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/actions/runs/49571538674) |
| Gate Hardening offline CI | PASS_REPORTED_IN_PR; 161 tests per platform; AC01–AC08 technical offline PASS. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/actions/runs/49199857856) |
| Windows 10 native evidence | Windows 10 build 19045 / Python 3.12.15: 175/175 tests, integrations and smoke PASS; ACL verifier TRUE. Tested SHA 0297fe90... versus main snapshot 0dfe646... compares DIVERGED (3 commits ahead, 39 behind; 54 changed paths). This evidence is not proof of the integrated tree. Windows 11 NOT_RUN. | [link](https://github.com/Mayerikson/intelligence-commerce-studio/blob/feat/opportunity-radar-001-local-mvp/docs/validation/evidence/ics-affiliate-001/windows-10-2026-12-15.md) |

## Acceptance gates

| Gate | Status |
|---|---|
| P2 — authorization documentation | PASS — ACCEPTANCE-CRITERIA.md recognizes only local/offline approval; cloud/LIVE01 and other gates remain separate. |
| P2 — partial re-import contract | PASS — omitted optional fields preserved; explicit divergence rejected; regression test present. |
| P2 — Windows ACL policy | PARTIAL — implementation and hosted Windows CI PASS; Windows 10 verifier TRUE; Windows 11 NOT_RUN; raw SDDL evidence and tested-SHA provenance incomplete. |
| P3 — reproducible HTTP smoke evidence | PARTIAL — expanded CI artifact records SHA/environment/endpoints/status/exit code and no DB without token; exact command and full manifest correspondence still incomplete. |
| Linux and Windows hosted offline CI | PASS — Opportunity Radar 172/175, Gate Hardening 161/161 per platform, Campaign Source Intake four jobs PASS. |
| Native Windows 10/11 validation | PARTIAL — Windows 10 PASS on a divergent local snapshot (3 ahead / 39 behind main; 54 changed paths), not attributable to merged tree; Windows 11 NOT_RUN. |
| Authenticated end-to-end owner demonstration and original workbook import | NOT_VERIFIED — operational workbook import NOT_RUN. |
| Founder acceptance | PENDING |

## Scope lock

### Allowed

- Link the Manus audit artifact and map each of the four owner-approved findings to merged code and regression evidence.
- Reconcile the exact Windows 10 tested snapshot and ACL evidence with the merged Opportunity Radar code; preserve Windows 11 as NOT_RUN.
- Record the authenticated local end-to-end demonstration and intended operational workbook import, with no production data changes outside the approved local workflow.
- Update evidence, handoff and acceptance records for this same delivery.

### Not authorized

- Enable real external providers, LIVE01, Telegram, cloud deployment, paid services, spending or publication.
- Start the hybrid infrastructure delivery or another principal delivery before this delivery is accepted and the Founder records the WIP transition.
- Perform additional merges, change active priority, or expand scope without the required explicit owner approval.

## Other ventures

| Venture | State | Rule |
|---|---|---|
| BIBLR | QUEUED_NOT_ACTIVE | Preserve its roadmap and evidence; no new principal delivery until ICS is accepted or the Founder explicitly reprioritizes. |
| PIA | FROZEN_NOT_ACTIVE | Maintenance only for urgent incidents or explicitly authorized supporting governance work. |
| AVP | GOVERNANCE_CONTROL_PLANE | Maintain portfolio governance; this supporting PR does not activate a separate venture delivery. |

## Governance maintenance

The approved governance-board implementation is supporting control-plane work only. It does not replace the active ICS delivery, release WIP, change priority or authorize merges.

## Update protocol

1. Update portfolio/active-delivery.yml only when supported by evidence or an explicit owner decision.
2. Run python scripts/portfolio_governance.py --write to regenerate this board.
3. Run python scripts/portfolio_governance.py --check and the governance unit tests.
4. Record handoff and evidence links; never infer completion from commits or PR counts.
