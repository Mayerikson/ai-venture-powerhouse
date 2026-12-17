# Decision Register — Prompt Mestre V3.1 e Auditoria do Portfólio

**Data de consolidação:** 2026-12-17  
**Escopo:** BIBLR, ICS, PIA e AVP  
**Status:** registro documental das decisões discutidas; não é autorização de implementação.

## 1. Objetivo institucional

Construir um método repetível para avaliar se os quatro projetos resolvem problemas reais, se as soluções são tecnicamente corretas, seguras, viáveis e sustentáveis, e se o portfólio permanece organizado e alinhado ao objetivo.

Princípio central: compreender o problema antes de construir a solução. A tecnologia deve ser consequência da necessidade validada, não o objetivo em si.

## 2. Papéis definidos

- Senior Business Analyst: investigar profundamente a dor do cliente, o processo atual e o impacto.
- Product Owner / Product Manager: proteger visão, escopo, prioridades, PRD, roadmap e critérios de aceite.
- Tech Lead / Software Architect: definir solução técnica proporcional, modular, segura e sustentável.
- Cybersecurity Specialist: realizar revisão independente dos riscos críticos.
- Especialistas de dados, QA, DevOps e SRE: participar quando a tarefa exigir.

A equipe pode ser virtual e sob demanda; não criar agentes ou infraestrutura desnecessários.

## 3. Governança e autoridade

- O Founder é a autoridade final.
- O AVP é o centro institucional de governança delegada, registro, políticas, evidências e rastreabilidade.
- Os supervisores dos projetos verificam aderência às políticas e aos objetivos.
- Agentes e ferramentas atuam dentro das permissões concedidas.
- O AVP não pode se autoautorizar a alterar políticas reservadas ao Founder.
- A existência de uma regra documental não prova enforcement técnico.

Nenhum novo repositório deve ser criado para essa finalidade. Reutilizar o AVP existente.

## 4. Auditoria dos quatro projetos

Todos os quatro projetos devem receber auditoria individual: AVP, BIBLR, ICS e PIA. O AVP não é excluído da auditoria por ser a camada central.

A auditoria considera:
- problema, cliente, dor, demanda e alternativas;
- Product Discovery, PRD, critérios de aceite e valor;
- arquitetura, código, dependências, dados, testes e CI;
- segurança cibernética e Secure SDLC;
- stress, confiabilidade, performance e recuperação;
- viabilidade econômica e operacional;
- uso de IA, custo, tokens, modelos e dependências;
- documentação, organização, rastreabilidade e onboarding;
- o que já existe e não deve ser recriado.

## 5. Seis entregáveis principais

1. Auditoria individual AVP.
2. Auditoria individual BIBLR.
3. Auditoria individual ICS.
4. Auditoria individual PIA.
5. Portfolio Comparative Assessment.
6. Master Action Plan.

Os quatro relatórios individuais usam a mesma régua. A comparação não favorece projetos com mais código, commits ou documentos. Maturidade técnica, operacional e comercial são avaliadas separadamente. Probabilidade de sucesso é qualitativa (alta/média/baixa) quando não houver dados estatísticos adequados.

## 6. Codex + GPT e contingência GPT-only

- Codex: investigação técnica, leitura local, análise de histórico e execução controlada de testes permitidos.
- GPT: análise empresarial, produto, viabilidade, revisão adversarial das conclusões e consolidação.
- GPT-only: se Codex não estiver disponível, GPT conduz a auditoria com GitHub conectado ou arquivos/logs fornecidos, mantendo os mesmos critérios e seis entregáveis.
- No GPT-only, testes, benchmarks, stress tests e comportamentos que não puderem ser executados devem ficar como NOT RUN / NOT VERIFIED, nunca como PASS.
- Os critérios não mudam com a ferramenta; muda apenas a evidência que pode ser obtida.

## 7. Evidência e precisão

