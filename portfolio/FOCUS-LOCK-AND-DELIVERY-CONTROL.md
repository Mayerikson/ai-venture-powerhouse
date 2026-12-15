# Portfolio Focus Lock — WIP 1 and Delivery Completion

**Owner:** Founder / portfolio owner  
**Authority:** Mandatory operating policy for portfolio coordination and venture supervisors  
**Effective on merge:** This policy becomes the default focus-control rule after owner approval through merge.  
**Scope:** ICS, Biblr, PIA and AVP  
**Canonical state:** [ACTIVE-DELIVERY.md](ACTIVE-DELIVERY.md)  
**Idea parking lot:** [FUTURE-IDEA-REGISTER.md](FUTURE-IDEA-REGISTER.md)

## 1. Non-negotiable operating rule

The Founder is the sole active portfolio operator and primary source of investment. Portfolio execution therefore uses **WIP = 1 at the delivery level**:

> Only one principal delivery may be ACTIVE across the four ventures at a time. Finish and obtain acceptance for that delivery before starting another principal delivery.

This is a focus-control rule, not a prohibition on recording ideas or maintaining already-authorized, bounded operations.

- A delivery remains ACTIVE while implementation, validation, homologation, review or a required external response is pending.
- WAITING_EXTERNAL and BLOCKED do **not** release the active-delivery slot.
- A different venture does not become active merely because the current delivery is waiting, difficult or temporarily blocked.
- Work by multiple agents may be parallelized only when it is a subordinate part of the same active delivery, with compatible scope and authorization.
- Existing authorized, bounded operational activity that is not a new software-development delivery may continue if it does not displace the active delivery. The manual affiliate publishing experiment under ICS is an example: it is a commercial learning activity, not permission to open a second software build track.

## 2. Authority and source of truth

The Founder is the only person who can change the active delivery, its priority, or the approved sequence of principal deliveries.

The supervisor must read, before accepting work:
1. this policy;
2. [ACTIVE-DELIVERY.md](ACTIVE-DELIVERY.md);
3. the latest owner-approved portfolio execution control and the target venture's canonical roadmap/handoff.

Priority order comes from the latest owner-approved portfolio/project records. This policy does not silently rewrite those priorities. If records conflict or are stale, the supervisor must report the conflict and ask the Founder; it must not invent a new sequence.

A casual idea, brainstorm, question, tool suggestion, research result, or request to “look into” something is **not** a priority change.

## 3. Mandatory request gate

Before starting any new task, branch, issue, PR, implementation, tool installation, integration or experiment, the supervisor must classify it:

- **IN-SCOPE:** directly required to complete the active delivery and its acceptance criteria.
- **CAPTURE-ONLY:** useful idea that is not required for the active delivery.
- **URGENT-EXCEPTION:** immediate security incident, data loss/corruption, production outage, legal/compliance deadline or comparable material threat.
- **OWNER-REPRIORITIZATION:** explicit instruction from the Founder to replace or interrupt the active delivery.

Only IN-SCOPE work may proceed under the active delivery's existing authorization. CAPTURE-ONLY work is recorded but not started. URGENT-EXCEPTION work is escalated immediately and limited to containment/necessary response. OWNER-REPRIORITIZATION requires the trade-off and new active delivery to be recorded.

Do not treat a broad request, enthusiasm, repeated discussion, or an agent's recommendation as authorization to switch.

## 4. Required response when a new idea appears

The supervisor should be direct and should not argue, over-plan or create extra ceremony. Use this response pattern:

> “Essa ideia pode ser válida, mas está fora da entrega ativa **[ID — nome]**. Vou registrá-la como **CAPTURED** no registro de ideias, sem abrir issue, branch, PR ou implementação. A prioridade continua sendo **[entrega ativa]**. Retomamos essa ideia somente depois de concluir a entrega atual ou se você decidir explicitamente trocar a prioridade.”

