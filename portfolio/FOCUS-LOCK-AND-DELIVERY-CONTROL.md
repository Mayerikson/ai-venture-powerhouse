# Portfolio Focus Lock — WIP 1 and Delivery Completion

**Owner:** Founder / portfolio owner  
**Authority:** Mandatory operating policy for portfolio coordination and venture supervisors  
**Scope:** ICS, Biblr, PIA and AVP  
**Canonical machine-readable state:** active-delivery.yml  
**Human-readable board:** EXECUTION_BOARD.md, generated from YAML  
**Idea parking lot:** FUTURE-IDEA-REGISTER.md

## 1. Non-negotiable operating rule

The Founder is the sole active portfolio operator and primary source of investment. Portfolio execution uses WIP = 1 at the delivery level:

> Only one principal delivery may be ACTIVE across the four ventures at a time. Finish and obtain acceptance for that delivery before starting another principal delivery.

A bounded supporting governance change explicitly authorized by the Founder may improve the control plane without replacing the active principal delivery. It must be recorded as supporting work, must not release the WIP slot and must not activate another venture delivery.

- A delivery remains active while implementation, validation, homologation, review or a required external response is pending.
- WAITING_EXTERNAL and BLOCKED do not release the active-delivery slot.
- A different venture does not become active merely because the current delivery is waiting or blocked.
- Parallel agents may work only on compatible subordinate tasks within the same authorized delivery.
- Existing bounded manual affiliate activity may continue under its prior authorization; it does not authorize a second software build track.

## 2. Authority and source of truth

The Founder alone changes the active delivery, its priority or the approved sequence.

The single source of truth is portfolio/active-delivery.yml. The Markdown board is a generated read model and must not be edited manually. Validate and regenerate with:

    python scripts/portfolio_governance.py --check
    python scripts/portfolio_governance.py --write
    python -m unittest discover -s tests -v

Before accepting work, every supervisor reads this policy, the YAML, the generated board and the target venture's canonical README, roadmap and latest handoff.

If records conflict or are stale, report the conflict and ask the Founder; do not invent a sequence. A casual idea, brainstorm, question, tool suggestion or research result is not a priority change.

## 3. Mandatory request gate

Classify every new task before acting:

- IN-SCOPE: directly required by the active delivery or explicitly authorized bounded supporting governance work.
- CAPTURE-ONLY: useful idea not required now; preserve it without implementation.
- URGENT-EXCEPTION: immediate security incident, data loss/corruption, production outage, legal/compliance deadline or comparable material threat.
- OWNER-REPRIORITIZATION: explicit Founder instruction to replace or interrupt the active delivery.

Only IN-SCOPE work may proceed under its authorization. CAPTURE-ONLY does not create an issue, branch, PR, estimate or deadline automatically. URGENT-EXCEPTION is escalated and limited to necessary response. OWNER-REPRIORITIZATION requires the trade-off and new active delivery to be recorded.

## 4. Idea capture

Use FUTURE-IDEA-REGISTER.md as a parking lot, not a task queue. Capture only title/venture, problem, source/evidence, expected value and why it is not required now. Default state is CAPTURED. Add the trigger that would justify reopening the idea; without a trigger it stays as knowledge. Do not create an issue, branch, PR, estimate, deadline or implementation plan automatically. Promote at most one idea after active delivery acceptance and explicit owner approval.

## 5. Delivery completion gate

A delivery is not DONE merely because code was written, tests passed, a PR was opened/merged or documentation was created. Record applicable gates as PASS, PARTIAL, BLOCKED or NOT RUN:

1. Approved implementation scope.
2. Relevant tests and regression checks with exact evidence.
3. Integration and persistence/recovery checks where required.
4. Reproducible end-to-end demonstration using synthetic or authorized data.
5. Security, permissions, licensing and operational checks.
6. Known limitations, rollback/recovery and handoff.
7. Owner/reviewer acceptance.
8. Commercial validation, or explicit NOT APPLICABLE.

