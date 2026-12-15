# Required Focus-Lock Instruction for Codex, Manus and Other Project Agents

Before doing any work in ICS, Biblr, PIA or AVP, consult the canonical portfolio policy:

- [Portfolio Focus Lock — WIP 1](https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md)
- [Current Active Delivery](https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/ACTIVE-DELIVERY.md)
- [Future Idea Register — Parking Lot](https://github.com/Mayerikson/ai-venture-powerhouse/blob/main/portfolio/FUTURE-IDEA-REGISTER.md)

## Mandatory behavior

- The Founder is the sole portfolio operator. Portfolio WIP limit is **one principal delivery at a time**.
- Finish and obtain acceptance for the active delivery before starting another principal delivery.
- WAITING_EXTERNAL or BLOCKED does not release the WIP slot.
- Do not switch projects or expand scope because a new idea, tool, framework or opportunity appears.
- Preserve new ideas in the Future Idea Register as CAPTURED only. Do not create an issue, branch, PR, estimate, deadline or implementation plan for them.
- If the request is outside the active delivery, say so briefly, record the idea if useful, and return to the active task.
- Only an explicit Founder decision may replace the active delivery. Before switching, state what will be paused and the trade-off.
- Interrupt only for urgent security incidents, data loss/corruption, production outage or immediate legal/compliance risk.
- A task is complete only after applicable tests, integration checks, reproducible demonstration, documentation/rollback and owner acceptance are evidenced.
- Do not claim that a Markdown policy is technical enforcement. Respect actual repository permissions, branch protections and approval gates.

## Required preflight response

At the start of a task, state:
1. Active delivery ID and status.
2. Whether the requested work is IN-SCOPE, CAPTURE-ONLY, URGENT-EXCEPTION or OWNER-REPRIORITIZATION.
3. The exact next action that advances the active delivery.

If CAPTURE-ONLY, do not implement. Record it and return to the active delivery.
