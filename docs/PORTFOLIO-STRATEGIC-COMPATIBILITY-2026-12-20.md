# Avaliação de compatibilidade estratégica — 20/12/2026

**Registro:** AVP-COMPAT-2026-12-20. **Status:** CAPTURED / CAPTURE-ONLY — registro documental expressamente autorizado pelo Founder, não backlog nem ADR de adoção. **Entrega principal:** BIBLR-MVP2-MOTION-001 ACTIVE; WIP=1; M2-01B parcial/bloqueado; ICS pausado; PIA congelado; orçamento incremental R$0. Mantém os 75 IDs Common Ideas anteriores; A01–C11 são rótulos locais desta análise, não novos IDs institucionais, requisitos ou tarefas. Não altera YAML, quadro gerado, roteiro, custos, permissões, publicação ou decisões anteriores. Nenhuma promoção automática. Revisão independente: NOT_RUN.

## 1. Resumo executivo e método

A maior aderência é ao MVP2 cinematográfico do Biblr (workflow, direção visual, consistência, câmera, atuação, continuidade). AVP beneficia-se de observabilidade dos agentes, coordenação e engenharia, mas grande parte já está documentada; ICS tem fit seletivo em criativos, produtos, inteligência comercial e medição; PIA verifica evidências, não orquestra/implementa. Classificação considera finalidade, estratégia, valor, viabilidade conceitual versus comprovada, redundância, complexidade e coerência. SIM = contribuição justificável (inclusive método já existente), PARCIAL = condição/adaptação; NÃO = sem justificativa; INCONCLUSIVO = informação insuficiente; OUTRA OPORTUNIDADE = registro independente, nunca quinto projeto automático. Toda associação é consultiva. Prioridade significa relevância de investigação, não autorização, prazo ou esforço comprometido.

## 2. Diagnóstico verificável do portfólio

| Repo / main observado em 20/12 | Finalidade / estado observado | Evidências |
|---|---|---|
| Biblr — 250d846719ce7e2a4428448b7326a64a920273cc | Estúdio audiovisual local-first, inteligência de audiência, evidências, revisão. MVP1 encerrado como prova ilustrada, não filme/publicação homologados. MVP2: piloto original 60–120 s, antes prova 10–20 s; dois personagens, atuação, diálogo, continuidade, sincronismo. Motores Research/Trends/Alerts/Topics, storyboard, Visual Bible e FFmpeg existem. M2-01B parcial/bloqueado: Wikimedia amostra real HTTP 200/7 dias registrada, zero elegíveis para ranking; BigQuery pack SELECT preparado, sem export real homologado; M2-01C não realizado. Nenhum tema comercial eleito. | E1 |
| ICS — d796e5502a20195e22555f3babdf0904168c8e67 | Inteligência comercial/afiliados, seleção, evidence scorecard, content engine, voz governada, rascunho OpenPost, import de resultados. Presença de módulos não comprova deploy, venda ou receita. Piloto exige nicho/programa/canal elegíveis, produtos reais, direitos e import reconciliado. Software pausado no YAML; atividade manual preexistente apenas nos limites já autorizados. | E2 |
| AVP — d817e62344a2db8c9975d9f701e13b2a7f28ab94 | Camada institucional AVC coordena; FastAPI/SQLite local, política, aprovações por digest, logs; sem executor externo ou integração ativa. Referência AEP já cobre loop delimitado, schemas, seleção, falhas, objetivos, cron, delegação/MCP candidatos. WIP=1. | E3 |
| PIA — 92ff71910300bbbb750fb4e7afdb1c6e11861a7e | Mandato de 18/12: fiscal permanente, verifica/recomenda/revalida, AVP decide. S0–S2 Fastify/React/autenticação/permissões/catálogo; 71 testes em memória reportados, validação PostgreSQL real pendente. S3 não autorizado, congelado. Papéis de oportunidade/execução antigos são baseline em reconciliação, não mandato novo. | E4 |

Divergência preservada: AVP `portfolio/ACTIVE-DELIVERY.md` (15/12) ainda indica ICS antigo; autoridade é [YAML](../portfolio/active-delivery.yml) e [board](../portfolio/EXECUTION_BOARD.md) reconciliados em 19/12. O checkpoint Biblr registra evidência mais nova de Wikimedia e BigQuery; isso não libera WIP nem prova demanda. Não corrigir estado nesta captura.

