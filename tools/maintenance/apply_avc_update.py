from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APPENDS = {
    "portfolio/ROADMAP-2027.md": """
## Proposed portfolio capabilities — documentation only

- OpenPost Adoption: see `docs/OPENPOST-ADOPTION-INSTITUTIONAL.md`. Evaluation only; no account connection or publication permission.
- Portfolio Engineering Intelligence: see `docs/PORTFOLIO-ENGINEERING-INTELLIGENCE.md`. Staged proposal aligned to the AI Engineering Harness; no agent execution or repository-write grant.

Both proposals preserve venture autonomy, canonical sources, the AVC's bounded authority, target-supervisor acceptance, and Founder approval for critical actions. They do not change existing phase completion or venture commitments.
""",
    "docs/STATUS.md": """
## Additional proposals recorded

- OpenPost Adoption: institutional evaluation policy documented; implementation, deployment and account integrations are NOT IMPLEMENTED.
- Portfolio Engineering Intelligence: institutional capability proposal documented; runtime, agents, connectors and write grants are NOT IMPLEMENTED.
- These proposals do not change the current read-only-first implementation status or grant any new permissions.
""",
    "portfolio/PORTFOLIO-REGISTER.md": """
## Proposed shared capabilities (not ventures)

- OpenPost: candidate external distribution/scheduling capability; governed by `docs/OPENPOST-ADOPTION-INSTITUTIONAL.md`. Biblr and ICS retain canonical editorial and commercial data.
- Portfolio Engineering Intelligence: proposed cross-venture engineering operating capability; governed by `docs/PORTFOLIO-ENGINEERING-INTELLIGENCE.md` and the existing AI Engineering Harness. AVC coordinates; PIA remains read-only portfolio intelligence; project supervisors retain local authority.

These entries do not create new ventures or alter canonical repository ownership.
""",
    "references/SOURCE-REGISTER.md": """
| OpenPost upstream repository | External distribution/scheduling candidate; feature and license due diligence | Evaluation reference only; no dependency or deployment approved |
| Greptile, Claude Code, OpenCode and comparable engineering tools | Portfolio Engineering Intelligence buy-versus-build evaluation | Candidates only; no vendor selected or access authorized |
"""
}

for rel, addition in APPENDS.items():
    path = ROOT / rel
    if not path.exists():
        raise SystemExit(f"Arquivo obrigatório ausente: {rel}. Nenhuma alteração aplicada.")
    text = path.read_text(encoding="utf-8")
    marker = "## Proposed portfolio capabilities — documentation only" if rel == "portfolio/ROADMAP-2027.md" else (
        "## Additional proposals recorded" if rel == "docs/STATUS.md" else (
            "## Proposed shared capabilities (not ventures)" if rel.startswith("portfolio/") else
            "| OpenPost upstream repository |"
        )
    )
    if marker in text:
        print(f"Já aplicado: {rel}")
        continue
    if rel == "references/SOURCE-REGISTER.md":
        text = text.rstrip() + "\n\n" + addition.strip() + "\n"
    else:
        text = text.rstrip() + "\n\n" + addition.strip() + "\n"
    path.write_text(text, encoding="utf-8")
    print(f"Atualizado: {rel}")

print("Aplicação concluída. Revise o diff antes de criar commit.")
