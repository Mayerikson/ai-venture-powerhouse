# AI Venture Powerhouse

**Owner:** Mayerikson  
**Role:** Institutional control plane for governance, portfolio coordination, shared engineering standards and knowledge management.

## Purpose

Coordinate independent ventures while preserving their ownership, canonical repositories, local execution authority and explicit security boundaries.

## Portfolio

- **Biblr** — editorial intelligence and audiovisual production.
- **PIA (Portfolio Intelligence Agent)** — independent assurance: audits, recommends and revalidates; it does not decide or execute.
- **ICS (Intelligence Commerce Studio)** — commercial intelligence, offer validation, content and distribution.

Responsibilities and boundaries: [portfolio/PORTFOLIO-REGISTER.md](portfolio/PORTFOLIO-REGISTER.md).

## Institutional coordinator

The **AI Venture Coordinator (AVC)** is a centralized, independent coordinator supervising venture supervisors through authenticated contracts, scoped access and auditable delegation. It is not a fourth venture and does not replace project-level ownership.

## Approved operating model

**Bounded autonomy with exception-based human approval.** The AVC may execute routine, reversible tasks only when the task class, target venture, tools, data scope, limits and acceptance criteria are covered by a current written authorization policy. It must request human approval for critical actions, actions outside the granted scope, policy exceptions or uncertain risk classification. It cannot expand its own permissions.

## Portfolio execution control

**One principal delivery at a time (WIP = 1).** The machine-readable source of truth is [portfolio/active-delivery.yml](portfolio/active-delivery.yml); [portfolio/EXECUTION_BOARD.md](portfolio/EXECUTION_BOARD.md) is generated from it.

- [Current execution board](portfolio/EXECUTION_BOARD.md)
- [Machine-readable active delivery](portfolio/active-delivery.yml)
- [Portfolio Focus Lock policy](portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md)
- [Future Idea Register](portfolio/FUTURE-IDEA-REGISTER.md)
- [Portable agent instructions](docs/PORTFOLIO-FOCUS-LOCK-AGENT-INSTRUCTION.md)

## Principles

1. Venture autonomy; institutional visibility.
2. Canonical project information remains in each venture repository.
3. Least privilege, deny by default and separation of duties.
4. Approval by exception, not blanket authority.
5. Code-enforced guardrails; prompts are not security boundaries.
6. Evidence before completion claims.
7. Budgets, quality, risk and delivery are measured.
8. No credentials, passwords, tokens, private keys, generated binaries or build artifacts in this repository.

## Current implementation status

The focus-lock documents and portable agent instructions guide behavior; they do not by themselves enforce repository permissions or make the AVC runtime operational. GitHub Actions in this repository validates the machine-readable state and generated board. Cross-repository enforcement remains progressive and requires local repository adoption and appropriate branch protections.

## Navigation

| Area | Location | Purpose |
|---|---|---|
| Institutional governance | governance/ | Authority, authorization and approvals |
| Coordinator | coordinator/ | Delegation and supervision contracts |
| Agent registry | agent-registry/ | Biblr, PIA and ICS supervisor definitions |
| Decisions | decisions/ | Versioned ADRs |
| Portfolio | portfolio/ | Active delivery, execution board, focus lock and future ideas |
| Engineering | engineering/ | Standards and implementation plans |
| Runtime | runtime/ | AVC application and policy engine |
| Documentation | docs/ | Status and operating model |

Start with [AGENTS.md](AGENTS.md), the [documentation index](docs/README.md) and [docs/STATUS.md](docs/STATUS.md). Audit prompts: [governance/prompts/README.md](governance/prompts/README.md).

## Change control

Institutional policies are versioned through pull requests and ADRs. Venture-specific decisions remain in their canonical repositories unless they materially affect the portfolio.

## Security

Do not commit credentials, access tokens, passwords, private keys, production data or local runtime databases.
