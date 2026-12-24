# Repository maintenance tools

This directory contains explicit, owner-invoked maintenance utilities for the repository.

## Rules

- No script runs automatically as part of the AVC runtime.
- Review a script before executing it.
- Run utilities from the repository root unless the utility explicitly says otherwise.
- Inspect `git diff` and `git status` after every maintenance operation.
- Never place credentials, tokens or private keys in scripts or command-line arguments.

## Current utilities

- [`scripts/portfolio_governance.py`](../scripts/portfolio_governance.py) — canonical state and board.
- [`scripts/business_results.py`](../scripts/business_results.py) — business indicators from a private CSV; definitions in [EXECUTIVE-REPORTING.md](../coordinator/EXECUTIVE-REPORTING.md#business-indicators).
- `maintenance/apply_avc_update.py` — idempotent documentation update utility retained for maintenance/history. It resolves the repository root from its own location and updates only its declared documentation targets.

These utilities do not grant permissions, connect external services or authorize autonomous actions.
