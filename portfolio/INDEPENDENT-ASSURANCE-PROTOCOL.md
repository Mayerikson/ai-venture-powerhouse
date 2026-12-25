# Independent assurance protocol V1.0
Effective on Founder integration. Implements AVP-side coordination only; PIA ADR-013 and its mandate prevail. PIA S0–S2 remains frozen; no S3, code, cron, permissions, new WIP or paid services. No audit is automatically commissioned.

## Three lines
Venture execution owns results and first-line evidence. AVP committee, capital control and PMO own second-line checks and remediation proposals. PIA audits, recommends and revalidates in a separate authorized context; never implements remediation, allocates capital, merges or changes priority. Founder decides. A review by the original author is self-review, not independent assurance. Separate context reduces bias but does not guarantee independence; disclose model, reviewer, conflicts and access limitations. PIA itself is reviewed by a separate reviewer.

## Risk-based engagement
Daily checks remain AVP responsibility. Request bounded read-only assurance at material investment/closure, disputed acceptance, security/rights/budget exception, material drift, or control failure. Founder authorizes scope and resource ceiling before engagement. Reuse Enterprise 360 baseline and prior evidence; inspect deltas and counterevidence, not a full audit by default. No automatic scheduling. If independent review unavailable, label NOT_INDEPENDENT and escalate material uncertainty; never manufacture assurance.

## Evidence and report
Pin repository SHAs, scope, criteria, dates, source links, test head and integrated results, sampling limits, counterexamples and missing evidence. Distinguish observed, reported, inferred and unverified. Check committee assumptions, score arithmetic and coverage, probability calibration, resource actuals, PMO traceability, acceptance, WIP and reinvestment authorization. Inspect negative cases and control bypasses in synthetic fixtures only. Keep private reports and sensitive evidence outside public GitHub; public handoff contains sanitized references only.
Use existing audit kit and handoffs. Findings: CRITICAL/HIGH/MEDIUM/LOW with impact, evidence, recommendation, owner, due date and revalidation criteria. Opinions: FAVORABLE, QUALIFIED, ADVERSE, or UNABLE_TO_CONCLUDE. AVP records response and proposes bounded remediation; Founder accepts or rejects discretionary risk. Mandatory legal/security/budget/scope gates cannot be waived by a score. Separate reviewer revalidates fixes against pinned integrated tree; preserve dissent and unresolved findings. No automatic closure from green CI.

## Current gate assurance backlog
PR #87 head and integrated CI each show 15 reinvestment tests and 45 total passing. Structural validation only: authenticity of Founder decision and evidence, required branch checks, workflow tampering, same-ID terminal field mutation and cross-repository enforcement remain unverified. Also review history edits on unchanged occupied IDs and actual resource consumption. These are explicit assurance targets, not claims of exploitation or independent findings. Before any real new allocation require review of these limitations and evidence by Founder; no automatic activation. Current MVP3 is unchanged.

## Acceptance scenarios
Original author reviews own PR -> self-review. Missing private evidence -> qualified or unable to conclude. PIA recommends correction -> AVP proposes authorized action, PIA does not implement. Green CI with missing authorization evidence -> no assurance of authorization. Frozen PIA -> read-only authorized review using existing kit, no software development.
