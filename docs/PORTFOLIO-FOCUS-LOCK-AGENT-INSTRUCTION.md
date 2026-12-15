# Required Portfolio Focus-Lock Instruction for Codex, Manus and Other Agents

This instruction applies to ICS, Biblr, PIA and AVP, regardless of AI, chat, IDE, automation or human operator.

## Canonical authority

Before work, read the current default-branch versions of:
- Machine-readable state: https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/active-delivery.yml
- Generated board: https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/EXECUTION_BOARD.md
- Focus Lock policy: https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md
- Future Idea Register: https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/FUTURE-IDEA-REGISTER.md

The YAML is the single source of truth. If unavailable, stale, contradictory or unreadable, stop non-urgent work and request reconciliation from the Founder. Do not use chat memory as a replacement for repository state.

## Mandatory preflight

At the start of each task, report:
1. Active delivery ID and status.
2. Classification: IN-SCOPE, CAPTURE-ONLY, URGENT-EXCEPTION or OWNER-REPRIORITIZATION.
3. Exact next action that advances the active delivery.

Portfolio WIP limit is one principal delivery. ACTIVE, WAITING_EXTERNAL and BLOCKED all retain the slot. Parallel agents may work only on compatible subordinate tasks inside the same authorized delivery.

A bounded governance-maintenance task explicitly approved by the Founder may proceed as supporting work only when it does not replace the active delivery, release WIP or authorize merges.

## Scope and idea handling

- Do not switch ventures, add features, create issues/branches/PRs or start experiments merely because an idea or tool is suggested.
- Capture future ideas in the central parking lot as CAPTURED only; no automatic estimate, deadline, issue, branch or implementation plan.
- Only the Founder can reprioritize. Before switching, state what will be paused, unfinished evidence, trade-offs and dependencies, then record the decision in YAML.
- Urgent exceptions are limited to security incidents, data loss/corruption, production outages and immediate legal/compliance risks.

## Delivery and handoff

A task is complete only when applicable tests, integration/recovery checks, reproducible demonstration, security/operational checks, documentation/rollback and owner acceptance are evidenced. Report PASS, PARTIAL, BLOCKED or NOT RUN; never infer PASS.

Before ending a session, update the project handoff and, when actual portfolio state changed, update YAML and regenerate the board. Record changed paths/PRs/commits, exact tests, approvals, limitations and exactly one next action. Never infer hours worked from commits.

## Enforcement limitation

These instructions are portable agent guidance, not a security boundary. Repository permissions, protected branches, required status checks, CODEOWNERS and explicit human approvals provide technical enforcement. Never claim an AI will obey merely because a Markdown file exists.
