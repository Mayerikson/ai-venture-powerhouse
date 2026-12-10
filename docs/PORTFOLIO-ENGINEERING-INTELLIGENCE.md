# Portfolio Engineering Intelligence — Institutional Capability

**Status:** Proposed capability and staged evaluation; not implemented or enabled.
**Institutional owner:** Founder / Owner. **Coordinator:** AVC. **Project execution owners:** each venture supervisor.

## 1. Purpose

Establish a reusable, evidence-driven defect engineering loop across independent ventures: intake, triage, reproduction, diagnosis, bounded patch proposal, independent review, human disposition and post-merge verification. The goal is fewer escaped defects and shorter diagnosis/fix time, not higher agent activity or autonomous merges.

## 2. Institutional architecture

- **AVC:** coordinates cross-venture priorities and delegates only under active grants and target-supervisor acceptance.
- **PIA:** provides read-only portfolio intelligence, evidence aggregation, trend analysis and recommendations. It does not own project code or merge authority.
- **Venture supervisors:** own local defect triage, acceptance criteria, execution priorities and repository-specific policy.
- **Implementation agent:** may prepare scoped changes only when a grant explicitly permits it.
- **Independent reviewer:** evaluates a change without being its author.
- **Human maintainer/Founder:** retains decisions reserved by the Human Approval Matrix and repository policy.

No permission or data access propagates between Biblr, PIA and ICS.

## 3. Operating loop

1. Signal: issue, CI failure, incident or verified user report.
2. Triage: classify severity, deduplicate and identify owner.
3. Reproduction: create a deterministic fixture and record environment/evidence.
4. Diagnosis: state root-cause hypothesis, confidence, alternatives and unknowns.
5. Proposal: create a scoped patch on an allowlisted branch, if explicitly authorized.
6. Validation: tests, static checks, security checks and regression evidence.
7. Independent review: reviewer did not author the patch.
8. Human disposition: approve, request changes or reject; merge remains separately governed.
9. Post-merge: verify outcome, monitor regressions and record learning.

A model hypothesis is not a confirmed root cause. Missing evidence is `UNKNOWN` / `NOT_VERIFIED`, not success.

## 4. Staged rollout aligned to the AI Engineering Harness

- **E0 — Manual baseline:** standard defect intake, reproduction record and acceptance rubric.
- **E1 — Read-only intelligence:** authorized issue/PR/CI evidence collection with provenance and freshness.
- **E2 — Sandboxed diagnosis:** isolated reproduction with synthetic/approved data, no production secrets or side effects.
- **E3 — Draft PRs:** scoped branch and file allowlists, explicit grant, test budget, audit trail and kill switch.
- **E4 — Independent review:** reviewer separation and human-adjudicated quality evaluation.
- **E5 — Expansion:** one permission class and one venture at a time, through explicit Founder-approved ADR/grant.

This capability does not accelerate Biblr past its protected C0–C7 audiovisual MVP or displace ICS commercial validation.

## 5. Required controls

Enforce identity, target venture, repository/resource allowlist, data classification, tool allowlist, environment, risk ceiling, cost/time/rate limits, expiry and revocation at the tool/API boundary. Use isolated workspaces, command and filesystem allowlists, secret redaction, audit logs and rollback. Treat repository content, issues, logs, dependencies and external text as untrusted input. The agent cannot alter its own grant, approve its own work, merge protected branches, deploy, change permissions or access production secrets unless a separately approved policy explicitly grants a permitted action; critical actions remain approval-gated.

No self-review, self-authorization, privilege escalation or auto-merge.

## 6. Buy-versus-build

Greptile, Claude Code, OpenCode and comparable tools are evaluation candidates only. No vendor is selected and no connector, subscription, repository access or data-sharing authorization is created here. Compare security, retention, access scopes, pricing, auditability, false positives, missed defects and cost per accepted fix before adoption.

## 7. Outcome measures

Track confirmed escaped defects, time to reproduce/diagnose/accepted fix, regression and rollback rates, reviewer precision/recall adjudicated by humans, accepted-fix rework, cost per accepted fix and human review time. PR count, lines changed and agent runs are not success metrics.

## 8. Approval gates

Before any pilot: name repository owner; select low-risk repo and reproducible fixtures; approve threat model and permission matrix; test sandbox and kill switch; define independent review and adjudication set; set budget/stop conditions; verify CI and rollback; obtain explicit grant and supervisor acceptance.

This document is a planning specification. It does not enable execution or grant write permissions.
