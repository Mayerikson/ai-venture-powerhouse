# Design system, visual prototyping and UX quality gates

2026-12-23 | P1 evaluation | CAPTURE-ONLY

## Reference and scope
Fernanda Kipper workflow, https://www.youtube.com/watch?v=ul0cPZ7q2rY (user-supplied summary). Complement AVP #58 and Biblr #341; reuse existing Biblr/ICS interfaces and design assets before proposing changes.
## Candidate practices
Prototype mobile-first flows before coding where UX risk warrants it. Define reusable design tokens, typography, spacing, components, responsive states, accessibility, error/loading/empty states and interaction contracts; share foundations while allowing product-specific identity. Paper MCP (https://paper.design/), Storybook (https://github.com/storybookjs/storybook) and design skills are candidates, not required dependencies. Verify licenses, permissions, data exposure and cost.
Validate real browser journeys using existing tests or Playwright (https://github.com/microsoft/playwright); independent QA verifies acceptance criteria, keyboard navigation, responsive layout, forms and error paths. Lighthouse (https://github.com/GoogleChrome/lighthouse) for relevant web performance, accessibility and public-page SEO; measure under consistent conditions, do not treat scores as conversion evidence. Preview environments only when authorized and within budget; Vercel is optional, no migration. Reuse backend contracts and tables; no duplicate design platform.
## Evaluation
Baseline versus candidate: task completion, accessibility defects, visual regressions, performance, implementation time, tokens and cost per accepted interface. For commercial pages measure real conversion with appropriate consent and comparable traffic. Bind evidence to exact SHA; human approval before deployment. Biblr/ICS primary reuse, AVP/PIA as needed.

## Governance
WIP=1, incremental budget R$0, preserve active checkpoints. Audit existing code and PRs, verify sources and licenses, establish baseline, acceptance thresholds, rollback and owner authorization before implementation. No installation, runtime changes, external deployment, credentials or merge. Runtime tests NOT_RUN. Benefits are hypotheses, not measured results.
