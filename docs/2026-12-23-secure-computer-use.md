# Secure computer use: Freefall, NOCA and OpenShell

2026-12-23 | P1 evaluation | CAPTURE-ONLY

Sources: https://github.com/jessefreitas/freefall and https://github.com/jessefreitas/NOCA (READMEs reviewed; upstream https://github.com/walidboulanouar/freefall and https://github.com/NVIDIA/NOCA). Freefall declares MIT, Windows/Linux preview and unsigned Windows installer; NOCA declares Apache-2.0 and experimental status. Verify upstream provenance, licenses and release integrity before use. Integration is a hypothesis, not demonstrated.
Candidate architecture: voice/screen interface, vendor-neutral planner, scoped executor, isolated target VM and agent sandbox, network/filesystem allowlists, credentials outside sandbox, action approvals, emergency stop, audit traces and independent outcome validation. Prefer existing APIs and deterministic tools over desktop control. Never grant unrestricted access to production or personal desktop; redact sensitive screen content and require approval for external consequential actions.
README-reported NOCA full success: OSWorld 1.0 88.1%, OSWorld 2.1 44.4%, WebArena-Verified 76.4%; different tasks/models, not reproduced. Compare existing automation against isolated pilot on authorized synthetic tasks: success, unauthorized actions, recovery, latency, cost per accepted result and trace completeness. Reject if security or economics regress. Reuse across Biblr, ICS, PIA only after validation.

## Governance
WIP=1; incremental budget R$0; preserve current roadmap and checkpoints. Audit existing modules and PRs, verify sources/licenses, establish baseline, acceptance thresholds and rollback before any separately authorized implementation. No runtime changes, installations, credentials, external deployment or merge. Runtime tests NOT_RUN. Archive inspection was partial; no proprietary materials or personal conversation identifiers reproduced. Benefits are hypotheses.
