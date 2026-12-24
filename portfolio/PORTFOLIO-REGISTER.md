# Portfolio Register

| Venture | Mission | Institutional relationship | Canonical source |
|---|---|---|---|
| AVP | Governance, priorities, decisions and innovation register | Control plane; not a revenue venture | This repository |
| Biblr | Editorial intelligence and audiovisual production | Independent venture supervised through its Biblr Supervisor | [Biblr](https://github.com/Mayerikson/Biblr) |
| ICS | Commercial intelligence, offers, content and distribution | Independent venture supervised through its ICS Supervisor | [ICS](https://github.com/Mayerikson/intelligence-commerce-studio) |
| PIA | Independent assurance of the portfolio | Audits, recommends and revalidates; functionally separate from execution | [PIA](https://github.com/Mayerikson/Portfolio-Intelligence-Agent) |

The Founder keeps these four repositories and their missions. No fifth project is created.

## Boundaries

| Subject | Owner | Others |
|---|---|---|
| Priority, WIP and Founder decisions | AVP (`active-delivery.yml`) | Link to it; do not copy the state |
| Idea register | AVP (`FUTURE-IDEA-REGISTER.md`) | One line per idea; no parallel register |
| Audit, findings and revalidation | PIA | AVP decides on the findings; PIA does not implement corrections |
| Video, voice, captions and rendering | Biblr | ICS receives approved files; it does not build a second engine |
| Product, offer, affiliate links and commercial results | ICS | Biblr does not record sales or commissions |
| Login, authorization and technical audit trail | Each software | Not unified |

What each venture receives, delivers and reports is in its contract: [Biblr](../agent-registry/BIBLR-SUPERVISOR.md#contract), [ICS](../agent-registry/ICS-SUPERVISOR.md#contract), [PIA](../agent-registry/PIA-SUPERVISOR.md#contract).

Transfers between ventures are approved files with their origin recorded. There is no system integration between the four repositories today.

## Rules
- This register is an index, not a replacement for project roadmaps.
- Link to each venture's canonical repository and roadmap after verifying the URL and branch.
- Never copy credentials, private source files or executable distributions here.
- Record cross-venture dependencies in the institutional dependency register.

## Proposed shared capabilities (not ventures)

- OpenPost: candidate external distribution/scheduling capability; governed by `docs/OPENPOST-ADOPTION-INSTITUTIONAL.md`. Biblr and ICS retain canonical editorial and commercial data.
- Portfolio Engineering Intelligence: proposed cross-venture engineering operating capability; governed by `docs/PORTFOLIO-ENGINEERING-INTELLIGENCE.md` and the existing AI Engineering Harness. AVC coordinates; PIA audits read-only; project supervisors retain local authority.

These entries do not create new ventures or alter canonical repository ownership.
