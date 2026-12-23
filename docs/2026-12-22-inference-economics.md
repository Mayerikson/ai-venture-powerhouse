# Bursar-inspired inference economics

Date: 2026-12-22

## Evidence
Naina Chaturvedi, Bursar newsletter 22 Dec 2026 (owner supplied): BANKING77 13,083 questions; stand-in classifiers, simulated prices/outages, approximate tokens. $11.76 to $0.51 per 1,000 requests, accuracy 91.3% to 89.7%; not real Claude production benchmark. Semantic cache wrong hits reported; no guaranteed savings.
## Candidate design
Audit existing routing/cost controls (candidate #49 relationship unverified). Exact cache first; semantic cache only with tenant/project/version/permission isolation and freshness, never for critical financial decisions. Stable prefix caching, calibrated cheap-first cascade, rate limits, bounded retries with jitter, circuit breaker, authorized fallback, ledger per task/model/price version and hard budget gate. Routing default; multi-agent only for measured benefit. Compare baseline with held-out goldens; measure accepted task cost, accuracy, cache false hits, p95, retry amplification, quota and failure recovery. Include compute and human review costs. Apply to Biblr, ICS, AVP and PIA; no second gateway.

## Governance
CAPTURE-ONLY; priority P1 for evaluation, not implementation. Preserve active checkpoints, WIP=1, incremental budget R$0. No dependencies, credentials, downloads, paid APIs or runtime changes authorized. Before promotion, audit existing modules and open PRs; reuse existing interfaces, record gaps and baseline, obtain owner approval. Runtime tests NOT_RUN; external claims are not internal results. Record version, license, reproducible inputs, results and rollback decision. Reject if no measurable benefit or budget breach.
