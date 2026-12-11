# Agent Engineering Reference — AVP

**Status:** documentation-only reference; candidate patterns, not adopted capabilities.
**Institutional owner:** Founder / Owner.
**Coordinator:** AI Venture Coordinator (AVC).
**Scope:** shared engineering standards for the independent portfolio ventures.

## 1. Purpose and decision boundary

This document records agent-engineering concepts identified in owner-provided learning/reference packages. It translates those concepts into evaluation guidance for the existing AI Engineering Harness, AI Engineering Standard and Portfolio Engineering Intelligence capability.

It does **not** create another coordinator, a new agent runtime, a multi-agent framework, a plugin platform, an MCP gateway or a new implementation phase. The AVC remains the existing centralized and independent coordinator. Venture supervisors retain local ownership and execution authority within their own repositories and approved scopes.

All patterns below are **candidates for evaluation**. A concept shown in a notebook, product demonstration or course description is not thereby validated for production.

## 2. Source inventory and evidence limits

The following inventory is based on the source titles and the previously recorded review notes. The original ZIP archives were not available for byte-level reinspection while preparing this patch; therefore, this catalog preserves that limitation and must not be treated as a complete audit of the archives.

| Owner-provided package | Previously recorded content | AVP disposition |
|---|---|---|
| `5. Ideias--visuais.zip` | Creative/visual material (hooks, storytelling, cliffhangers, “MAS/ENTÃO”, UGC/creative prompts) and six notebooks with simulated/offline agent examples. The agent-related topics recorded were Agent Loop, schemas/function calling, tool selection and error handling. | Retain only the abstract engineering topics as candidate patterns in this document. Creative/UGC material belongs to the ICS domain and is not an AVP engineering standard. Offline/simulated notebooks are not production evidence. |
| `02. VPS KVM1.zip` | Previously recorded references to Hermes Agent, Cron/scheduled tasks, goals with criteria, subagents, plugins and MCP extension points. | Reference only. No Hermes installation, VPS deployment, Cron service, subagent runtime, plugin or MCP server is adopted or authorized. |
| `05. AULA 05 - Ciclo da VITÓRIA PÚBLICA - Descrição - Catálogo Telegram @ListagemCursos @mestredoscursoss.zip` | Previously recorded as lesson/catalog descriptions about commercial topics; the complete lesson content and its methods were not available for independent validation. | Excluded from AVP agent-engineering adoption. Commercial/creative material should be handled in the ICS domain. Do not infer validated techniques from a lesson description. |

**Provenance and rights:** package names and the review date should be preserved in the source register. The available notes do not establish redistribution rights for notebooks, prompts, images, lesson files or other course assets. Do not copy or redistribute those assets. Any later use of source code or assets requires a separate authorship, license/terms, permission, security and maintenance review.

## 3. Candidate engineering patterns

The following patterns are abstractions for future evaluation, not an implementation specification for an active runtime.

### AEP-01 — Bounded Agent Loop

A task loop may observe current task state, select a permitted next step, request an operation, inspect the result and decide whether to continue or stop.

Required controls:
- explicit task envelope, owner, target venture and scope;
- maximum steps, wall-clock time, token/cost and tool-call budgets;
- explicit terminal states: `COMPLETED`, `BLOCKED`, `FAILED`, `CANCELLED` or `REQUIRES_APPROVAL`;
- cancellation and checkpoint behavior;
- evidence-backed completion; the model cannot self-certify success;
- no continuation after a policy denial or expired authorization.

A loop that terminates in a demo is not evidence of safe convergence under failure, adversarial input or budget exhaustion.

### AEP-02 — Typed tool/function contracts

Tools should have explicit, versioned input and output schemas. Validate required fields, types, ranges, enumerations, size limits and unexpected fields at the trusted boundary.

Schema validation is not authorization. The tool gateway must independently bind the authenticated principal, target venture, resource, operation and scope. Model-supplied identity, repository, permission or approval claims are untrusted input.

### AEP-03 — Bounded tool selection

The model may propose a tool from a predeclared registry. The registry should expose only tools relevant to the current task and describe their schemas, risk class, side effects and required authorization.

The policy engine—not the model—decides `ALLOW`, `REQUIRE_APPROVAL` or `DENY`. Unknown tools, unsupported operations and out-of-scope resources fail closed.

### AEP-04 — Failure classification and safe retry

Distinguish at least:
- transient transport/service failure;
- timeout or unavailable dependency;
- schema/validation failure;
- authorization or policy denial;
- permanent business/domain failure;
- partial completion or uncertain side effect.

Retries must be bounded by count, time and cost, use backoff where appropriate, and occur only when the operation is safe to retry. Require idempotency keys or an equivalent deduplication mechanism for side-effecting operations. Never retry a policy denial as if it were a transient error. Preserve cancellation and surface an explicit terminal state.

### AEP-05 — Goal and acceptance contract

Translate a natural-language request into a task envelope containing objective, context, target venture, owner, allowed resources/tools, forbidden actions, preconditions, acceptance criteria, evidence required, budget, expiry and cancellation conditions.

A goal is not complete because the agent says it is complete. Completion requires observable evidence and the acceptance checks defined by the task owner or destination supervisor.

### AEP-06 — Scheduled triggers

