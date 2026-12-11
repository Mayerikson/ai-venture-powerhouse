# HANDOFF — AVC Runtime Foundation 001

Status: package prepared; local install/tests pending.
Branch: `feat/avc-runtime-foundation-001`.
Mode: Windows CMD; no Codex required.

Included: local FastAPI runtime, Biblr/PIA/ICS registry marked NOT_CONNECTED, fail-closed policy, task records, digest-bound approval records, SQLite hash-chain audit, API-key authentication and tests.

Not implemented: GitHub/venture adapters, external execution, autonomous writes, branch/issue/PR operations, merge, deployment, publication, purchase or messaging. API binds to loopback only.

Next: run `setup.cmd`, `test.cmd`, `run.cmd`; verify `/health` and `/v1/audit/verify`; inspect diff; commit/push only after owner review. Do not mark DONE until test output is verified.
