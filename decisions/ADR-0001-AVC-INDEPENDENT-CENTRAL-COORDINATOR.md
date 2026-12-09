# ADR-0001: Independent Centralized AI Venture Coordinator

- **Status:** Accepted
- **Decision owner:** Founder / Owner
- **Scope:** AI Venture Powerhouse institutional architecture

## Context
The portfolio needs one cross-venture coordination point capable of seeing the approved state of Biblr, PIA and ICS without collapsing their autonomy or repositories.

## Decision
Create the AI Venture Coordinator (AVC) as a centralized, independent institutional agent in AI Venture Powerhouse. It supervises the Biblr, PIA and ICS supervisors through explicit, versioned communication contracts.

Authority is supervision and delegation subject to approval. The initial implementation is read-only visibility. Delegation and writes are added only through explicit, auditable permissions.

PIA remains the portfolio intelligence and Portfolio Execution Control capability; it does not own or command the AVC.

## Consequences
- A common supervisor reporting contract is required.
- Each venture retains its own supervisor, roadmap and source repository.
- The AVC must disclose stale or missing reports.
- Cross-venture changes require owner approval.
- Runtime implementation is a separate milestone and is not implied by this ADR.
