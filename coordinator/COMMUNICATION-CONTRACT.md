# Supervisor Communication Contract

## Purpose
Provide a versioned, machine-readable interface between the AVC and each venture supervisor without coupling their internal implementations.

## Required envelope
```json
{
  "schema_version": "1.0",
  "message_id": "unique-id",
  "message_type": "status_report",
  "venture_id": "biblr",
  "sender_id": "biblr-supervisor",
  "created_at": "RFC3339 timestamp",
  "correlation_id": "optional-id",
  "payload": {
    "status": "IN_PROGRESS",
    "objective": "Current approved objective",
    "progress": [],
    "blockers": [],
    "risks": [],
    "evidence_refs": [],
    "next_actions": [],
    "decisions_required": []
  }
}
```

## Message types
- `status_report`
- `status_refresh_request`
- `task_proposal`
- `task_acceptance`
- `task_progress`
- `task_result`
- `approval_request`
- `risk_escalation`
- `incident_notice`

## Contract rules
- Use stable IDs and RFC3339 timestamps.
- Evidence references must identify a source and locator; do not embed secrets.
- Reject unknown schema versions or invalid signatures.
- Enforce per-venture authorization and data classification.
- Make messages idempotent using message_id.
- Keep an audit record of requests, responses, decisions and failures.
- Do not expose one venture's restricted data to another venture by default.
