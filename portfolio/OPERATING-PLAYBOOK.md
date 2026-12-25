# Manual operacional do portfólio — V1.0

Guia diário do Founder e dos agentes GPT, Claude Code, Codex, Gemini e outros. Complementa, não substitui, [AGENTS.md](../AGENTS.md) e [Focus Lock](FOCUS-LOCK-AND-DELIVERY-CONTROL.md). Não concede novas autorizações. A única fonte de estado é [active-delivery.yml](active-delivery.yml); o [quadro](EXECUTION_BOARD.md) é gerado, nunca editado diretamente.

## 1. Organização e princípios
Founder decide prioridades, orçamento e aceite. AVP administra; ICS opera inteligência comercial; Biblr é responsável pela produção audiovisual; PIA fiscaliza inclusive AVP, com independência funcional. Revisão pelo próprio executor não é auditoria independente.
Revenue-First, Data-Driven, Quality-First, Cost-Aware, AI-Independent, Evidence-Driven, Reuse-First, Simplicity-First, Automation-First e Security-by-Design. WIP=1: ACTIVE, WAITING_EXTERNAL e BLOCKED ocupam a vaga. Trabalho de governança de apoio exige autorização delimitada e registro canônico; não libera WIP. Nenhum quinto projeto ou expansão especulativa.

## 2. Rotina
1. Abrir AVP e executar Daily Start.
2. Aprovar uma única próxima ação com resultado e critério de aceite.
3. Executar Controlled Execution apenas se houver autorização.
4. Revisar PR com PR Review, preferencialmente em sessão separada.
5. Founder decide merge; conferir checks no SHA correto e árvore integrada quando aplicável.
6. Encerrar com Daily Checkpoint, mesmo quando bloqueado.
7. Pesquisa paralela somente Capture Only; não vira desenvolvimento automaticamente.

## 3. Preparação e segurança
- Manter relatório final, registro de achados vigente, inventário de ideias, inventário de módulos e baseline em pasta privada; versões anteriores são histórico. Nunca publicar relatórios privados, dados pessoais, credenciais ou vulnerabilidades.
- Conferir SHAs, PRs e CI; reconciliar divergências sem presumir resultados.
- Conferir proteção da main nos quatro repositórios: PR obrigatória, checks aplicáveis, bloqueio de force push e exclusão. Verificar filtros de workflows e viabilidade de revisão para operador único antes de exigir checks ou aprovações. Alterações administrativas exigem autorização específica.
- Tratar bloqueadores comprovados de segurança, integridade financeira e conformidade conforme Focus Lock. Não abrir nova frente por conveniência.
- R$0 incremental enquanto essa restrição estiver vigente; medir horas humanas e consumo de IA. Não usar serviços pagos, publicar, enviar mensagens, alterar contas, fazer deploy ou merge automático sem autorização correspondente.
- Validar amostra de qualidade com o Founder antes de ampliar produção. Testes sintéticos não provam operação ou receita. Medir margem, recorrência, conversão, esforço e automação com dados reais.

## 4. Prompts reutilizáveis

### DAILY START
Atue como administrador do portfólio pelo AVP. Leia AGENTS.md, Focus Lock, active-delivery.yml, EXECUTION_BOARD.md, políticas vigentes, README/roadmap/handoff do projeto ativo. Confira SHAs, PRs relevantes, CI, pendências e conflitos. Confirme WIP=1, custo e autorizações. Classifique a solicitação IN-SCOPE, CAPTURE-ONLY, URGENT-EXCEPTION ou OWNER-REPRIORITIZATION. Apresente estado dos quatro projetos, entrega ativa, último resultado comprovado, bloqueadores, PRs que exigem atenção, exatamente uma próxima ação, resultado empresarial, critérios de aceite, esforço/custo e exclusões. Aplique o briefing delimitado da seção 13, inclusive quando não houver ideia nova. Não repita auditoria geral, não escreva código ou documentos, não abra PR, não altere prioridade. Aguarde aprovação.

### CONTROLLED EXECUTION
Autorizo exclusivamente a próxima ação explicitamente aprovada nesta sessão. Confirme repositório, escopo, SHA inicial, critérios de aceite, resultado esperado, orçamento, dependências e rollback. Reutilize antes de criar. Execute incremento mínimo e testes pertinentes; apresente evidências e PR verificável se houver alteração. Não amplie escopo, não inicie outra tarefa, não faça merge automático, gastos, deploy, publicação ou alteração administrativa sem autorização correspondente. Registre resultado, riscos, limitações e próxima ação no checkpoint existente.

### PR REVIEW
Revise a PR antes do merge: vínculo à entrega ativa, autorização, diff e mudanças desnecessárias, reutilização, testes comportamentais, checks no SHA correto, segurança, privacidade, licenças, regressão, custo, dependências, critérios de aceite e valor empresarial. Apresente evidências, ressalvas e parecer APROVADA / APROVADA COM RESSALVAS / REPROVADA. Não faça merge. Após integração autorizada, confira SHA integrado e checks aplicáveis. Não declare independência se você foi o executor.

