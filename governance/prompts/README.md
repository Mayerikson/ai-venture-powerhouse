# Prompt Library — AVP Portfolio Audit

This folder contains the complete, versioned prompt set for auditing BIBLR, ICS, PIA and AVP.

## Read order

1. [Prompt Mestre V3.1 — Consolidado](PROMPT-MESTRE-V3.1-CONSOLIDADO.md)  
   The canonical methodology, governance rules, audit criteria, three AI-control layers, 15-day review, six deliverables and approval gates.

2. [Original master prompt — recovered source](PROMPT-MESTRE-BASE-ORIGINAL-RECUPERADO.md)  
   The recovered 609-line source text, preserved without editing. This is the historical source, not the complete V3.1 consolidation.

3. [Codex operational prompt](PROMPT-OPERACIONAL-CODEX-AUDITORIA.md)  
   Technical forensic inspection, repository evidence, local test/CI analysis and cross-project engineering review. Read-only.

4. [GPT operational prompt](PROMPT-OPERACIONAL-GPT-AUDITORIA-E-REVISAO.md)  
   Business analysis, product discovery, viability, adversarial review of technical findings, comparative portfolio assessment and master action plan.

5. [GPT-only fallback — without Codex](MODO-GPT-ONLY-AUDITORIA-SEM-CODEX.md)  
   Complete procedure when Codex is unavailable. It preserves the same methodology and six deliverables while marking execution-dependent checks as NOT RUN / NOT VERIFIED.

6. [Conversation continuity handoff](../../portfolio/handoffs/2026-12-17-codex-chatgpt-audit-continuity.md)  
   Captures the discussion, decisions and restart instructions from 2026-12-17.

7. [Decision Register V3.1](DECISION-REGISTER-V3.1.md)  
   Chronological/subject-based record of the requirements and decisions behind the prompt system.

## Operating modes

### Mode A — Codex + GPT (preferred when both are available)
- Codex performs technical forensics and gathers repository/test evidence.
- GPT independently evaluates the business problem, product, viability, architecture and security implications, then challenges and consolidates Codex findings.
- AVP stores the approved institutional records.
- Founder retains final authority.

### Mode B — GPT only
- GPT reads the repositories through the connected GitHub source or analyzes supplied source snapshots and CI evidence.
- GPT produces the same six reports.
- Any test, benchmark, stress test or local behavior it cannot execute is marked NOT RUN / NOT VERIFIED.
- The Founder may run exact commands supplied by GPT and return logs tied to a commit SHA.

The two modes use the same criteria, scope, evidence labels and approval gates. Tool availability changes the evidence that can be collected, not the standard of truth.

## Required six reports

1. AVP — governance/control-plane audit.
2. BIBLR — individual audit.
3. ICS — individual audit.
4. PIA — individual audit.
5. Portfolio Comparative Assessment.
6. Master Action Plan.

## Governance

- Initial audit is read-only.
- No code edits, branches, commits, Issues, PRs, merges, deploys, paid services or external actions during the initial audit.
- Do not write final audit reports into the AVP until the applicable Founder approval is recorded.
- Consult the canonical AVP state and active WIP before every phase.
- A new idea is not an implementation authorization.
- Never claim technical enforcement unless it has been verified.
