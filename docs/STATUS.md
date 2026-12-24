# Institutional Status

**Baseline:** Institutional documentation and AVC Runtime Foundation 001  
**AVC architecture:** Approved — centralized and independent  
**AVC authority:** Supervision and delegation subject to approval  
**Runtime:** Frozen since 2026-12-24. Local foundation preserved; not connected or autonomous  
**Integrations:** Biblr, PIA and ICS remain `NOT_CONNECTED`  
**GitHub repository creation:** Not performed by this package

## Confirmed

- Portfolio includes Biblr, PIA and ICS.
- Their repositories and roadmaps remain canonical.
- AVC is an independent institutional agent, not subordinate to PIA.
- PIA provides independent assurance ([ADR-013](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/main/docs/decisions/ADR-013-PIA-INDEPENDENT-ASSURANCE.md)); Portfolio Execution Control belongs to the AVP.
- Read-only visibility is the first implementation stage.
- Delegation must be scoped, logged and approval-gated.

## AVC Runtime Foundation 001 — local implementation

The local foundation is documented in [runtime/README.md](../runtime/README.md).

- Local FastAPI server, bound only to `127.0.0.1`.
- SQLite stores tasks and approvals, with a hash-chained audit log.
- Policy Engine decisions: `ALLOW`, `REQUIRE_APPROVAL` and `DENY`.
- Approval records are linked to the exact task digest. Recording approval does not execute the task.
- API key required for all `/v1/*` routes.
- Automated tests exist for the local runtime.

These capabilities describe the local foundation only. They do not establish production readiness, external connectivity, or permission to execute tasks outside the local runtime.

## Explicit integration and authority limits

- Biblr, PIA and ICS remain `NOT_CONNECTED`.
- No GitHub integration is active in this runtime.
- No external task execution is active.
- No branch, issue, PR, merge, deployment, publication, purchase or message is created by the runtime.
- Approval is a recorded authorization decision, not an execution command.
- Do not infer permission to connect private data, write to repositories, deploy, publish, or perform financial or operational actions.

## Pending verification

- Exact canonical repository URLs and default branches.
- Existing supervisor agents and their actual capabilities.
- Current status schemas, event mechanisms and available APIs.
- Reporting cadence and service-level expectations.
- Data classification and access scopes for each venture.
- Operational validation beyond the local automated tests.

Do not represent pending items as implemented.

## Additional proposals recorded

- OpenPost Adoption: institutional evaluation policy documented; implementation, deployment and account integrations are NOT IMPLEMENTED.
- Portfolio Engineering Intelligence: institutional capability proposal documented; runtime, agents, connectors and write grants are NOT IMPLEMENTED.
- Agent Engineering Reference: candidate patterns and evaluation guidance documented in `engineering/AGENT-ENGINEERING-REFERENCE.md`; no Hermes/Cron/subagent/plugin/MCP adoption, runtime, dependency, integration or new permission is authorized.
- These proposals do not change the current read-only-first implementation status or grant any new permissions.
