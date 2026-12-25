# Investment scorecard and capital allocation V1.0
Companion to INVESTMENT-AND-INNOVATION-COMMITTEE.md. Effective on Founder integration. Policy, not automated authorization. Weights and thresholds are provisional decision heuristics, not statistically calibrated predictions.

## Dimensions
| Criterion | Weight | Evidence sought |
|---|---:|---|
| Demand/problem | 20 | External demand or measured internal need/risk |
| Economic value | 20 | Incremental margin, savings, avoided loss or credible downstream knowledge value |
| Differentiation | 10 | Advantage over available substitutes |
| Feasibility | 10 | Relevant reproducible benchmark |
| Resource efficiency | 10 | Total cost, hours, compute and maintenance versus alternatives |
| Reuse | 10 | Verified existing capabilities and avoided duplication |
| Time to value | 10 | Dependencies and credible time to accepted result |
| Alignment | 5 | Current enterprise objectives |
| Risk manageability | 5 | Residual risk, rights, security and reversibility |
Score each 0–10: 0 evidenced unacceptable, 2 weak, 5 adequate with limitations, 8 strong, 10 demonstrated exceptional relative to alternatives. Intermediate integers require rationale. Unknown is UNKNOWN, not zero. Higher is better in every dimension. Each rating records dated source, comparator, rationale and counterevidence. Do not score the same benefit twice. Compare alternatives on the same outcome, horizon and baseline; cross-class scores alone cannot rank unlike outcomes.

## Calculation and confidence
For known ratings r and weights w, contribution = w*r/10. Coverage C = sum known weights (0–100). Lower bound L = sum known contributions; upper bound U = L + 100 - C. Only publish a point total when C=100; otherwise report [L,U] and coverage, never normalize missing evidence away. Confidence is separate: HIGH requires direct reproducible relevant evidence for all material claims, MEDIUM mixed direct and credible indirect evidence with bounded gaps, LOW mainly assumptions/weak evidence, UNKNOWN no sufficient evidence. Critical unknowns block execution regardless of coverage. No confidence multiplier. Record evidence freshness and sensitivity to plausible rating changes; overlapping ranges or materially different horizons require qualitative comparison, not forced ranking.

## Decision bands
For complete score: 85–100 recommend consideration of investment; 70–<85 bounded validation/experiment; 55–<70 reformulate; 40–<55 defer; below 40 recommend discard. These are defaults, not automatic decisions. Incomplete score: VALIDATE/HOLD unless a documented hard failure warrants VETO or evidence supports KILL. Low confidence cannot justify full investment. Hard gates separately PASS/FAIL/UNKNOWN: legality, rights, safety, privacy, budget, scope, WIP and Founder authorization. FAIL blocks execution; UNKNOWN blocks affected execution. A favorable recommendation is not authorization. Record dissent and any discretionary exception; never override mandatory gates. Existing authorized work follows its stop rules, not retroactive scoring.

## Probability and outcomes
Define success event, population, horizon, baseline and measurement before estimating. Separate technical acceptance, operational reliability, commercial conversion and financial return. No score-to-probability conversion. Without relevant historical comparable observations and validated calibration, probability INDETERMINATE. If available, report sample size, selection bias, uncertainty interval, method, validation and date; avoid multiplying dependent probabilities. Record predicted versus actual outcomes in existing handoffs for later calibration. Project maturity and realized ROI remain separate.

## Capital allocation
Record incremental cash, recurring cash, Founder hours, AI credits by provider, GPU/compute time, deadline, maintenance burden and opportunity cost as separate units; unknown is not free. R$0 incremental is a hard cash ceiling, not unlimited time or quota. No paid service or external activation without authorization. Compare no action, defer, buy, reuse, integrate and build. Estimate low/base/high scenarios with assumptions; do not invent hourly rates or convert credits to cash without evidence. Economic benefit = incremental contribution margin + measured avoided cost (no double counting); net benefit = benefit minus incremental costs not already deducted in contribution margin or avoided cost (never double-count costs); ROI = net benefit / investment cost only when denominator positive and comparable. At zero monetary cost report absolute benefit and benefit per measured Founder hour where available, not infinite ROI. Knowledge return: falsifiable hypothesis, benchmark, reusable artifact, documented negative result, downstream application and avoided dependency; do not monetize without evidence.
Use smallest informative tranche: research, experiment, benchmark, integration only as separately authorized. Each tranche records ceiling, actual usage, acceptance, stop rule, rollback and next decision. Stop at first exhausted ceiling or failed mandatory gate; no retroactive extensions. Founder authorizes allocation; committee recommends; PIA audits when authorized. WIP occupied means capture-only unless bounded supporting analysis authorized. At transition compare current alternatives including no investment; never activate a roadmap item automatically.

## Worked synthetic checks (not portfolio ratings)
All nine ratings 8: C=100, score=80, experiment band; rights FAIL still blocks. Demand UNKNOWN and all others 8: C=80, L=64, U=84, no point score. All unknown: C=0, [0,100], HOLD/VALIDATE. All ratings 10: 100, still no automatic permission. All evidenced zero: 0. Zero cash and unknown hours: no ROI or hourly return claim. These are specification examples, not executed operational tests.

## Existing records
Use existing committee memo/handoff, canonical authorization and private audit inventory; no new registry or runtime. Record weights version, ratings, coverage, interval, confidence, probability status, gates, scenarios, resource ceilings, actuals and decision. Reuse ICS domain scorecard for product selection, not as a portfolio investment score; Biblr quality scores are acceptance evidence, not commercial probability. PIA assurance is separate. Recalibrate only with documented outcomes and Founder approval; preserve historical versions.
