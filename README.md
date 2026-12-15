# AI Venture Powerhouse

**Owner:** Mayerikson  
**Role:** Institutional control plane for governance, portfolio coordination, shared engineering standards and knowledge management.

## Purpose

Coordinate independent ventures while preserving their ownership, canonical repositories, local execution authority and explicit security boundaries.

## Portfolio

- **Biblr** — independent biblical research and audiovisual production venture.
- **PIA (Portfolio Intelligence Agent)** — portfolio intelligence, evidence governance and Portfolio Execution Control.
- **ICS (Intelligence Commerce Studio)** — commercial intelligence, offer validation, content and distribution.

## Institutional coordinator

The **AI Venture Coordinator (AVC)** is a centralized, independent coordinator supervising venture supervisors through authenticated contracts, scoped access and auditable delegation. It is not a fourth venture and does not replace project-level ownership.

## Approved operating model

**Bounded autonomy with exception-based human approval.** The AVC may execute routine, reversible tasks only when the task class, target venture, tools, data scope, limits and acceptance criteria are covered by a current written authorization policy. It must request human approval for critical actions, actions outside the granted scope, policy exceptions or uncertain risk classification. It cannot expand its own permissions.

## Portfolio focus rule

**One principal delivery at a time (WIP = 1).** The Founder is the sole portfolio operator. Supervisors and agents must protect the current active delivery, preserve new ideas without implementing them, and refuse scope drift unless the Founder explicitly reprioritizes. A delivery remains active while waiting for an external review or blocked by a dependency.

- [Current Active Delivery](portfolio/ACTIVE-DELIVERY.md)
- [Portfolio Focus Lock policy](portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md)
- [Future Idea Register — parking lot only](portfolio/FUTURE-IDEA-REGISTER.md)

## Core principles

1. Venture autonomy; institutional visibility.
2. Canonical project information remains in each venture repository.
3. Least privilege, deny by default and separation of duties.
4. Approval by exception, not blanket authority.
5. Code-enforced guardrails; prompts are not security boundaries.
6. Evidence before completion claims; tamper-evident audit trail for actions.
7. Budgets, quality, risk and delivery are measured.
8. No credentials, passwords, tokens, private keys, generated binaries or build artifacts in this repository.

## Current implementation status

This repository contains the institutional documentation baseline and the first local runtime foundation. Integrations and autonomous external execution must not be considered active unless explicitly implemented, tested and recorded in `docs/STATUS.md`. The focus-lock documents are governance instructions; they do not by themselves enforce repository permissions or make the AVC runtime operational.

## Navigation

| Area | Location | Purpose |
|---|---|---|
| Institutional charter and governance | `governance/` | Authority, authorization, approvals and governance rules |
| Coordinator | `coordinator/` | Topology, delegation, communication and supervision contracts |
| Agent registry | `agent-registry/` | Biblr, PIA and ICS supervisor definitions |
| Architecture decisions | `decisions/` | Versioned ADRs and institutional decisions |
| Portfolio | `portfolio/` | Active delivery, focus lock, future ideas, portfolio register and roadmap |
| Engineering | `engineering/` | Engineering standards, harness, implementation plan and evaluations |
| Runtime | `runtime/` | Local AVC application, policy engine, storage and tests |
| Documentation | `docs/` | Status, adoption studies and cross-portfolio proposals |
| Knowledge | `knowledge/` | Knowledge governance |
| References | `references/` | External source register |
| Maintenance tools | `tools/` | Explicitly invoked repository maintenance utilities |

Start with [`AGENTS.md`](AGENTS.md) for agent instructions, [`docs/README.md`](docs/README.md) for the documentation map and [`docs/STATUS.md`](docs/STATUS.md) for verified implementation status.

## Change control

Institutional policies are versioned through pull requests and Architecture Decision Records (ADRs). Venture-specific decisions remain in the relevant venture repository unless they materially affect the whole portfolio.

## Security

Do not commit credentials, access tokens, passwords, private keys, production data or local runtime databases. Keep repository visibility and GitHub permissions under owner control.
