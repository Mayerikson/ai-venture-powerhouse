# MODO ALTERNATIVO — AUDITORIA COMPLETA USANDO SOMENTE GPT / CHATGPT

**Usar junto com:** [PROMPT MESTRE V3.1](PROMPT-MESTRE-V3.1-CONSOLIDADO.md) e [Prompt Operacional GPT](PROMPT-OPERACIONAL-GPT-AUDITORIA-E-REVISAO.md).  
**Quando usar:** Codex indisponível, sem créditos, sem acesso local ou quando o Founder preferir conduzir toda a auditoria no ChatGPT.  
**Resultado esperado:** os mesmos seis entregáveis; com limitações de execução explicitamente registradas.

---

## 1. O QUE MUDA SEM CODEX

A metodologia, os critérios, a ordem dos quatro projetos, os controles de segurança, as regras do AVP e os seis entregáveis **não mudam**.

O que muda é a fonte de evidência:

- Com Codex: inspeção local mais profunda, leitura de repositório, análise de arquivos e execução controlada de comandos/testes, conforme permissões e sandbox.
- Somente GPT: leitura pelo conector GitHub, documentos fornecidos, arquivos enviados e resultados de CI já existentes. O GPT pode analisar código e arquitetura que consiga ler, mas não deve alegar que executou comandos locais, testes, benchmarks ou stress tests sem ferramenta e resultado verificável.

O modo GPT-only não é uma auditoria inferior por definição; é uma auditoria com fronteiras de evidência diferentes. As limitações devem aparecer no relatório.

## 2. ORDEM DE TRABALHO

### Passo 0 — Preparar o ambiente

1. Abra um Projeto do ChatGPT para o portfólio, se desejar manter os documentos de referência juntos.
2. Disponibilize o Prompt Mestre V3.1 e este protocolo como arquivos de referência.
3. Conecte o GitHub, se disponível, autorizando somente os quatro repositórios necessários.
4. Confirme o acesso a:
   - Mayerikson/ai-venture-powerhouse;
   - Mayerikson/Biblr;
   - Mayerikson/intelligence-commerce-studio;
   - Mayerikson/Portfolio-Intelligence-Agent.
5. Se o conector não estiver disponível, use snapshots/ZIPs dos repositórios e relatórios de CI. Não envie arquivos .env, chaves, tokens, credenciais, dados pessoais ou bancos reais.

### Passo 1 — Preflight do AVP

Cole o seguinte:

> Leia integralmente o Prompt Mestre V3.1 e o Modo GPT-only. Consulte primeiro o AVP. Identifique o estado canônico de WIP, entrega ativa, prioridades, aprovações, políticas, documentação e iniciativas já provisionadas. Informe branch, SHA e data de cada fonte. Liste o que você consegue e não consegue acessar: arquivos, histórico, Issues, PRs, Actions, logs, artefatos e código. Não altere nada. Não presuma que a documentação está atualizada. Ao terminar, apresente o preflight e pare para revisão.

### Passo 2 — Auditoria individual

Execute uma conversa ou etapa separada para cada projeto, sempre usando o mesmo Prompt Mestre e a mesma ficha. Use esta ordem:

1. AVP — governança e control plane.
2. BIBLR — produto, pipeline audiovisual, engenharia, segurança e operação.
3. ICS — problema comercial, produto, integrações, engenharia, segurança e operação.
4. PIA — inteligência, dados, governança, engenharia, segurança e operação.

Prompt de cada projeto:

> Execute a auditoria individual do projeto [NOME] no repositório [OWNER/REPO]. Siga o Prompt Mestre V3.1. Antes de concluir, confirme o SHA analisado e as fontes realmente acessadas. Separe FATO, INFERÊNCIA, HIPÓTESE e NÃO VERIFICADO. Para cada achado, cite caminho, linhas, commit, PR/Issue ou evidência concreta. Não declare teste, benchmark ou stress test executado se apenas leu o código ou a documentação. Classifique execução ausente como NOT RUN. Entregue o relatório individual completo, liste o que já existe e não deve ser recriado e pare para revisão. Somente leitura.

### Passo 3 — Reunir os quatro relatórios

Mantenha os quatro relatórios com seus SHAs e datas. Não misture achados de um projeto com outro. Se o GPT não conseguiu acessar uma fonte, preserve a lacuna em vez de inferir o conteúdo.

### Passo 4 — Revisão comparativa

Depois dos quatro relatórios, cole:

> Com base exclusivamente nos quatro relatórios individuais e nas evidências citadas, produza o Portfolio Comparative Assessment do Prompt Mestre V3.1. Use os mesmos critérios para AVP, BIBLR, ICS e PIA. Separe maturidade técnica, operacional e comercial. Não favoreça volume de código ou commits. Não invente dados de mercado, entrevistas, receita, probabilidades ou resultados de teste. Identifique dependências, riscos transversais, arquiteturas reutilizáveis e soluções que não devem ser compartilhadas. Marque toda conclusão sem evidência como INFERÊNCIA ou NÃO VERIFICADO.

### Passo 5 — Plano mestre

Cole:

