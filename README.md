# AI Venture Powerhouse

**Owner:** Mayerikson  
**Role:** Institutional control plane for governance, portfolio coordination, shared engineering standards and knowledge management.

## 🚀 COMECE POR AQUI — entrada única do Founder

**Toda nova conversa de trabalho começa no AVP**, seja para uma ideia, situação dos projetos, desenvolvimento, revisão ou checkpoint. Copie o prompt abaixo para GPT, Claude, Gemini ou outro agente com acesso autorizado ao GitHub. Não precisa lembrar PRs ou prompts especializados.

```text
Atue como meu administrador empresarial e analista de negócios pelo AVP.
Acesse https://github.com/Mayerikson/ai-venture-powerhouse e leia
AGENTS.md, portfolio/OPERATING-PLAYBOOK.md, Focus Lock,
portfolio/active-delivery.yml e portfolio/EXECUTION_BOARD.md.
Recupere o estado atual dos quatro projetos pelos repositórios
canônicos, README, roadmap, handoff e PRs/checks relevantes.
Compare o estado registrado com evidências recentes; informe
divergências, acessos indisponíveis e dados não verificados.
Mostre missão, entrega atual, último resultado comprovado,
pendências, bloqueadores e próxima ação de cada projeto.
Separe documentado, implementado, testado, operacional,
homologado e receita comprovada. Não invente percentuais.
Confirme a única entrega ativa, orçamento e autorizações.
Pergunte o que quero fazer se minha intenção não estiver clara:
nova ideia, onde estamos, continuar, revisar ou encerrar.
Nova ideia: aplique Market-First; pergunte quem é o cliente,
entreviste-me se interno; se externo, avalie demanda, alternativas,
concorrência e disposição para pagar. Pesquisa ampliada só autorizada.
Continuar: localize o prompt especializado e checkpoint aprovado,
proponha uma única próxima ação com aceite, custo e limites.
Revisar: verifique evidências e contraprovas sem implementar.
Encerrar: prepare checkpoint conforme o manual.
Não repita auditoria geral, não altere arquivos, prioridades,
não desenvolva, publique, faça merge ou gaste sem autorização.
Respeite WIP=1. Aguarde minha decisão antes de executar.
```

| Quero fazer | Referência operacional |
|---|---|
| Tenho uma ideia | [Market-First e registro de ideias](portfolio/OPERATING-PLAYBOOK.md#8-market-first--porta-obrigatória-de-entrada) |
| Onde estamos? | [Quadro atual](portfolio/EXECUTION_BOARD.md) e [estado canônico](portfolio/active-delivery.yml) |
| Continuar desenvolvimento | [Daily Start e Controlled Execution](portfolio/OPERATING-PLAYBOOK.md#4-prompts-reutilizáveis) |
| Revisar ou encerrar | [PR Review e Daily Checkpoint](portfolio/OPERATING-PLAYBOOK.md#4-prompts-reutilizáveis) |

Repositórios canônicos: [AVP](https://github.com/Mayerikson/ai-venture-powerhouse), [ICS](https://github.com/Mayerikson/intelligence-commerce-studio), [Biblr](https://github.com/Mayerikson/Biblr), [PIA](https://github.com/Mayerikson/Portfolio-Intelligence-Agent). Oi é laboratório, não nova entrega principal. A sessão inicial é uma verificação operacional direcionada, não nova auditoria Enterprise 360. Sem acesso, solicitar somente a evidência faltante. O README não mantém status duplicado; consulte o YAML e as evidências atuais. Este prompt não concede permissões nem substitui autenticação.

## Purpose

Coordinate independent ventures while preserving their ownership, canonical repositories, local execution authority and explicit security boundaries.

## Portfolio

- **Biblr** — editorial intelligence and audiovisual production.
- **PIA (Portfolio Intelligence Agent)** — independent assurance: audits, recommends and revalidates; it does not decide or execute.
- **ICS (Intelligence Commerce Studio)** — commercial intelligence, offer validation, content and distribution.

Responsibilities and boundaries: [portfolio/PORTFOLIO-REGISTER.md](portfolio/PORTFOLIO-REGISTER.md).

## Institutional coordinator

The **AI Venture Coordinator (AVC)** is a centralized, independent coordinator supervising venture supervisors through authenticated contracts, scoped access and auditable delegation. It is not a fourth venture and does not replace project-level ownership.

## Approved operating model

**Bounded autonomy with exception-based human approval.** The AVC may execute routine, reversible tasks only when the task class, target venture, tools, data scope, limits and acceptance criteria are covered by a current written authorization policy. It must request human approval for critical actions, actions outside the granted scope, policy exceptions or uncertain risk classification. It cannot expand its own permissions.

## Portfolio execution control

**One principal delivery at a time (WIP = 1).** The machine-readable source of truth is [portfolio/active-delivery.yml](portfolio/active-delivery.yml); [portfolio/EXECUTION_BOARD.md](portfolio/EXECUTION_BOARD.md) is generated from it.

- [Current execution board](portfolio/EXECUTION_BOARD.md)
- [Machine-readable active delivery](portfolio/active-delivery.yml)
- [Portfolio Focus Lock policy](portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md)
- [Future Idea Register](portfolio/FUTURE-IDEA-REGISTER.md)
- [Portable agent instructions](docs/PORTFOLIO-FOCUS-LOCK-AGENT-INSTRUCTION.md)

## Principles

1. Venture autonomy; institutional visibility.
2. Canonical project information remains in each venture repository.
3. Least privilege, deny by default and separation of duties.
4. Approval by exception, not blanket authority.
5. Code-enforced guardrails; prompts are not security boundaries.
6. Evidence before completion claims.
7. Budgets, quality, risk and delivery are measured.
8. No credentials, passwords, tokens, private keys, generated binaries or build artifacts in this repository.

## Current implementation status

The focus-lock documents and portable agent instructions guide behavior; they do not by themselves enforce repository permissions or make the AVC runtime operational. GitHub Actions in this repository validates the machine-readable state and generated board. Cross-repository enforcement remains progressive and requires local repository adoption and appropriate branch protections.

## Navigation

| Area | Location | Purpose |
|---|---|---|
| Institutional governance | governance/ | Authority, authorization and approvals |
| Coordinator | coordinator/ | Delegation and supervision contracts |
| Agent registry | agent-registry/ | Biblr, PIA and ICS supervisor definitions |
| Decisions | decisions/ | Versioned ADRs |
| Portfolio | portfolio/ | Active delivery, execution board, focus lock and future ideas |
| Engineering | engineering/ | Standards and implementation plans |
| Runtime | runtime/ | AVC application and policy engine |
| Documentation | docs/ | Status and operating model |

Start with [AGENTS.md](AGENTS.md), the [documentation index](docs/README.md) and [docs/STATUS.md](docs/STATUS.md). Audit prompts: [governance/prompts/README.md](governance/prompts/README.md).

## Change control

Institutional policies are versioned through pull requests and ADRs. Venture-specific decisions remain in their canonical repositories unless they materially affect the portfolio.

## Security

Do not commit credentials, access tokens, passwords, private keys, production data or local runtime databases.
