# Documentation index

This page is the navigation entry point for the AI Venture Powerhouse documentation. The root `README.md` explains the institution and portfolio; this index maps the detailed documents.

## Institutional governance

- [`governance/CHARTER.md`](../governance/CHARTER.md) — purpose, authority, non-goals and change control.
- [`governance/GOVERNANCE-POLICY.md`](../governance/GOVERNANCE-POLICY.md) — institutional governance policy.
- [`governance/AUTHORIZATION-POLICY.md`](../governance/AUTHORIZATION-POLICY.md) — authorization boundaries and policy decisions.
- [`governance/HUMAN-APPROVALS.md`](../governance/HUMAN-APPROVALS.md) — human approval requirements.

## Coordinator and supervisors

- [`coordinator/`](../coordinator/) — topology, delegation, communication, conflict resolution, reporting and supervision.
- [`agent-registry/`](../agent-registry/) — supervisor contracts for Biblr, PIA and ICS.
- [`AGENTS.md`](../AGENTS.md) — repository-level agent preflight and focus-lock instructions.

## Architecture and engineering

- [`decisions/`](../decisions/) — Architecture Decision Records.
- [`engineering/`](../engineering/) — engineering standard, harness, implementation plan and validation/evaluation requirements.
- [`engineering/AGENT-ENGINEERING-REFERENCE.md`](../engineering/AGENT-ENGINEERING-REFERENCE.md) — candidate agent-engineering patterns, source limitations, evaluation gates and explicit non-adoption decisions.
- [`runtime/`](../runtime/) — local runtime source, tests and CMD scripts.

## Portfolio and knowledge

- [Portfolio Focus Lock — WIP 1](../portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md) — mandatory one-delivery-at-a-time policy and supervisor response to scope drift.
- [Active delivery (canonical YAML)](../portfolio/active-delivery.yml) and [generated board](../portfolio/EXECUTION_BOARD.md) — the single delivery currently holding the portfolio WIP slot.
- [Future Idea Register](../portfolio/FUTURE-IDEA-REGISTER.md) — parking lot for ideas; not an implementation backlog.
- [Phase 5 execution control](../portfolio/PHASE-5-EXECUTION-CONTROL.md) — historical record of 2026-12-12; superseded by the canonical YAML.
- [`portfolio/PORTFOLIO-REGISTER.md`](../portfolio/PORTFOLIO-REGISTER.md) — canonical venture register.
- [`portfolio/ROADMAP-2027.md`](../portfolio/ROADMAP-2027.md) — institutional implementation roadmap.
- [`knowledge/KNOWLEDGE-GOVERNANCE.md`](../knowledge/KNOWLEDGE-GOVERNANCE.md) — knowledge lifecycle and governance.
- [`references/SOURCE-REGISTER.md`](../references/SOURCE-REGISTER.md) — external source register.

## Agent instructions

- [Portable Portfolio Focus-Lock Instruction](PORTFOLIO-FOCUS-LOCK-AGENT-INSTRUCTION.md) — mandatory preflight text to include in Codex, Manus and other agent tasks when they work in a venture repository.

## Status and proposals

- [Portfolio Innovation Review 2027](PORTFOLIO-INNOVATION-REVIEW-2027.md) — first Perplexity batch, repository-fit review and owner decisions.
- [Portfolio Innovation Review 2027 — Second Batch and Operating Cadence](PORTFOLIO-INNOVATION-REVIEW-2027-SECOND-BATCH.md) — second Perplexity batch, tool dispositions, sales-based campaign metrics and continuous-flow/weekly-review proposal.
- [Portfolio Innovation Review 2027 — Third Batch](PORTFOLIO-INNOVATION-REVIEW-2027-THIRD-BATCH.md) — new opportunities across ICS, Biblr, PIA and AVP; repository-fit constraints; Agentic Solo Business and GEO concepts; proposed priorities and non-authorization gates.
- [Portfolio Innovation Review 2027 — Fourth Batch](PORTFOLIO-INNOVATION-REVIEW-2027-FOURTH-BATCH.md) — capture-only record of the 2026-12-16 idea batch: model attribute registry, evidence dispersion in scores, free OpenCode model test, tool dispositions and non-authorization gates.
- [Evidence-First Delivery Model](PORTFOLIO-EVIDENCE-FIRST-DELIVERY-MODEL.md) — evidence-backed homologation, demonstrations, commercial validation and completed deliveries without interrupting authorized work.

- [`STATUS.md`](STATUS.md) — current verified institutional status.
- [`OPENPOST-ADOPTION-INSTITUTIONAL.md`](OPENPOST-ADOPTION-INSTITUTIONAL.md) — OpenPost evaluation proposal.
- [`PORTFOLIO-ENGINEERING-INTELLIGENCE.md`](PORTFOLIO-ENGINEERING-INTELLIGENCE.md) — institutional engineering capability proposal.

## Maintenance

- [`tools/README.md`](../tools/README.md) — safe use of repository maintenance scripts.

## Portfolio audit prompt system — V3.1

- [Prompt Library — Codex + GPT + GPT-only](../governance/prompts/README.md) — canonical entry point for the complete audit prompt set.
- [Prompt Mestre V3.1 — Consolidado](../governance/prompts/PROMPT-MESTRE-V3.1-CONSOLIDADO.md) — shared rules, evidence standards, AI cost/quality controls, 15-day reviews and six audit deliverables.
- [Codex forensic audit prompt](../governance/prompts/PROMPT-OPERACIONAL-CODEX-AUDITORIA.md) — technical repository investigation, read-only.
- [GPT business and adversarial audit prompt](../governance/prompts/PROMPT-OPERACIONAL-GPT-AUDITORIA-E-REVISAO.md) — business, product, viability and independent review.
- [GPT-only fallback](../governance/prompts/MODO-GPT-ONLY-AUDITORIA-SEM-CODEX.md) — same audit methodology when Codex is unavailable.
- [V3.1 decision register](../governance/prompts/DECISION-REGISTER-V3.1.md) — records the decisions and requirements behind the prompt system.
- [Recovered original master prompt](../governance/prompts/PROMPT-MESTRE-BASE-ORIGINAL-RECUPERADO.md) — preserved source text, 609 lines, prior to V3.1 consolidation.
