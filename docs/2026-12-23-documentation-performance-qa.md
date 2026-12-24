# Documentation synchronization, complexity and performance QA

2026-12-23 | P1 evaluation | CAPTURE-ONLY

Source: user-supplied FORMATO VIRAL 2026 archive and prior analysis; Doc-sync-onboarding.md, Prompt gerar doc - engenharia de contexto.md, complexity and performance skills. No third-party source copied. Complement AVP #62/#63 and Enterprise 360 V5.0 without modifying audit baseline.
Use git diff to identify impacted canonical documentation, update selectively, link exact SHA, verify architecture/routes/schema/configuration against code, record gaps and avoid duplicate documents. Context handoff should be minimal and evidence-linked. Evaluate cyclomatic complexity as a diagnostic, not a refactoring target. Use existing tests first; Locust candidate for authorized bounded load tests, measure RPS, p50/p95/p99, errors and resource use against baseline. Independent QA checks user-visible behavior and test adequacy; do not weaken tests to pass.
Web design/motion and database optimization materials are reference only; two web-design archives previously reported identical by SHA-256. Verify licenses and overlap; no import. Measure documentation drift, retrieval time, tokens, regressions, maintenance effort and cost per accepted delivery. Apply across all four projects.

## Governance
WIP=1; incremental budget R$0; preserve current roadmap and checkpoints. Audit existing modules and PRs, verify sources/licenses, establish baseline, acceptance thresholds and rollback before any separately authorized implementation. No runtime changes, installations, credentials, external deployment or merge. Runtime tests NOT_RUN. Archive inspection was partial; no proprietary materials or personal conversation identifiers reproduced. Benefits are hypotheses.
