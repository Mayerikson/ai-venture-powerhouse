# Agent Topology

```mermaid
flowchart TD
    F[Founder / Owner] --> AVC[AI Venture Coordinator]
    AVC <--> BS[Biblr Supervisor]
    AVC <--> PS[PIA Supervisor]
    AVC <--> IS[ICS Supervisor]
    BS --> BA[ Biblr specialist agents ]
    PS --> PA[ PIA specialist agents ]
    IS --> IA[ ICS specialist agents ]
    AVC --> L[Portfolio communication layer]
    L --> E[Audit log and evidence index]
```

## Separation of concerns
- Founder: final authority.
- AVC: institutional supervision and coordination.
- Venture supervisors: local planning, execution supervision and quality.
- Specialist agents: scoped work under their supervisor.
- Communication layer: authenticated transport, schema validation, event delivery and audit.

## Failure isolation
A failed or unavailable supervisor must not cause the AVC to assume authority over that venture. Mark its status as unavailable/stale, retain the last known timestamp and escalate.