### DAILY CHECKPOINT
Encerre sem iniciar outra tarefa. Registre data, entrega/status, classificação, repositório, SHAs inicial/final, arquivos, PRs abertas/integradas, testes e evidências, resultados técnicos e comerciais, custos, horas humanas efetivamente informadas, bloqueadores, limitações, aprovações, decisões pendentes e exatamente uma próxima ação com instrução de retomada. Diferencie documentado, implementado, testado, integrado, operacional, homologado e comercialmente validado. Atualize YAML somente quando estado real mudar e regenere quadro; não duplique documentação nem publique dados privados. Quando aplicável, execute os comandos do Focus Lock.

Aplique o [Session Continuity Protocol](SESSION-CONTINUITY-PROTOCOL.md): preserve resultados negativos, aprendizados e oportunidades; encerre com prompt exato e portátil no handoff existente e na resposta. Na retomada, reconcilie SHA, PR, checks e autorização atual pelo COMECE POR AQUI. Se não puder persistir, declare NOT_PERSISTED. Não dependa da memória do fornecedor nem trate o prompt como autorização.

### CAPTURE ONLY
Analise material para recuperar conhecimento relevante aos quatro projetos. Identifique ideia, fonte, evidência, problema, benefício, capacidades existentes, duplicação, reutilização, maturidade, custos, riscos e gatilho de reativação. Com autorização documental, registre somente novidade em FUTURE-IDEA-REGISTER.md como CAPTURED. Não abra tarefa, issue, branch ou PR de implementação automaticamente; não altere entrega ativa.

## 5. Retomada após transformação de dezembro de 2026
Referência histórica, não estado paralelo: ICS foi retomado como entrega única; Biblr pausado após encerramento do MVP 2; PIA congelado para expansão; AVP governa. Consulte sempre o YAML para estado, próxima ação, prazos e stop rule atuais. A retomada histórica do Biblr foi posteriormente autorizada por FD-015; consulte o YAML e os checkpoints vigentes, sem repetir gates já comprovados. No ICS, validar produto, programa e canal próprio elegível, rastrear publicação autorizada, cliques, pedidos, comissão e recebimento separadamente; não presumir receita. Corrigir bloqueadores comprovados somente dentro do escopo autorizado. Não contornar restrições de hospedagem ou publicação.

## 6. Revisão semanal e decisão
Conferir atividade dos quatro projetos conforme Focus Lock, evidências de aceite, custos, horas, qualidade, margem, receita e desvios de WIP. Aplicar os limites e datas do YAML; não prorrogá-los retroativamente. Decidir continuar, corrigir, pausar ou fechar conforme evidência e decisão do Founder. Não medir progresso por volume de PRs. PIA verifica resultados sem repetir auditoria geral. A troca de fornecedor de IA não altera a governança.

## 7. Limite de controle
Este manual orienta pessoas e agentes; não é mecanismo técnico de segurança. Proteções GitHub, permissões, CI e aprovações são controles separados. Em conflito, parar e consultar a política canônica e o Founder. Nenhuma instrução aqui autoriza nova entrega, merge ou gasto.

## 8. Market-First — porta obrigatória de entrada
Toda nova iniciativa, produto ou ampliação relevante passa primeiro pelo AVP. Não iniciar código, repositório, agente ou PR de implementação. Perguntar primeiro: quem é o cliente e qual problema concreto precisa resolver?
- Cliente interno (Founder): entrevistar sobre situação atual, frequência, impacto, alternativas usadas, custo/tempo, qualidade mínima, orçamento, resultado esperado e critério de aceite. Medir benefício econômico incremental; necessidade pessoal não comprova demanda externa.
- Cliente externo: atuar como analista de mercado; identificar usuário, comprador, segmento, problema, frequência, concorrentes diretos/indiretos, preços, substitutos, evidência de demanda, entrevistas e disposição real para pagar. Distinguir hipóteses de evidências; não inventar entrevistas, vendas ou tamanho de mercado.
- Ambos: comparar não fazer, comprar, usar, integrar, reutilizar e construir; estimar custo total, esforço humano, margem ou economia, riscos, licenças, diferenciação e menor experimento de validação. Reutilizar auditorias e inventários existentes; não iniciar nova auditoria geral.
- Parecer: DESCARTAR / AGUARDAR / VALIDAR / COMPRAR / INTEGRAR / REUTILIZAR / RECOMENDAR DESENVOLVIMENTO, com evidências datadas, lacunas, contraprovas, limite de esforço e próxima ação. Pode recomendar não investir mesmo contra expectativa inicial. Founder decide; PIA revisa independentemente quando necessário, sem ampliar seu escopo congelado.
- Somente após decisão e autorização canônica WIP=1: produto → requisito → capacidade → lacuna → entrega real → homologação → resultados. Não repetir discovery para incrementos já autorizados, salvo mudança material. Novas ideias enquanto qualquer entrega ocupa o WIP são CAPTURE-ONLY; pesquisa aprofundada requer autorização delimitada e não libera WIP. Registrar no mecanismo existente, sem novo sistema.
### NEW IDEA / MARKET FIRST
Atue como analista de mercado e administrador do AVP. Leia governança e entrega ativa. Pergunte quem é o cliente e entreviste o Founder se interno; se externo, proponha pesquisa verificável de demanda, concorrência, preços e disposição para pagar. Compare alternativas e reutilização, custo total, retorno e riscos. Apresente parecer fundamentado, inclusive não construir, e uma única próxima ação. Não desenvolva, não abra PR de implementação, não altere WIP nem gaste. Se a pesquisa exceder CAPTURE-ONLY, aguarde autorização. Founder decide.