If the request is ambiguous, ask only whether the Founder is proposing an idea for later or explicitly changing the active delivery. Do not ask when the instruction is clearly capture-only.

## 5. How the Founder changes focus

The Founder may interrupt or replace the active delivery at any time. Before doing so, the supervisor must show the consequence in one concise statement:

- current delivery and its exact state;
- work/evidence that would remain unfinished;
- proposed new delivery;
- impact of pausing the current delivery;
- whether any external dependency or approval would be abandoned.

Record the decision in [ACTIVE-DELIVERY.md](ACTIVE-DELIVERY.md), including the Founder instruction and date. Then, and only then, release the old WIP slot and activate the new delivery.

An explicit Founder instruction that clearly says to stop/pause the current delivery and start another counts as reprioritization. Brainstorming or asking for an assessment does not.

## 6. Idea capture without backlog inflation

Ideas must not be lost, but they must not become an infinite active backlog.

Use [FUTURE-IDEA-REGISTER.md](FUTURE-IDEA-REGISTER.md) as a **parking lot**, not as a task queue.

For each new idea, capture only:
- short title and target venture;
- problem/opportunity in one or two sentences;
- source/evidence or mark it as an assumption;
- expected value;
- why it is not required for the active delivery.

Default status is `CAPTURED`. Do not automatically create an issue, estimate, deadline, branch, PR, implementation plan or acceptance commitment. Do not repeatedly re-rank the parking lot.

At the completion of the active delivery, the Founder and supervisor may review the existing approved priorities and, if useful, promote **at most one** parked idea into a future delivery. Existing approved work takes precedence over speculative ideas unless the Founder decides otherwise.

The innovation-review documents remain the historical record of research. They are not an authorization to implement every idea they contain.

## 7. Delivery completion gate

A delivery is not DONE merely because code was written, tests passed, a PR was opened/merged or documentation was created.

The supervisor must verify the applicable acceptance criteria and record:
1. implementation completed within approved scope;
2. relevant tests and regression checks, with exact evidence;
3. integration and persistence/recovery checks where required;
4. a reproducible end-to-end demonstration using synthetic or authorized data;
5. security, permission, licensing and operational checks applicable to the delivery;
6. known limitations, rollback/recovery and handoff;
7. owner/reviewer acceptance;
8. commercial validation or an explicit statement that it is not applicable to this delivery.

Report each gate as `PASS`, `PARTIAL`, `BLOCKED` or `NOT RUN`. Never turn missing evidence into PASS. After the delivery is accepted, update [ACTIVE-DELIVERY.md](ACTIVE-DELIVERY.md) to DONE and propose the next already-approved delivery; do not start it until the Founder/supervisor transition is recorded.

## 8. Current active delivery

The current focus is recorded separately in [ACTIVE-DELIVERY.md](ACTIVE-DELIVERY.md). On the effective date of this policy, it is the existing ICS Opportunity Radar homologation/review path, including the pending Manus independent audit and the PR #44/PR #49 dependency. No new feature or unrelated venture delivery may displace it while the audit is pending.

This statement records the current focus; it does not change PR states, authorize a merge, or grant new external API permissions.

## 9. Exceptions and guardrails

Only the following may justify immediate interruption:
- active security incident or suspected credential compromise;
- data loss, corruption or imminent irreversible damage;
- production outage affecting users;
- legal/compliance deadline or immediate material risk;
- explicit Founder reprioritization.

A supervisor may recommend an exception but cannot silently change the roadmap. Stop unrelated writes while escalating.

This is a work-prioritization policy, not a security boundary. Prompts and Markdown do not replace repository permissions, code-enforced authorization, protected branches or explicit human approvals.

## 10. Success measure

The portfolio succeeds by completing accepted deliveries and proving user, operational or commercial value—not by the number of ideas, tools, branches, PRs, commits or documents produced.

The supervisor's job is to protect the Founder's focus, preserve useful ideas without activating them, and repeatedly bring execution back to the one approved delivery.
