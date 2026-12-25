# Agent Instructions — AI Venture Powerhouse

Before accepting or starting any portfolio-related task:

1. Read portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md.
2. Read the canonical state portfolio/active-delivery.yml.
3. Read the generated board portfolio/EXECUTION_BOARD.md.
4. Check the target venture's canonical README, roadmap and latest handoff.

Portfolio WIP is one principal delivery. Do not switch projects, open unrelated issues/branches/PRs, install tools, expand architecture or begin speculative implementation while the active delivery is ACTIVE, WAITING_EXTERNAL or BLOCKED.

The YAML is the only authoritative execution state. The Markdown board is generated; never edit it directly. Run the governance validator and unit tests after state changes.

For every request, state the active delivery ID/status, classify it as IN-SCOPE, CAPTURE-ONLY, URGENT-EXCEPTION or OWNER-REPRIORITIZATION, and identify the one next action.

A Founder-authorized bounded governance maintenance task may proceed as supporting work only when the canonical YAML records that it does not replace the active delivery, release WIP or authorize a merge.

When a new idea appears, record it only in portfolio/FUTURE-IDEA-REGISTER.md as CAPTURED. Do not create an implementation task, issue, branch or PR automatically.

Only the Founder may reprioritize. Before switching, state what will be paused and the trade-off, then record the decision in YAML. Escalate urgent security incidents, data loss/corruption, production outages and immediate legal/compliance risks.

At session end, update the canonical state only when supported by evidence and leave a handoff with changed files/PRs/commits, tests, limitations, approvals and exactly one next action.

Do not claim the AVC runtime or Markdown instructions technically enforce this policy. Actual merge controls require repository permissions, branch protection, required checks and human approvals.

## Mandatory initiative intake
Before any new product, major feature or new development initiative, apply the Market-First gate in portfolio/OPERATING-PLAYBOOK.md. Ask who the customer is; do not equate Founder need with external demand. No implementation until evidence, alternatives, economic case, Founder decision and canonical WIP authorization exist. Existing approved delivery increments do not repeat discovery unless assumptions materially change. While WIP is occupied, new ideas remain CAPTURE-ONLY; no research campaign or implementation without bounded authorization. This is procedural, not technical enforcement.

## Investment committee
Apply [Investment & Innovation Committee](portfolio/INVESTMENT-AND-INNOVATION-COMMITTEE.md) within Market-First and Focus Lock. Capture-only remains the default for new ideas during occupied WIP. Before any new principal delivery or material reinvestment, require a fresh comparative recommendation and explicit Founder decision; a roadmap is not authorization. No committee opinion overrides canonical authorization or hard gates.

## Unified entry and continuity
Use [COMECE POR AQUI](README.md), including [Opportunity Radar](portfolio/ENTERPRISE-OPPORTUNITY-RADAR.md), [Dynamic Prioritization](portfolio/DYNAMIC-PRIORITIZATION-AND-ENTERPRISE-BACKLOG.md) and [Session Continuity](portfolio/SESSION-CONTINUITY-PROTOCOL.md). Default to bounded read-only Daily Start when no specific request exists; no new collector or automatic priority change. End with an exact portable prompt and existing handoff when authorized, or NOT_PERSISTED fallback. Current canonical authority prevails.

## GEL V1.0 project launcher
Apply Focus Lock section 9 before mutations even on direct entry. For a selected project, use the README launcher and Session Continuity to resolve current authority, integrated checkpoint and exactly one permitted action, then generate its portable prompt without executing. Genuine exceptions require mandatory justification and explicit approval; no prompt grants authority. No technical enforcement implied.