> Produza o Master Action Plan dos quatro projetos. Para cada recomendação, informe problema, evidência, valor esperado, prioridade, esforço, custo, risco, dependências, critério de aceite e decisão exigida do Founder. Separe correções necessárias para a entrega ativa, melhorias que podem ser incorporadas sem ampliar escopo e ideias para o futuro. Não abra Issues, PRs, branches, não implemente e não altere a prioridade do AVP. Respeite WIP e pare para aprovação.

## 3. COMO OBTER EVIDÊNCIAS QUE GPT NÃO CONSEGUE PRODUZIR SOZINHO

Quando uma conclusão depender de execução local, o GPT deve gerar um pedido de evidência preciso, contendo:
- comando exato;
- diretório de execução;
- pré-requisitos;
- risco do comando;
- arquivos de saída esperados;
- como identificar PASS/FAIL;
- como preservar o log e o SHA.

O Founder executa o comando no ambiente local e envia o resultado. O GPT analisa o resultado, vincula-o ao SHA e atualiza a classificação.

Exemplos de evidências que podem exigir execução local:
- testes que não rodam no ambiente do conector;
- testes de integração com banco ou serviço;
- validação nativa Windows;
- benchmarks de latência, custo e qualidade;
- testes de concorrência e carga;
- backup e restore;
- demonstração E2E;
- comportamento em produção.

Não solicite segredos. Use fixtures sintéticas, ambiente local isolado e dados autorizados.

## 4. MATRIZ DE CAPACIDADE NO MODO GPT-ONLY

| Atividade | GPT com GitHub/arquivos | Limite |
|---|---|---|
| Ler código e documentação | Sim, se o conteúdo estiver acessível | Arquivos inacessíveis ficam NÃO VERIFICADOS |
| Inspecionar commits, PRs e Issues | Sim, se o conector expuser esses dados | Não presume acesso total ao histórico |
| Revisar arquitetura e contratos | Sim, com evidência disponível | Inferência estática não comprova execução |
| Revisar segurança estática | Parcialmente | Não substitui scanner, pentest ou validação dinâmica |
| Ler CI e logs existentes | Sim, se disponíveis | Não executa novamente o workflow |
| Executar testes locais | Não, salvo ferramenta de execução autorizada e efetivamente disponível | Sem execução, status NOT RUN |
| Stress/load test | Não presumir | Exige ambiente, limites e autorização |
| Benchmark de modelos | Analisa resultados existentes | Não inventar medição nem custo |
| Entrevistar clientes | Não automaticamente | Pode preparar roteiro; entrevista real exige participantes |
| Avaliar viabilidade | Sim, com dados e premissas | Conclusões de mercado sem evidência são hipóteses |
| Criar/alterar arquivos no GitHub | Não nesta fase | Somente após aprovação específica |

## 5. REGRA PARA NÃO CONFUNDIR LIMITAÇÃO COM DEFEITO

Use:
- **NOT RUN:** o teste não foi executado.
- **NOT ACCESSIBLE:** a fonte ou ambiente não estava acessível.
- **NOT VERIFIED:** não há evidência suficiente.
- **PASS:** resultado positivo observado e rastreável.
- **FAIL:** falha observada e reproduzível.
- **PARTIAL:** parte do critério foi atendida.
- **BLOCKED:** dependência impede a validação.

Não rebaixe automaticamente a qualidade do projeto porque o GPT não teve acesso ao ambiente de execução. Registre a lacuna e peça a evidência necessária.

## 6. REGISTRO E GOVERNANÇA

Os seis entregáveis finais são os mesmos:
1. Auditoria AVP.
2. Auditoria BIBLR.
3. Auditoria ICS.
4. Auditoria PIA.
5. Portfolio Comparative Assessment.
6. Master Action Plan.

O AVP é o destino institucional dos relatórios e das decisões, mas a gravação deve respeitar a política e a aprovação aplicável. Os relatórios técnicos específicos podem manter evidências detalhadas nos repositórios de origem, com referências no AVP.

O modo GPT-only não autoriza:
- alterar código;
- criar branch, commit, Issue ou PR;
- fazer merge;
- alterar prioridades;
- ativar serviços pagos;
- publicar ou executar ações externas;
- contornar o AVP.

## 7. PROMPT DE RETOMADA GPT-ONLY

> Continue a auditoria do portfólio exclusivamente com GPT/ChatGPT. Leia o Prompt Mestre V3.1 e este protocolo. Consulte primeiro o estado canônico do AVP e identifique a entrega ativa e o WIP. Informe quais fontes e ferramentas estão realmente disponíveis. Execute somente a etapa solicitada, em modo de leitura. Se não puder executar testes, benchmarks ou stress tests, marque NOT RUN e forneça comandos/evidências necessários para validação posterior. Preserve os seis entregáveis e a mesma régua de avaliação. Não altere repositórios, prioridades, Issues, PRs ou arquivos sem autorização explícita do Founder.

---

**Regra final:** Codex é um acelerador de investigação técnica, não uma dependência obrigatória da metodologia. Se não houver Codex, GPT conduz a auditoria com evidência disponível e registra claramente as validações que dependem de execução local.
