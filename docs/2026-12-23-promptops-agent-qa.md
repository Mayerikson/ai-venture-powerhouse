# PromptOps, agent simulation and quality assurance
Status: CAPTURE-ONLY | P1 evaluation | Runtime: NOT_RUN | Incremental budget: R$0.

## Lifecycle
Versioned prompt registry -> scenario simulator -> agent under test in isolated sandbox -> independent QA -> candidate prompt optimizer -> regression and held-out evaluation -> reviewed promotion or rejection/rollback. Never allow agents to rewrite their production prompts directly. Keep prompt/model/tool/schema/dataset versions, evidence, change rationale and cost. Bound iterations, tokens, time and permissions. Simulated customers, browser and voice flows use synthetic or authorized data, test accounts and mocked external actions; no real calls, messages, purchases or CRM writes without explicit approval.

## Modular system message contract
1. Identity: role. 2. Tone: communication. 3. Values: principles. 4. Objective: expected result. 5. Context: necessary knowledge. 6. Restrictions: operational boundaries. 7. Tools: permitted usage. 8. Input contract: required data. 9. Output contract: schema/deliverable. 10. Evidence: provenance and verification. 11. Budget: tokens/time/cost/retries. 12. Acceptance: success criteria. 13. Few-shot: task-specific examples. 14. Fallback: abstain/escalate/recover. 15. Authorization: approval boundaries. 16. Versioning: history/rollback.
Load only relevant modules; deterministic validation and concise evidence-based explanations rather than requiring private reasoning traces. Prompts and few-shot examples do not eliminate hallucinations.

## Benchmark protocol
Illustrative 100-scenario example, NOT measured: task completion 78%->94%; factuality 82%->96%; tool correctness 75%->95%; restrictions 85%->98%; execution efficiency 65%->87%; average tokens 4800->3100 (35.4% reduction); completion +16 percentage points. These are examples, not targets or results. Define metrics and thresholds before testing; use identical model/settings or explicitly controlled comparisons, repeated runs, deterministic checks first, independent review, held-out cases inaccessible to optimizer, adversarial tests and no critical safety regression. Measure cost per accepted task, latency, rework, false acceptance, factuality, authorization and tool correctness. Promote only reviewed candidates with demonstrated benefit and rollback.

## Project applications
Biblr: simulated audiences, scripts, thumbnails, titles, dialogue, humor, narrative coherence and localization; synthetic feedback is not real CTR or retention. ICS: customer objections, offers, sales and support flows, product claims and CRM integration. AVP: shared prompt governance, regression, routing and independent QA. PIA: evidence and report consistency, deterministic calculations, no autonomous financial actions.

## Candidate tools (not audited or installed)
Promptfoo https://github.com/promptfoo/promptfoo ; DeepEval https://github.com/confident-ai/deepeval ; DSPy https://github.com/stanfordnlp/dspy ; TextGrad https://github.com/zou-group/textgrad ; Langfuse https://github.com/langfuse/langfuse ; Phoenix https://github.com/Arize-ai/phoenix ; Playwright https://github.com/microsoft/playwright ; Browser Use https://github.com/browser-use/browser-use ; pytest https://github.com/pytest-dev/pytest . Audit existing tools, licenses, privacy, maintenance and total compute cost; select minimal gaps, no blanket installation.

## Commercial hypothesis: AI Agent Quality Assurance
Standardized B2B service: authorized prompt and agent audit, hallucination/factuality tests, simulated customers, permissions/security, token efficiency, CRM integration, regression suite and before/after remediation report. Validate paying demand, repeatability, margin, review effort, data handling and support burden before building a platform. No CRM competitor or revenue guarantee.

## Governance
Complements AVP #45/#49/#51/#52/#53 and operational context assistant proposal; overlap and existing code not yet audited. Reuse existing interfaces, evidence and cost ledger. Source: user-provided discussion and illustrative benchmark, 23 Dec 2026. No private conversation identifiers, credentials or screenshots published. No dependencies, paid services, production changes or merge authorized. Preserve WIP=1, active MVP checkpoints and R$0; require separate implementation decision after baseline and gap audit.