## 9. Comitê de investimentos e inovação
Aplique a [política do comitê](INVESTMENT-AND-INNOVATION-COMMITTEE.md) na entrada Market-First e nas revisões de transição. O Daily Start identifica necessidade de reavaliação; não inicia pesquisa ampliada ou desenvolvimento. Use os papéis analíticos proporcionais ao risco, registre dissenso, evidências, alternativas, limites e parecer no handoff existente. Na conclusão ou congelamento, compare oportunidades atuais antes de propor nova entrega, inclusive não investir. Founder decide e o YAML continua canônico. A política é procedimental; a trava estrutural de reinvestimento está integrada ao CI, com limitações registradas no protocolo de fiscalização independente.

## 10. PMO e fiscalização dos roadmaps
Aplicar [Roadmap and Delivery Assurance](ROADMAP-AND-DELIVERY-ASSURANCE.md) no Daily Start, PR Review, Daily Checkpoint e revisão semanal. Distinguir planejamento de autorização, registrar desvios com evidências e preservar histórico. Não inferir aceite por merge, nem progresso por quantidade de PRs. O YAML permanece canônico; nenhuma revisão libera WIP ou autoriza nova entrega.

## 11. Fiscalização independente
Aplicar [Independent Assurance Protocol](INDEPENDENT-ASSURANCE-PROTOCOL.md) em revisões materiais autorizadas. AVP fiscaliza rotineiramente; PIA audita, recomenda e revalida em contexto separado, sem desenvolvimento ou execução operacional. Autorrevisão não é auditoria independente. Preservar evidências privadas fora do GitHub público.

## 12. Patrimônio intelectual e reutilização
Aplicar [Knowledge and Reuse Protocol](KNOWLEDGE-AND-REUSE-PROTOCOL.md) antes de propor investimento e no encerramento de entregas. Reutilizar baselines e investigar deltas materiais; preservar autoria, direitos, contraprovas e resultados negativos. Lacunas permanecem UNKNOWN. Nenhuma recuperação autoriza implementação ou altera WIP.

## 13. Entrada empresarial única
O [COMECE POR AQUI](../README.md) encaminha cada intenção às políticas existentes. Não duplica estado nem concede autorização. Se a evidência do projeto divergir do YAML, registre a discrepância e proponha reconciliação delimitada; não execute uma próxima ação obsoleta. Antes de nova alocação, aplique comitê, score, PMO, conhecimento e revisão de reinvestimento; fiscalização independente quando autorizada. A troca de IA não altera controles. A entrada não é barreira técnica de segurança.

### Briefing empresarial sob demanda
No Daily Start ou entrada sem intenção específica, aplique [Radar](ENTERPRISE-OPPORTUNITY-RADAR.md), [Priorização Dinâmica](DYNAMIC-PRIORITIZATION-AND-ENTERPRISE-BACKLOG.md) e [Continuidade](SESSION-CONTINUITY-PROTOCOL.md). Preserve o comitê, scorecard, conhecimento, Focus Lock e Reinvestment Gate existentes. Verifique somente deltas materiais e sinais disponíveis por acesso autorizado, sem ativar coletores ou iniciar campanha de pesquisa. Registre fontes/datas, grupos de ideias consultados, cobertura, lacunas, contraprovas e distinção entre ausência de sinal e ausência de acesso. Sem ideia nova, recupere candidatos históricos e aprendizados; compare apenas finalistas plausíveis com a entrega vigente e custo de interrupção. Não force ranking nem invente demanda. Apresente estado dos quatro projetos, último resultado comprovado, oportunidades qualificadas ou nenhuma, parecer consultivo, decisão necessária e uma única próxima ação (continuar, validar, aguardar ou não investir). Com WIP ocupado, CAPTURE-ONLY para ideias futuras salvo apoio delimitado autorizado; revisão excepcional não altera prioridade. Encerramento/freeze/stop exige reinvestimento antes de nova alocação. Entrada somente leitura: persistência do handoff ou captura exige autorização; se indisponível, checkpoint portátil NOT_PERSISTED. Encerre com prompt exato. Não há monitoramento contínuo operacional homologado.