Toda afirmação deve ser classificada como FATO, INFERÊNCIA, HIPÓTESE ou NÃO VERIFICADO. Todo achado factual deve conter arquivo/linha, SHA, PR/Issue, log, comando ou artefato. Documentação não prova implementação. Teste não executado não é aprovado. Não inventar usuários, entrevistas, vendas, receita, métricas ou validações.

## 8. Três camadas de controle de IA

1. **Seleção especializada:** escolher solução determinística, algoritmo, SLM, LLM ou serviço especializado conforme a tarefa e qualidade necessária.
2. **Benchmark e integridade:** Golden Dataset, baseline reproduzível, métricas de qualidade, tokens, custo, latência, retries, fallback e rastreio de versão/modelo/prompt/dataset.
3. **Evolução e proteção:** monitorar mudanças de modelo/alias, detectar regressão, aplicar quotas e tetos de custo, exigir aprovação de mudanças relevantes e manter rollback.

Não atribuir intenção de aumentar custos sem prova. O objetivo é custo total eficiente sem sacrificar qualidade. A auditoria inicial inventaria o que existe; benchmarks e instrumentação são fases posteriores, aprovadas e mensuradas.

## 9. Ideias, melhorias e aprendizado cruzado

Registrar ideias próprias, externas, erros, acertos, melhorias de especificação e arquiteturas reutilizáveis. Cada ideia deve ser avaliada em relação aos quatro projetos, inclusive se melhora imediatamente um projeto em andamento ou simplifica uma solução existente. Também verificar iniciativas já provisionadas para evitar duplicação.

O registro é CAPTURED por padrão e não autoriza implementação. Transferência entre projetos exige análise de compatibilidade, segurança, custo e manutenção.

## 10. Prevenção de desvio e revisão quinzenal

A cada 15 dias, revisar alinhamento ao problema original, PRD, roadmap, escopo, entregas, riscos, segurança, custos, prazos, documentação e aprendizados. Usar VERDE, AMARELO e VERMELHO com evidências. Riscos críticos são tratados imediatamente, sem esperar a revisão.

Respeitar o WIP canônico do AVP. Uma ideia ou auditoria não pode interromper silenciosamente a entrega ativa. Repriorização é decisão do Founder e deve registrar o trade-off.

## 11. Organização e onboarding

Manter Single Source of Truth, local canônico para cada artefato, versionamento, identificadores, status, origem e histórico. Documentação deve permitir que uma pessoa tecnicamente competente compreenda o projeto, localize arquivos, execute testes e entregue mudanças sem depender de treinamento informal. Não reorganizar diretórios antes de inventário e autorização.

## 12. Segurança da primeira fase

A auditoria inicial é somente leitura. Sem editar código, criar branches/commits/Issues/PRs, fazer merges, alterar configurações ou permissões, executar deploy/publicação, acessar produção de forma invasiva, gerar custos ou executar testes destrutivos.

Apresentar relatórios e recomendações; a gravação e a implementação seguem o processo de aprovação do AVP e do Founder.

## 13. Proveniência dos documentos

- [Prompt Mestre base original recuperado](PROMPT-MESTRE-BASE-ORIGINAL-RECUPERADO.md): texto original de 609 linhas preservado sem edição.
- [Prompt Mestre V3.1 consolidado](PROMPT-MESTRE-V3.1-CONSOLIDADO.md): versão organizada com as evoluções discutidas.
- [Prompt Codex](PROMPT-OPERACIONAL-CODEX-AUDITORIA.md): protocolo técnico.
- [Prompt GPT](PROMPT-OPERACIONAL-GPT-AUDITORIA-E-REVISAO.md): protocolo de negócio/produto e revisão adversarial.
- [Modo GPT-only](MODO-GPT-ONLY-AUDITORIA-SEM-CODEX.md): alternativa completa sem Codex.
- [Handoff de continuidade](../../portfolio/handoffs/2026-12-17-codex-chatgpt-audit-continuity.md): contexto de retomada.

Este registro descreve decisões e regras. Não declara que a auditoria foi executada, que os seis relatórios finais já existem ou que benchmark, Golden Dataset, Model Router e monitoramento estejam implementados.