A scheduler such as Cron is a trigger mechanism only. A scheduled run does not create or renew identity, permission, scope, budget or approval. Every execution must re-check current authorization, expiry, target scope, cancellation state and resource limits.

No scheduler or recurring execution service is adopted by this documentation patch.

### AEP-07 — Scoped delegation

Delegation must follow the existing AVP topology: AVC coordinates; the target venture supervisor accepts or rejects the task; the venture retains local execution ownership.

A delegated task must include its objective, evidence, scope, allowed tools, limits, deadline, acceptance criteria and return format. Delegation does not transfer or expand permissions. No cross-venture access, inherited credentials, self-assignment of authority or unapproved subagent runtime is allowed.

### AEP-08 — Plugin/MCP extension points

A plugin or MCP server is an external trust boundary, not merely a discoverable tool. Before any future use, require source/vendor identity, license and terms review, security assessment, data-flow review, least-privilege scopes, schema validation, network policy, auditability, version pinning, revocation and a kill switch.

Discovery or a successful local demonstration is not approval to connect the extension to the AVC or any venture.

## 4. Fit with the existing AVP architecture

These candidate patterns must fit the existing institutional design; they do not replace it.

- **AVC:** remains the centralized, independent coordinator. It coordinates and delegates only under current policy and scoped grants; it is not a fourth venture and is not subordinate to PIA.
- **Venture supervisors:** retain local authority for project context, task acceptance, repository policy and execution.
- **PIA:** provides read-only portfolio intelligence, evidence aggregation and recommendations. It does not own project code, approve its own recommendations or gain merge authority.
- **Implementation agent:** may prepare a bounded change only where a separate grant explicitly permits it. It cannot authorize itself.
- **Independent reviewer:** must not be the author of the change being reviewed.
- **Founder / human maintainer:** retains decisions reserved by the Human Approval Matrix and repository policy.

No permission, credentials, private data or execution authority propagates between Biblr, PIA and ICS.

## 5. Relationship to Portfolio Engineering Intelligence

The existing defect-engineering loop remains authoritative:

1. Signal and intake.
2. Triage and owner identification.
3. Deterministic reproduction with recorded environment and evidence.
4. Diagnosis with hypothesis, confidence, alternatives and unknowns.
5. Bounded patch proposal only under an explicit grant.
6. Tests, static/security checks and regression evidence.
7. Independent review.
8. Human disposition; merge remains separately governed.
9. Post-merge verification and learning.

A model hypothesis is not a confirmed root cause. Missing evidence is `UNKNOWN` / `NOT_VERIFIED`, not success. No self-review, self-authorization, privilege escalation, automatic merge or production deployment is introduced by these references.

## 6. Evaluation gates before any project pilot

Before recommending a pattern for a named venture:

1. Name the problem, destination owner and reason a deterministic workflow is insufficient.
2. Define a task envelope, data classification, tool allowlist, forbidden actions and acceptance criteria.
3. Use synthetic or explicitly approved fixtures; do not introduce production data or secrets into an evaluation by default.
4. Compare against a deterministic baseline.
5. Test loop termination, maximum steps, cancellation and budget exhaustion.
6. Test valid, malformed, extra-field and out-of-range tool arguments.
7. Verify authorization independently of model tool selection and schema validity.
8. Test disallowed tool/resource selection, cross-venture access and prompt injection in repository, issue, log and tool-return content.
9. Test transient versus terminal errors, bounded retries, timeout, idempotency and duplicate side-effect prevention.
10. Verify evidence-backed completion, abstention and explicit `UNKNOWN` states.
11. Measure task quality, false allows/denials, human-review burden, latency, token/cost consumption and failure recovery.
12. Require target-supervisor acceptance and any human approval required by policy.

A pattern remains `DOCUMENTED / CANDIDATE ONLY` until reproducibly evaluated in a named context. A high task score cannot override rights, security, isolation or authorization gates.

## 7. Relationship to ADR-0004 — ICS Data Intelligence Pilot 001

This catalog does not amend ADR-0004. The accepted decision remains a bounded, isolated pilot for ICS, with a separate Python service and versioned API, synthetic fixtures followed by explicitly authorized manual CSV imports, deterministic Pandas metrics as the authority, optional LLM analysis disabled by default, no paid fallback, and human approval for consequential commercial actions.

The proposed service/repository, API, import, connector, deployment and agent execution remain unimplemented unless a later status update verifies otherwise. AVP must not treat ADR-0004 as permission to add data-science dependencies to the AVC runtime or to access raw ICS affiliate data. PIA may receive only owner-approved sanitized portfolio summaries after its S1 identity/authorization gate. Biblr is outside that pilot.

## 8. Explicit non-adoption decision

This document authorizes none of the following:

- Hermes Agent installation or VPS deployment;
- a new coordinator, agent framework or autonomous multi-agent runtime;
- Cron service or scheduled agent execution;
- subagent creation or delegation outside the existing AVC/supervisor contracts;
- plugin/MCP server connection;
- new model provider, paid inference, subscription or dependency;
- repository, production, account, publication, spending or external-action permissions;
- copying or redistributing source notebooks, prompts, lesson material or visual assets.

**Final state:** reference catalog only. No runtime, integration, dependency, permission, budget, phase-completion or implementation-status change.