After acceptance, update the YAML to DONE. Before proposing or activating any next delivery, including one already planned or previously approved, apply the [Investment & Innovation Committee](INVESTMENT-AND-INNOVATION-COMMITTEE.md) comparative reinvestment review. A freeze or cancellation also requires review before a new allocation. Do not start another delivery until the Founder records the transition. Existing canonical state and WIP validation remain in force; this procedural gate does not automatically release the slot.

### 5.1 Start, continue, pause or close

An initiative is any delivery that asks for the WIP slot. Limits are written **before** it starts, in its own YAML entry (`objective`, `deadline`, `acceptance_gates`, `stop_rule`), and are not loosened after the result is known.

| Decision | Objective criteria |
|---|---|
| **Start** | All of them: the slot is free or the Founder recorded the switch; the problem has evidence appropriate to its customer and investment class (external demand for commercial claims; measured internal need or documented risk for internal investments), or the initiative is the cheapest authorized test to obtain it; one measurable acceptance result; ceilings of hours, days and cost; a written stop rule; existing capabilities checked first |
| **Continue** | At each review point: within every ceiling, and the last period produced new evidence toward the acceptance result. Commits, documents and merged PRs are not evidence |
| **Pause** | Any of them: a ceiling was reached without the acceptance result; it waits on a third party with no useful work left; the Founder prioritized another delivery. Record the checkpoint and the condition to resume |
| **Close** | Any of them: the stop rule was met twice or after one correction; the result was accepted; a legal, safety or rights gate cannot be met; the Founder decides to end it. Preserve the assets and record what was learned |

After three accepted deliveries, a commercial offer also needs a positive result per hour above the floor set by the Founder. Otherwise change the price, reduce the hours or close it.

A technical initiative needs a demonstrated blocker or risk. A new tool, agent, dashboard, database or service does not start only because it is available.

## 6. Handoff and session continuity

Every agent/session reads the canonical YAML before work and leaves a handoff update before stopping. Record active delivery ID/status, task classification, changed files/PRs/commits, exact tests and evidence, approvals, remaining blockers, limitations and exactly one next action. Update the YAML and regenerate the board only when actual portfolio state changes. Never infer hours worked from commits.

Apply [Session Continuity Protocol](SESSION-CONTINUITY-PROTOCOL.md) at every start and close. The existing handoff and final response must include an exact portable next-session prompt, positive and negative results, learning, opportunities, evidence, current authorization and stop conditions. If persistence is unavailable, mark NOT_PERSISTED and reconcile before resuming. A prompt never grants authority.

## 7. Progressive enforcement and limitations

GitHub Actions in this repository validates the machine-readable state, the WIP invariant and generated-board synchronization. This first rollout does not technically enforce the policy across every external repository or agent runtime.

To compare the recorded slot with real work, run `python scripts/portfolio_governance.py --activity` in the weekly review. It counts merges on the four `main` branches since the last transition, needs no credential and fails when a paused or frozen project received any.

Repository-level AGENTS.md files point agents to this policy. Branch protections, required checks, CODEOWNERS and human approval remain effective merge controls. Prompts and Markdown alone are not security boundaries.

## 8. Success measure

Success is measured by accepted deliveries and demonstrated user, operational or commercial value—not by ideas, tools, branches, PRs, commits or documents.

## 9. Entry and justified exceptions (GEL V1.0)
Direct repository entry is permitted; before any mutation recover current AVP authority, canonical SHA, board, target checkpoint, classification, scope, WIP and one next action. Read-only inspection is permitted within access and confidentiality limits. If authority cannot be verified, stop mutations; do not treat a local plan or prompt as permission. A direct entry with successful preflight needs no exception. For a genuine exception record project, request ID, reason/comment (mandatory), evidence, risk, alternatives, exact scope, resource ceiling, approving Founder decision/reference, expiry or stop condition, result and reconciliation in existing decision/handoff records. Missing justification or approval means pending, not authorized. Urgency does not itself authorize writes, spend, merges, priority changes or rights violations. If AVP unavailable, use read-only recovery and escalate; do not invent authority. Preserve WIP and all hard gates; reconcile after expiry or restoration. This is procedural, not a technical permission barrier.
