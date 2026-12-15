# Portfolio Innovation Review 2027 — Second Batch and Operating Cadence

**Date:** 2026-12-15  
**Institutional repository:** AI Venture Powerhouse (AVP)  
**Status:** owner-provided research assessment and portfolio recommendations; not an implementation authorization  
**Related record:** `docs/PORTFOLIO-INNOVATION-REVIEW-2027.md` (merged through PR #13)

## 1. Executive decision

The second Perplexity batch contains many tools and proposals, but only a small subset is relevant to current portfolio milestones.

The recommended direction is to protect the current work and prioritize measurable outcomes over tool adoption:

- **ICS:** complete Opportunity Radar 001 homologation; adopt sales/outcome-based campaign evaluation rather than views or follower count alone.
- **Biblr:** protect the first complete episode; evaluate Docling and WhisperX only after a demonstrated document-extraction or subtitle-alignment bottleneck.
- **PIA:** continue its current validated vertical slice and database milestone; do not add Metabase or a second dashboard before a real analytical need exists.
- **AVP:** compare security skills against existing policies and checklists; do not install another runtime or grant agent execution permissions.
- **Portfolio cadence:** prefer continuous flow with short, bounded work units (“bolts”) and a weekly evidence-based review over mandatory two-week task batches.

This record does not authorize code changes, new tools, new services, API calls, budget, permission changes, or changes to the approved portfolio commitments.

## 2. Second-batch idea dispositions

Classifications below are portfolio recommendations based on the supplied Perplexity report and current project context. Tool maintenance, licensing, security, current feature availability and exact cost have not all been independently verified in this record.

| Idea | Project | Disposition | Reason / entry condition |
|---|---|---|---|
| Influence metrics tied to sales | ICS | **A — adopt as a decision rule; implement after current homologation** | Campaigns must not be selected or declared successful using views, reach or followers alone. Track qualified audience, tracked clicks, attributed orders, approved commission and cost per order where the platform actually exposes the data. |
| “Business before app” | ICS | **A — adopt now as a prioritization principle** | Every proposed feature must identify a real offer, buyer, commercial hypothesis and evidence that would validate or reject it. Do not use this principle to postpone a bounded real-world launch indefinitely. |
| Docling | Biblr / PIA | **C — later experiment** | After Biblr's first episode, process 10 representative PDFs and compare extraction quality, reading order, tables, provenance and manual correction effort. Consider PIA only if its actual document-ingestion needs justify it. |
| WhisperX | Biblr | **C — conditional experiment** | Test only if current subtitles or word-level alignment are a measured bottleneck. Compare a short sample against the existing pipeline before adopting. Do not replace the current narration/render pipeline preemptively. |
| AVP security/knowledge skills | AVP | **C — documentation-only gap analysis** | Compare candidate checklists against existing authorization, engineering, audit and validation policies. Import only non-duplicative controls. A skill is guidance, not a permission grant or security boundary. |
| changedetection.io | ICS | **C — narrow experiment on permitted public pages only** | Possible use for public pages where automated monitoring is permitted. Do not use against authenticated marketplace panels or as a workaround for marketplace API restrictions. No deployment until a concrete source and lawful/contractual basis are approved. |
| Postiz | ICS | **D — retain as alternative only** | Existing OpenPost decision remains in force. Reconsider only if OpenPost has a demonstrated capability gap that outweighs migration, hosting, maintenance and license implications. |
| Dify | None currently | **E — do not adopt** | Adds a separate LLM application runtime and overlaps existing project stacks and evaluation/governance controls without a demonstrated need. |
| Metabase | PIA / ICS | **D — defer** | Existing dashboards and planned interfaces should be validated first. Reconsider only if users need analytical exploration that the native interfaces cannot reasonably provide. |
| Activepieces | ICS | **E — do not adopt now** | No demonstrated workflow gap requiring another automation runtime; current scheduler and project services remain the baseline. |
| Browser automation / Firecrawl / Scrapling | ICS | **E for marketplace/authenticated sources; C only for explicitly permitted public sources** | Do not scrape marketplaces or authenticated panels. Use official, authorized APIs for marketplace data. Public-source experiments require terms and legal review. |
| ComfyUI / HyperFrames / OpenMontage / Voice Studio | Biblr | **D — future roadmap only** | Existing FFmpeg, renderer, narration and storyboard pipeline remain the baseline until the first episode is complete. Revisit only against a specific quality or throughput gap. |
| CRM / support / forms / e-signature / invoicing tools | ICS | **D — later, after demand** | Do not build customer-operations infrastructure before there is a validated offer and actual customer/support volume. Select tools based on measured workflow needs and privacy obligations. |

### 2.1 Campaign outcome measurement for ICS

The report's central commercial lesson is sound: reach is not revenue. Its example comparing a high-view creator post with a lower-view brand post is treated as a reported case, not independently verified evidence in this record.

Proposed decision fields, where reliable data is available:

- audience geography and fit;
- audience overlap with the intended buyer;
- tracked clicks;
- attributed orders;
- approved/paid commission, distinguished from pending commission;
- campaign cost;
- cost per attributed order;
- net contribution after costs.

Do not infer sales from views, likes, follower growth, listing sold_quantity, or an unverified attribution estimate. Where attribution data is unavailable, label it `UNKNOWN`, not zero and not success.

The existing ICS scorecard and commercial evidence model remain canonical. This proposal does not authorize a second score, a changed score rubric, or a schema migration. First determine whether the existing scorecard can represent these fields without duplicating metrics.

### 2.2 Tool-specific pilot gates

**Docling pilot**
- Entry: Biblr first episode complete, or a separately approved blocker showing document parsing prevents it.
- Dataset: 10 representative, rights-cleared PDFs already used in the project.
- Compare: text accuracy, heading/reading order, tables, references/provenance, OCR errors, manual correction time, CPU/RAM and runtime.
- Exit: adopt only if measured quality or time savings justify dependency and maintenance.

**WhisperX pilot**
- Entry: measured defect in current subtitle timing, word alignment or diarization.
- Dataset: a short, rights-cleared sample from the existing pipeline.
- Compare against current output; inspect timestamps, word alignment, speaker labels, language behavior, hardware/runtime and model/license dependencies.
- Exit: no replacement unless the pilot proves a material improvement.

**AVP security-skills review**
- Compare each candidate skill with current authorization policy, engineering harness, validation/evals, secret handling, audit and human-approval controls.
- Record each finding as covered, partially covered, missing, or not applicable.
- Import only missing guidance as Markdown/checklist changes after owner review.
- Never treat skill instructions as an executable policy enforcement boundary.

**changedetection.io**
- No marketplace, authenticated account, or anti-bot circumvention use.
- Require a named public URL, permission/terms assessment, polling interval, data-retention rule and owner approval before any experiment.
- Prefer official feeds/APIs where offered.

## 3. Portfolio operating cadence: continuous flow plus weekly review

### 3.1 Decision

A mandatory two-week sprint package is not the best default for this portfolio's current scale and AI-assisted development pattern. However, eliminating the review cadence would remove the control that keeps fast execution aligned with outcomes.

Recommended model:

**Continuous flow + short bounded work units (“bolts”) + weekly evidence-based portfolio review.**

The word “bolt” is a work-unit label, not permission to skip planning, acceptance, testing, review or human approval. This recommendation is consistent with the supplied analysis that AI can shorten implementation while customer validation, architecture review, prioritization and owner accountability still require time.

### 3.2 Keep from sprint discipline

- One explicit outcome objective per active workstream.
- Acceptance criteria defined before work starts.
- A visible work-in-progress limit.
- Review of demonstrated evidence, not task completion claims.
- Short retrospective: what blocked progress, what created rework, what should repeat.
- Definition of Done covering tests, documentation, security, rollback and owner acceptance as applicable.

### 3.3 Remove as default ceremony

- Mandatory two-week task batches.
- Story points and velocity as primary performance measures.
- Waiting until the end of a sprint to release an independently approved low-risk deliverable.
- Daily meetings that do not resolve a blocker or decision.
- False precision in estimating AI-assisted work.

### 3.4 Proposed weekly loop

| Moment | Activity | Required output |
|---|---|---|
| Start of week | 30-minute portfolio review | One principal outcome per project or an explicit hold; owner and acceptance evidence |
| During the week | Pull the next bounded bolt only when capacity exists | Small diff, testable result, clear stop condition |
| End of week | Evidence review and short retrospective | Accepted/rejected/blocked decision, evidence link, next action |
| End of month | Portfolio review | Reassess priorities, cost, WIP, risk and allocation against the latest approved PEC |

Daily check-ins are optional and asynchronous by default. They should be used only when they resolve a dependency or blocker.

### 3.5 Bolt entry and exit gates

A bolt may start only when:
1. It supports an approved project outcome.
2. Its scope and owner are clear.
3. Acceptance criteria and stop conditions are written.
4. Dependencies and data/permission boundaries are known.
5. Its work-in-progress slot is available.

A bolt is complete only when:
1. The acceptance criteria are demonstrated.
2. Relevant tests and regression checks pass.
3. Evidence and source references are recorded.
4. Documentation and rollback notes are updated where needed.
5. Human approval is obtained for publication, merge, spending, external communication or other gated actions.

A bolt may end as `ACCEPTED`, `REJECTED`, `BLOCKED` or `DEFERRED`. “Code written” is not a completion state.

### 3.6 WIP and project focus

Keep each venture independent and avoid starting multiple new initiatives merely because AI makes implementation appear cheap. Use the latest approved Portfolio Execution Contract (PEC) as the authority for capacity allocations. Any historical allocation figures repeated in the supplied analysis are not treated as a new approved commitment by this document.

Proposed focus gates:
- **ICS:** one commercial offer/opportunity outcome and completion of the current Opportunity Radar homologation.
- **Biblr:** one first complete episode outcome; do not add production tools until a measured blocker exists.
- **PIA:** one verified technical slice at a time, with real database behavior and acceptance evidence.
- **AVP:** one governance/engineering decision at a time, with policy and audit evidence.

## 4. Measurement principles

Measure outcomes and decision quality rather than volume of activity.

| Area | Useful measure | Anti-pattern |
|---|---|---|
| ICS commercial | Attributed approved orders, approved commission, cost per order, net contribution | Views or followers treated as sales |
| Biblr production | Accepted episode/block, source traceability, editorial corrections, render reliability | Number of tools installed or prompts written |
| PIA | Accepted criteria with real persistence/recovery evidence | Number of endpoints or screens built |
| AVP governance | Policy coverage, denied unauthorized actions, audit completeness, accepted decisions | Number of agents or skills installed |
| Portfolio flow | Lead time, blocked time, WIP, acceptance/rejection reasons | Story points or commits as a proxy for value |
| AI operations | Cost per accepted task, with failed/rejected runs visible | Token reduction without quality control |

Do not establish numerical targets before a reliable baseline exists. Separate measured values, estimates and unknowns.

## 5. Next 30-day portfolio direction

These are proposed priorities, subject to current project gates and owner approval:

1. **ICS:** finish independent audit and homologation of Opportunity Radar 001; only then consider a bounded scorecard/playbook change for sales-based campaign evaluation.
2. **Biblr:** protect the first complete episode. Docling and WhisperX remain gated experiments after the episode or a proven blocker.
3. **PIA:** continue the current approved milestone; no Metabase or new ingestion stack without a demonstrated gap.
4. **AVP:** perform a read-only comparison of candidate security skills with existing controls; do not install another runtime.
5. **Portfolio:** use the weekly review and bolt gates to select work, not a new two-week task batch.

This document does not supersede the approved PEC, existing venture roadmaps, project backlogs, PRs, issues, ADRs or authorization grants.

## 6. Evidence and verification limits

- The second-batch analysis is owner-provided Perplexity material dated 2026-12-15.
- Its tool descriptions, maintenance status, licensing, cost and estimated effort are not independently certified by this record.
- The reported creator-performance example is not independently verified here.
- No external API, website monitor, scraper, paid service, tool installation or model integration was activated.
- No live campaign metrics, customer orders, commission or revenue were retrieved.
- The cadence recommendation is a portfolio governance proposal, not evidence that every venture has already adopted it.

Before adopting any named tool, verify its current official documentation, license, maintenance, security posture, hardware requirements, and operating cost.

## 7. Governance and non-authorization

This is a documentation-only addendum to the merged Portfolio Innovation Review PR #13.

It does not:
- modify application code or databases;
- change the existing ICS scorecard or scoring rubric;
- authorize marketplace scraping or authenticated-page monitoring;
- authorize installation or deployment of Docling, WhisperX, changedetection.io, Postiz, Dify, Metabase, Activepieces, ComfyUI or other tools;
- authorize paid infrastructure, credentials, external APIs, publishing, purchasing or customer outreach;
- change project permissions, supervisor grants, branch protections or merge rules;
- change the approved PEC allocation or any venture roadmap;
- alter or unblock the Manus audit of ICS PR #49.

All pilots, policy adoption and implementation require separate owner approval and project-specific acceptance criteria.
