# Requirements engineering, context isolation and multi-agent development

2026-12-23 | P1 evaluation | CAPTURE-ONLY

## Reference and scope
Fernanda Kipper workflow, https://www.youtube.com/watch?v=ul0cPZ7q2rY (user-supplied summary, not independently verified). Complement AVP #58/#59 and existing PromptOps/routing governance; audit overlap first.
## Candidate practices
Use Grill-me-style targeted clarification only for unresolved requirements; record business objective, existing capabilities, acceptance tests, dependencies, budget, permissions and fallback in a versioned task contract. Start implementation with a clean session and minimal role-specific context including mandatory constraints, current SHA and evidence links. Preserve durable handoffs rather than entire transcripts.
Compare T3 Code (https://github.com/pingdotgg/t3code), CMUX, Claude Code, Codex and OpenCode as interchangeable operator tools, not mandatory infrastructure. Verify Windows compatibility, licenses, quotas and actual cost. Git worktrees isolate branches; hooks must be idempotent, scoped and safe around dirty files. Parallelize only independent subtasks within one active deliverable; coordinate interface contracts and integration. Independent QA/reviewer, exact-SHA checks, bounded retries and human merge authorization. TDD/Superpowers (https://github.com/obra/superpowers) when justified; never narrow acceptance tests merely to pass.
## Evaluation
Compare current workflow against a small pilot: accepted delivery time, tokens, cost, regressions, conflicts, clarification overhead and rework. Set thresholds before testing; reject if no measurable benefit. Apply across Biblr, ICS, AVP and PIA without new orchestration layer.

## Governance
WIP=1, incremental budget R$0, preserve active checkpoints. Audit existing code and PRs, verify sources and licenses, establish baseline, acceptance thresholds, rollback and owner authorization before implementation. No installation, runtime changes, external deployment, credentials or merge. Runtime tests NOT_RUN. Benefits are hypotheses, not measured results.