## 3. Inventário e proveniência

- F1 — resumo do owner e episódio Lex Fridman #507 (Boris Cherny/Katelyn Lesse), [episódio original](https://www.youtube.com/watch?v=Ghu6Od2nCuA). Consulta de título/descrição/outline, não transcrição integral.
- F2 — PDFs TLC Kickoff Agentic Development (40 pp.) e T3 Elevate Aula 3 Product Engineer (58 pp.); cursos e metodologia, não prova independente de percentuais/prazos.
- F3 — [Maus-Orca](https://github.com/leninejunior/maus-orca), README observado blob 1ca4fd06e31391b645171fd5d4645e86fc4365dd; [Orca](https://github.com/stablyai/orca) dependência declarada. Sem instalação, teste funcional ou verificação de todos os ambientes.
- F4 — ZIP privado do owner, `Descricao da Aula (80).zip` (nome do arquivo apesar de 107 entradas): 94 descrições Word (sem número + 1–93), 2 placeholders, 5 PDFs, 4 HTML salvos (Blender, VidGuy, Kive, fal depth-anything-video), ZIP interno HumanBlenderCamera (SKILL, referências de direção/revisão física/prompt, YAML), texto com link de slide. Extração textual/inventário estático, 32 descrições curtas só com título/ausência de conteúdo; duplicatas temáticas, não duplicação de ideias. HTML não é instalador/binário executável nem prova de integração. Link slide indisponível.
- F5 — mensagens compartilhadas sobre cloud/local e pipeline de dados/validação; relatos não comprovados independentemente, sem dados pessoais ou texto bruto neste registro.
- F6 — artigo compartilhado sobre maestro de agentes e afirmações Adobe/Meta. Lançamento Vivo/Google corroborado pela [TELETIME](https://teletime.com.br/18/12/2026/vivo-agentes-ia/) e [TeleSíntese](https://telesintese.com.br/vivo-lanca-hub-de-agentes-de-ia-para-pequenas-e-medias-empresa/); oferta vinculada a assinatura, não gratuitamente universal. Adobe/Meta específicas não verificadas, sem decisão baseada em notícia.
- F7 — PDFs Estruturação de Roteiros para Vídeos Longos no YouTube (18 pp.) e Pacote de Ativadores para Histórias Longas (22 pp.); estruturas/hipóteses, RPM e monetização não validados.
- F8 — mensagens com Flow/CLI/MCP, rankings de fornecedores, SHEIN, jogos corporativos/educativos, ideia anime e alegação matemática. Vídeo matemático indisponível; não há confirmação de prova; sem tratar tiers/gratuidade como fatos.
- F9 — Material.pdf, Human Academy, Prospecção e AI (20 pp.), posicionamento, discovery/criação/refino, apresentação e contato personalizado; relato de resultados não verificado.
- F10 — [OWASP prompt injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), [CISA cloud shared responsibility](https://www.cisa.gov/sites/default/files/2023-05/Cloud%20Security%20Technical%20Reference%20Architecture%20v2.pdf), [YouTube monetização](https://support.google.com/youtube/answer/1311392), [YouTube direitos/elegibilidade](https://support.google.com/youtube/answer/2490020); consultados para limites, sem parecer jurídico.

**Limites de cobertura:** 158 páginas PDF, texto extraído; páginas muito visuais, vídeos integrais, curso completo e links externos indisponíveis não inspecionados integralmente. Não se trata de auditoria forense de todo o código nem pesquisa completa de mercado. Sem reprodução de prompts, slides/imagens, material privado, mensagens pessoais, código ou mídia do curso no repo público; referências e princípios abstratos apenas. Direitos de redistribuição não estabelecidos. Nenhum serviço, API paga, deploy, execução, conta, publicação ou teste de mídia foi ativado.

### Evidências de projeto (links da baseline fixa)

- E1 — [Biblr README](https://github.com/Mayerikson/Biblr/blob/250d846719ce7e2a4428448b7326a64a920273cc/README.md); [checkpoint CURRENT](https://github.com/Mayerikson/Biblr/blob/250d846719ce7e2a4428448b7326a64a920273cc/video-biblico-pipeline/docs/checkpoints/CURRENT.md); [plano MVP2](https://github.com/Mayerikson/Biblr/blob/250d846719ce7e2a4428448b7326a64a920273cc/video-biblico-pipeline/docs/MVP1-CLOSURE-MVP2-PLAN.md); [catálogo Motion](https://github.com/Mayerikson/Biblr/blob/250d846719ce7e2a4428448b7326a64a920273cc/video-biblico-pipeline/docs/BIBLR-MOTION-PRODUCTION-CATALOG.md); [Visual Bible](https://github.com/Mayerikson/Biblr/blob/250d846719ce7e2a4428448b7326a64a920273cc/video-biblico-pipeline/vbp/visual_bible.py); [contrato de oportunidade](https://github.com/Mayerikson/Biblr/blob/250d846719ce7e2a4428448b7326a64a920273cc/video-biblico-pipeline/vbp/editorial_opportunity.py).
- E2 — [ICS README](https://github.com/Mayerikson/intelligence-commerce-studio/blob/d796e5502a20195e22555f3babdf0904168c8e67/README.md); [status](https://github.com/Mayerikson/intelligence-commerce-studio/blob/d796e5502a20195e22555f3babdf0904168c8e67/PROJECT-STATUS.md); [MVP scope](https://github.com/Mayerikson/intelligence-commerce-studio/blob/d796e5502a20195e22555f3babdf0904168c8e67/docs/MVP-001-SCOPE.md); [reuso Biblr/ICS](https://github.com/Mayerikson/intelligence-commerce-studio/blob/d796e5502a20195e22555f3babdf0904168c8e67/docs/architecture-decisions/ADR-011-biblr-ics-reuse-boundaries.md).
- E3 — [Charter](../governance/CHARTER.md), [Status](STATUS.md), [runtime](../runtime/src/avc/main.py), [AEP](../engineering/AGENT-ENGINEERING-REFERENCE.md), [B13](PORTFOLIO-INNOVATION-REVIEW-2027-THIRTEENTH-BATCH.md), [WIP policy](../portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md).
- E4 — [PIA README](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/92ff71910300bbbb750fb4e7afdb1c6e11861a7e/README.md); [Mandato](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/92ff71910300bbbb750fb4e7afdb1c6e11861a7e/docs/audits/enterprise-360/MANDATE.md); [Opportunity Learning](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/92ff71910300bbbb750fb4e7afdb1c6e11861a7e/docs/knowledge/OPPORTUNITY-LEARNING-SPEC.md) é histórico/documental, subordinado à reconciliação do mandato.

## 4. Matriz completa (42 unidades; classificação por projeto)

| ID | Ideia | Biblr | ICS | AVP | PIA |
|---|---|---|---|---|---|
| A01 | Código por IA com revisão e testes | SIM | SIM | SIM | SIM |
| A02 | Validação independente de dados/código/resultados | SIM | SIM | SIM | SIM |
| A03 | Maestro de agentes especializados | PARCIAL | PARCIAL | SIM | NÃO |
| A04 | Agentes persistentes, memória e checkpoints | PARCIAL | PARCIAL | SIM | PARCIAL |
| A05 | Maus-Orca: visibilidade e comunicação | PARCIAL | PARCIAL | SIM | PARCIAL |
| A06 | Notas de voz como instruções | NÃO | NÃO | PARCIAL | NÃO |
| A07 | Paralelismo e topologias multiagente | PARCIAL | PARCIAL | SIM | PARCIAL |
| A08 | Bitter Lesson / simplificação do harness | PARCIAL | PARCIAL | SIM | PARCIAL |
| A09 | Benchmark de modelos, custos e ferramentas | SIM | SIM | SIM | SIM |
| A10 | Prompt injection e segurança | SIM | SIM | SIM | SIM |
| A11 | Cloud versus infraestrutura local | SIM | SIM | SIM | SIM |
| A12 | Discovery, PRD, SPEC, TDD, RFC e ADR | SIM | SIM | SIM | SIM |
| A13 | Teoria das restrições e fluxo de valor | SIM | SIM | SIM | SIM |
| A14 | Product Engineering e capacitação | PARCIAL | PARCIAL | SIM | PARCIAL |
| B01 | Workflow cinematográfico integrado | SIM | PARCIAL | NÃO | NÃO |
| B02 | Moodboards, referências, direção de arte | SIM | SIM | NÃO | NÃO |
| B03 | Fichas de personagens e consistência | SIM | PARCIAL | NÃO | NÃO |
| B04 | Imagem Hero e composição modular | SIM | SIM | NÃO | NÃO |
| B05 | Multishot com assets | SIM | PARCIAL | NÃO | NÃO |
| B06 | Pré-visualização e câmera Blender | SIM | PARCIAL | NÃO | NÃO |
| B07 | Acting, expressão, diálogo e lip sync | SIM | PARCIAL | NÃO | NÃO |
| B08 | Transferência de movimento e novos ângulos | SIM | PARCIAL | NÃO | NÃO |
| B09 | Depth map, chroma key e composição | PARCIAL | PARCIAL | NÃO | NÃO |
| B10 | Start/end frame e continuidade | SIM | PARCIAL | NÃO | NÃO |
| B11 | Pós-produção, locução, trilha, SFX, cor | SIM | SIM | NÃO | NÃO |
| B12 | Vetorização, upscale e efeitos | PARCIAL | PARCIAL | NÃO | NÃO |
| B13 | Prompts cinematográficos e prévias | SIM | SIM | NÃO | NÃO |
| B14 | Narrativa, conflito, ritmo e resolução | SIM | SIM | NÃO | NÃO |
| B15 | Ativadores faceless longos | PARCIAL | NÃO | NÃO | NÃO |
| B16 | Minisséries, temporadas e retenção | SIM | PARCIAL | NÃO | NÃO |
| B17 | Ranking Top 50 anime com músicas de terceiros | NÃO | NÃO | NÃO | NÃO |
| C01 | Briefing, identidade visual e marca | PARCIAL | SIM | PARCIAL | NÃO |
| C02 | Fotografia comercial e Product Sheets | PARCIAL | SIM | NÃO | NÃO |
| C03 | Avatares/UGC sintético e clones | PARCIAL | PARCIAL | NÃO | NÃO |
| C04 | Prospecção e modelo de estúdio criativo | PARCIAL | PARCIAL | PARCIAL | NÃO |
| C05 | SHEIN | NÃO | INCONCLUSIVO | NÃO | NÃO |
| C06 | Ferramentas generativas via navegador/CLI/MCP | PARCIAL | PARCIAL | PARCIAL | NÃO |
| C07 | Produtos visíveis para agentes de compra | NÃO | SIM | NÃO | NÃO |
| C08 | Pacote empresarial de agentes para PMEs | NÃO | PARCIAL | PARCIAL | NÃO |
| C09 | Jogos educativos/simulações corporativas | NÃO | NÃO | NÃO | NÃO |
| C10 | Previsão de demanda/análise de dados | PARCIAL | SIM | NÃO | PARCIAL |
| C11 | IA e problemas matemáticos complexos | NÃO | NÃO | NÃO | NÃO |

## 5. Justificativa, redundância, condição e evidência por ideia

### A01 — Código por IA com revisão e testes

Método transversal de engenharia: Biblr/ICS testam pipelines; AVP normatiza; PIA verifica evidências. Já há CI/PR/checkpoints; não medir sucesso por volume de código. Manter revisão humana e testes específicos; nenhuma troca de ferramenta.

**Fontes:** F1,F2; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A02 — Validação independente de dados/código/resultados

Biblr verifica fontes/mídia; ICS reconcilia métricas e dados; AVP separa execução, verificação e aprovação; PIA fiscaliza. Alto valor e alta sobreposição com o mandato; evitar autoavaliação como evidência única. Relato de pipeline é anedótico.

**Fontes:** F5,F2; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A03 — Maestro de agentes especializados

AVC já é o coordenador; Biblr/ICS mantêm supervisores e workflows locais sob escopo; PIA não executa. Hub Vivo/Google é sinal de mercado, não autorização para outro coordenador ou SaaS. Runtime externo AVP não conectado.

**Fontes:** F1,F6; E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A04 — Agentes persistentes, memória e checkpoints

AVP coordena continuidade; Biblr/ICS já têm handoff/GitHub/estado; PIA conserva trilha de auditoria sem executar. Persistência só com envelope, expiração, parada e limites; não criar memória/DB paralelo.

**Fontes:** F1; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A05 — Maus-Orca: visibilidade e comunicação

README upstream descreve estados, perguntas e respostas via Orca CLI, desk local/SSH e webhooks opcionais (Node 20+, licença declarada MIT). AVP é destino lógico; Biblr/ICS beneficiam-se da visibilidade subordinada; PIA pode observar evidência read-only. Dependência de Orca, compatibilidade dos bots, autenticação, segurança e operação real não testadas; não instalar ou assumir integração.

**Fontes:** F3; E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A06 — Notas de voz como instruções

Conveniência de captura para Founder/AVP, não capacidade audiovisual de produto, cobrança ou auditoria. Transcrição, privacidade e confirmação das ordens ainda incertas; benefício baixo frente ao foco atual.

**Fontes:** F1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A07 — Paralelismo e topologias multiagente

AVP já documenta delegação escopada; Biblr/ICS podem ter subtarefas independentes da mesma entrega; PIA apenas revisões read-only proporcionais. Evitar concorrência sobre artefatos/recursos, duplicação e custos. WIP=1 não é revogado.

**Fontes:** F1,F6; E3. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A08 — Bitter Lesson / simplificação do harness

AVP pode avaliar menor scaffolding, Biblr/ICS/Pia simplificar dentro dos respectivos contratos. Preservar autorização determinística, validação, logs, orçamento, gates e rollback; rejeitar regra absoluta de zero skills/prompts/limites. Medir qualidade e retrabalho.

**Fontes:** F1,F8; E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A09 — Benchmark de modelos, custos e ferramentas

Biblr compara mídia/pesquisa, ICS precisão/qualidade comercial, AVP mede custo, cotas, tempo e revisão, PIA audita critérios e resultados. Reusar avaliações existentes e corpus representativo. Ranking informal Tier A/B/C, preços e promessas não comprovados; R$0 incremental.

**Fontes:** F1,F8; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A10 — Prompt injection e segurança

Agentes processam materiais externos; preservar fronteiras de confiança e privilégios mínimos. Biblr/ICS controlam dados/ações; AVP política independente; PIA verifica. OWASP corrobora controle fora do modelo; não implantar outra camada sem lacuna demonstrada.

**Fontes:** F1,F10; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A11 — Cloud versus infraestrutura local

Critério de arquitetura, não migração universal: Biblr mídia local-first e pesquisa governada; ICS navegador/cloud pretendido com R$0; AVP base local; PIA base local, produção indefinida. Modelo de responsabilidade compartilhada depende do serviço; backups, IAM, recuperação e manutenção devem ser avaliados. Não mudar hospedagem.

**Fontes:** F5,F10; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A12 — Discovery, PRD, SPEC, TDD, RFC e ADR

TLC distingue problema, contrato, design e decisão; todos já usam documentos, ADRs e critérios. Consolidar contexto proporcional, evitar duplicação burocrática. PIA avalia critérios, não define a arquitetura dos demais.

**Fontes:** F2; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A13 — Teoria das restrições e fluxo de valor

Biblr M2-01B bloqueado por homologação de sinais; ICS validação comercial; AVP WIP=1; PIA fundação/auditoria pendentes. Produzir mais código não destrava automaticamente esses gargalos; manter uma entrega principal e medir aceite real.

**Fontes:** F2,F6; E1,E2,E3,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### A14 — Product Engineering e capacitação

AVP aproveita disciplina multidisciplinar de negócio/engenharia/qualidade; Biblr/ICS aplicam método ao produto, PIA avalia resultados sob mandato. Curso voltado também a equipes maiores; não replicar estrutura nem curso como feature.

**Fontes:** F2; E3. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B01 — Workflow cinematográfico integrado

Biblr transforma prova ilustrada em curta original; catálogo Motion já prevê roteiro, arte, direção, mídia, áudio e QA. ICS pode consumir capacidade audiovisual futuramente, sem replicar pipeline. Referência de processo, não integração comprovada.

**Fontes:** F4; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B02 — Moodboards, referências, direção de arte

Biblr Visual Bible e direção cinematográfica; ICS criativos coerentes com marca/produto. Referências autorizadas, proveniência, sem copiar obras; lacuna é execução/qualidade perceptiva, não novo cadastro.

**Fontes:** F4 aulas 5–18, 41, 86; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B03 — Fichas de personagens e consistência

Biblr precisa preservar rosto, proporções, figurino e escala entre planos; ICS apenas ativos originais/consentidos quando úteis a criativos. Bíblia Visual/asset registry existem; não garantem consistência real. Avaliar imagens autorizadas e inspeção de continuidade.

**Fontes:** F4 aulas 5, 29–35, 49, 71; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B04 — Imagem Hero e composição modular

Biblr separa cenário, personagem, props, luz e referência-base; ICS preserva produto em contexto. Reusar IDs/hash/proveniência e storyboard; imagem aprovada antes de animar, sem garantia de fidelidade do provedor.

**Fontes:** F4 aulas 3, 21, 22; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B05 — Multishot com assets

Biblr potencial para planos conectados e geografia/identidade estáveis; ICS só via pacote comercial/consumo eventual. Capacidade promocional de muitas referências não validada; comparar duração, erros, qualidade, direitos e custo sem prender ao Seedance.

**Fontes:** F4 aulas 24, 47, 71, 73; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B06 — Pré-visualização e câmera Blender

HumanBlenderCamera separa trajetória espacial, aparência e atuação. Biblr já lista Blender candidato; blocagem, revisão de movimento, aprovação pré-render e versão reaproveitam storyboard/engine registry. ICS eventualmente apresenta produto com mídia do Biblr; sem stack própria. Arquivo interno descreve método, não instalação, rig, execução, licença ou integração comprovada.

**Fontes:** F4 aulas 23, 61 e pacote HumanBlenderCamera; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B07 — Acting, expressão, diálogo e lip sync

Biblr core do MVP2: gestos, ação, emoção, turnos, voz, sincronismo e avaliação perceptiva; ICS apenas onde criativo autorizado exige. Rhubarb/voz/áudio são candidatos/contratos existentes, não prova de atuação. Respeitar fontes; ficção claramente rotulada e direitos.

**Fontes:** F4 aulas 48, 51, 56; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B08 — Transferência de movimento e novos ângulos

Biblr pode usar referência autorizada para naturalidade, ação e perspectiva; ICS apenas criativos fiéis à oferta. Avaliar identidade, perspectiva, retemporização e licença; nenhum modelo Kling/Genjutsu adotado.

**Fontes:** F4 aulas 47, 62, 64, 69; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B09 — Depth map, chroma key e composição

Técnicas opcionais de profundidade, integração e iluminação; Biblr só se lacuna do piloto, ICS só se valor comercial. VidGuy/FAL são HTML salvos, não workflows completos. Sem nova dependência; precisão temporal, termos e hardware não testados.

**Fontes:** F4 aulas 59, 68, 70, 72; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B10 — Start/end frame e continuidade

Biblr vincula estado final/inicial, posição, props e ação; ICS somente quando a sequência demonstra produto corretamente. Reusar Visual Bible/contrato cinematográfico, testar frames e transições efetivos, não presumir perfeição.

**Fontes:** F4 aulas 52, 57, 71; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B11 — Pós-produção, locução, trilha, SFX, cor

Biblr FFmpeg/voz e áudio pós-produção especificada; ICS voz/conteúdo governados. Valor em inteligibilidade, sync, cor e direitos. Muitas aulas só títulos; não adotar editor externo ou trilha sem licença; preservar renderer.

**Fontes:** F4 aulas 74–84, 89; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B12 — Vetorização, upscale e efeitos

Técnicas opcionais de linguagem/peças, não requisitos universais. Recraft/Magnific e outros são referências; aproveitar só lacuna específica e evitar editor completo, planos pagos e efeitos arbitrários.

**Fontes:** F4 aulas 4, 6, 15, 43, 65–67; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B13 — Prompts cinematográficos e prévias

Biblr estrutura intenção, enquadramento, ação, luz, tempo, áudio e assets; ICS brief/claims/identidade. Aprovar base/rascunho, versionar e reusar antes da versão final; economia incerta e condições de fornecedor não verificadas.

**Fontes:** F4 aulas 22, 24, 40, 47, 71; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B14 — Narrativa, conflito, ritmo e resolução

Biblr usa estrutura proporcional ao formato e veracidade; ICS adapta a problema-benefício-demonstração/CTA honesto. Não inventar conflito, citação, experiência nem usar isca; métricas de retenção não garantidas; reusar avaliação editorial/content engine.

**Fontes:** F4 aulas 25, 26, 85; F7; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B15 — Ativadores faceless longos

Biblr pode abstrair estrutura parametrizada, versão revisão/TTS e arcos, não escolher vingança/crime/drama por RPM prometido. Longform de 40–100 min não cabe na prova 10–20 s/curta 60–120 s; nenhum tema definido. Direitos do pacote não assumidos.

**Fontes:** F7; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B16 — Minisséries, temporadas e retenção

Biblr experimenta formato após demanda/produção/feedback; ICS eventualmente séries curtas com mensuração comercial. Contrato editorial opportunity/experiment já existe; sem afirmar impacto causal, retenção, público ou monetização. Não iniciar série agora.

**Fontes:** F7; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### B17 — Ranking Top 50 anime com músicas de terceiros

Formato original da proposta (foto e música reaproveitadas) não diferencia motor, pode ter direitos incertos e monetização restrita. Rejeitar; análise original licenciada seria nova hipótese editorial, sujeita a demanda e direitos.

**Fontes:** F8,F10; E1. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C01 — Briefing, identidade visual e marca

ICS aplica coerência a perfil/produto/peças após nicho aprovado; Biblr linguagem editorial; AVP governa marcas independentes, não cria cada peça. Não virar agência/design suite; mocks/vetores com direitos.

**Fontes:** F4 aulas 11–18,28; E1,E2,E3. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C02 — Fotografia comercial e Product Sheets

ICS Content Engine pode usar referências fiéis de SKU; Biblr futura prestação de capacidade audiovisual apenas se autorizada. Kive HTML é referência de produto, não integração. Proibir aparência/atributos comerciais enganosos, registrar origem e aprovar ativos.

**Fontes:** F4 aulas 22,28, Kive.ai; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C03 — Avatares/UGC sintético e clones

Biblr personagens fictícios consistentes; ICS criativo transparente com voz/imagem autorizadas. Rejeitar clonagem sem consentimento, testemunho inventado e publicidade enganosa; sem ferramenta nova.

**Fontes:** F4 aulas 29–35,54,58,63; E1,E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C04 — Prospecção e modelo de estúdio criativo

Biblr eventual serviço audiovisual e ICS aprendizado de oferta; AVP estuda hipótese econômica, não opera. PDF Human descreve discovery/criação/refino e prospecção personalizada. B2B externo é oportunidade independente/futura; sem outreach ou mudança de modelo de negócio.

**Fontes:** F9; E1,E2,E3. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C05 — SHEIN

Apenas nome da loja; modelo afiliado/loja/pesquisa não esclarecido. ICS precisa hipótese específica, termos, elegibilidade, comissão e dados; não promover por associação nominal.

**Fontes:** F8; E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C06 — Ferramentas generativas via navegador/CLI/MCP

Biblr/ICS podem avaliar adaptadores legítimos e automação repetitiva se necessários; AVP já documenta extensões com trust boundary. Flow/Higgsfield/Magnific e similares: gratuidade, créditos, permissão, estabilidade e custo não comprovados. Não burlar cotas, não ativar, nem conectar PIA congelado.

**Fontes:** F4 aulas 19–24; F8; E1,E2,E3. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C07 — Produtos visíveis para agentes de compra

ICS eventual evolução de dados estruturados, ofertas e proveniência para descoberta por agentes; Product/Market Intelligence já existe. Notícia Adobe específica não confirmada; hipótese futura, não requisito do Affiliate Pilot nem evidência de receita.

**Fontes:** F6; E2. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C08 — Pacote empresarial de agentes para PMEs

ICS/AVP aprendem posicionamento e competição. Ferramentas da Vivo/Google noticiadas; diferenciação por valor de fluxo, não quantidade de agentes. SaaS genérico constitui oportunidade independente e outro modelo econômico; não transformar AVP em produto SaaS.

**Fontes:** F6; E2,E3. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C09 — Jogos educativos/simulações corporativas

Onboarding supply chain e pesquisa operacional são hipótese de serious games, outro domínio, custos e competências. OUTRA OPORTUNIDADE, sem quinto projeto ou implementação.

**Fontes:** F8. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C10 — Previsão de demanda/análise de dados

ICS já tem Data Intelligence Pilot/Market Intelligence; avaliar dados, baseline, validade e erro antes de prever. Biblr pode abstrair métodos para tendência editorial sem confundir demanda com estoque; PIA audita evidências sem executar modelo. Relato de pipeline não prova resultado.

**Fontes:** F5; E1,E2,E4. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

### C11 — IA e problemas matemáticos complexos

Pesquisa científica a acompanhar; alegação de Problema do Milênio não verificada, link de vídeo indisponível. Sem fit funcional e sem evidência suficiente para confirmar a alegação; não usar como benchmark ou funcionalidade.

**Fontes:** F8. **Viabilidade operacional nova:** NOT_RUN; indicação estratégica não é comprovação de implementação.

## 6. Não aproveitar / oportunidades independentes

Rejeitar B17 no formato foto+música de propriedade intelectual de terceiros, C09 como feature dos quatro projetos, C11 como feature ou prova científica; C05 é inconclusivo. Rejeitar também a interpretação de A03 como outro coordenador institucional, PIA executor, A08 como remoção de gates, A11 como migração indiscriminada, A09 como decisão baseada em tier informal, C03 como clone/testemunho sem autorização, C06 como contorno de cotas ou termos, B15 como escolha automática por RPM sem evidências e ICS como editor completo. Registrar C09 (jogos educacionais) como OUTRA OPORTUNIDADE; C04 (serviço audiovisual B2B) e C08 (pacote/orquestração de agentes para PMEs) como hipóteses futuras independentes, não novas ventures aprovadas.

## 7. Prioridade de investigação (não é backlog)

| Prioridade | Ids | Destino / razão | Disposição |
|---|---|---|---|
| Alta | B03–B07, B10 | Biblr: identidade, Hero, multishot, câmera/acting/sync, continuidade; requisitos conceituais do curto cinematográfico | Referência diretamente alinhada a M2-02/M2-03, somente após gates atuais; M2-01 não é substituído |
| Alta | A02,A13 | AVP/PIA: validação independente e foco no gargalo já previsto | Reusar método, não destravar PIA |
| Moderada | A05,A09 | AVP: visibilidade Maus-Orca e benchmark objetivo | Capturar, não instalar ou substituir AVC |
| Moderada | B02,B13,B14,B16 | Biblr: direção narrativa e experimentação, reaproveitar contratos existentes | Ajustar proporcionalmente ao piloto, longform/séries somente depois |
| Moderada | C01,C02,C07,C10 | ICS: identidade, criativos, dados para agentes, análise de demanda | Capturar até retomada autorizada; preservar Affiliate Pilot |
| Futura | B08,B09,B11,B12,B15,C06 | Biblr/ICS: alternativas técnicas/formatos, áudio, composição e integrações | Avaliar somente necessidade e compatibilidade, orçamento R$0 |
| Futura | C04,C08,C09 | Oportunidades independentes | Observar, sem novo projeto |
| Não priorizar | A06,C05,C11,B17 | Conveniência, lacuna de dados ou fora do escopo | A06 baixa prioridade; C05 inconclusivo; C11/B17 rejeitar conforme proposto |

Outros itens A01,A03,A04,A07,A08,A10,A11,A12,A14,B01,C03 são critérios de método/arquitetura já previstos ou condicionais: preservar padrão existente; investigar lacuna específica, não ampliar runtime. Biblr é maior beneficiário imediato em seu *escopo planejado*, não substituição do desbloqueio atual. ICS possui alto potencial futuro, não segunda entrega ativa.

## 8. Handoff institucional

Autorização do Founder 20/12: criar duas PRs documentais (AVP visão integral e Biblr checkpoint com recorte MVP2); sem merge automático ou implementação. A outra PR terá referência de retorno no corpo desta PR, e o checkpoint Biblr apontará para este registro. Registrar apenas conhecimento sanitizado que preserve fontes, hipóteses, redundâncias e rejeições. Nenhum arquivo de execução, decisão de escopo, política, YAML/WIP ou backlog deve ser alterado. A auditoria futura deve reler o estado canônico, confirmar no HEAD e classificar cada item como reutilizar/complementar/adiar/rejeitar, com PR/arquivo/linhas, evidência de necessidade, custo, direitos, segurança, manutenção e critérios de aceite. Não supor que uma PR aberta está na main.

**Única próxima ação operacional existente:** completar M2-01B/M2-01C do Biblr usando evidência real/autorizada de Trends (ou fonte admissível com cobertura de mercado), sem divulgação/custo; somente depois avaliar M2-02. A presente captura e a revisão documental não liberam gates. Testes runtime e CI específico desta captura: NOT_RUN na preparação; verificar o SHA exato na PR (CI não equivale a homologação).
