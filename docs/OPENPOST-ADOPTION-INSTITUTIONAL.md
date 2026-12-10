# OpenPost Adoption — Institutional Policy

**Status:** Proposed / evaluation only. **No deployment, account connection, or publication grant is created by this document.**
**Owner:** Founder / Owner. **Institutional coordinator:** AVC. **Canonical implementation owners:** Biblr and ICS within their own repositories.

## 1. Purpose and boundary

OpenPost is evaluated as an external distribution and scheduling capability. It is not a new venture, does not become a canonical source for offers or editorial assets, and does not replace Biblr production or ICS commercial intelligence.

- Biblr owns research, evidence, script, storyboard, media production, editorial review, rights records and approved export packages.
- ICS owns offer, brand, claims, commercial validation, campaign objectives, customer/lead data, attribution and revenue evidence.
- OpenPost, if separately approved, may handle channel-specific post preparation, calendar, scheduling and publication.
- Human approval remains the authority for external publication under the Human Approval Matrix.
- AVC coordinates cross-venture dependencies; it does not bypass either supervisor or grant itself publication authority.

## 2. Canonical data and exchange

Use a versioned export package and stable content IDs. Include content version/hash, media hashes, title/caption variants, destination channel, rights/credits, editorial approval reference, intended schedule and provenance. Do not share internal databases or credentials, and do not make OpenPost the source of truth for offers, customer records, rights or performance outcomes.

## 3. Authorization

Publication is a critical external side effect under `governance/AUTHORIZATION-POLICY.md` and `governance/HUMAN-APPROVALS.md`. A valid approval must bind to exact content version/hash, account/channel, action and time window. Material edits or destination changes invalidate the approval. Retries must reconcile remote status first to avoid duplicate publication.

This policy document grants no runtime permission. Any future automation requires a separate venture-specific grant, supervisor acceptance, least-privilege credentials, audit evidence, limits, revocation and recovery procedures.

## 4. Adoption gates

- **O0 — Due diligence:** verify current upstream release, supported platforms and account eligibility, official API scopes, provider review, media URL requirements, rate limits, security, backup/restore, operating costs and AGPL-3.0 obligations for the intended deployment/modification model.
- **O1 — Isolated pilot:** only after explicit approval; use a test/low-risk account and non-sensitive content; validate drafts, media, scheduling, approval, publish result, idempotency, cancellation, retries and audit trail.
- **O2 — Adapter:** only after O1 acceptance; use a documented supported interface and versioned package contract. Keep OpenPost external and independently upgradeable.
- **O3 — Expansion:** expand one channel/account at a time based on measured reliability, cost and operational benefit.

## 5. Security and legal controls

No secrets in Git, prompts, logs or content packages. Use separate, scoped credentials and revocation. Do not bypass platform terms, app review, CAPTCHA or rate limits. Review AGPL-3.0 with qualified counsel before modifying, redistributing or operating a modified network service. Upstream repository claims are not proof of compatibility or platform approval.

## 6. Relationship to portfolio roadmap

This is an institutional evaluation policy only. It does not change the Biblr C0–C7 audiovisual MVP priority, ICS commercial-validation priorities, or any venture roadmap. Venture-specific execution details remain in the canonical Biblr and ICS repositories.
