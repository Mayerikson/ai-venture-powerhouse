# Portfolio Innovation Review 2027 — Seventh Batch

**ID:** AVP-INNOVATION-2026-12-18-B07. **Data:** 2026-12-18 (BRT). **Estado:** CAPTURED. **Classificação:** CAPTURE-ONLY; PR documental expressamente solicitada pelo Founder. **WIP:** ICS-AFFILIATE-001 / ACTIVE, WIP=1. Consolidação de 20 unidades de avaliação e oito Common Ideas (AVP-29 a AVP-36). Não constitui autorização de implementação, promoção, compra, assinatura, instalação, alteração de roadmap, merge, publicação ou agendamento de auditoria. Prioridades abaixo são consultivas.

## 1. Contexto, evidências e limites

Continuidade de [Fifth Batch](PORTFOLIO-INNOVATION-REVIEW-2027-FIFTH-BATCH.md), [Sixth Batch](PORTFOLIO-INNOVATION-REVIEW-2027-SIXTH-BATCH.md) e [PR #30](https://github.com/Mayerikson/ai-venture-powerhouse/pull/30), integrada à main. O lote recebeu transcrições de conversas de 16–17/12, repetidas em partes, quatro imagens de referências operacionais, links e nomes de ferramentas. Deduplicar menções, sem eliminar hipóteses ou rejeições. Não republicar telefones, nomes de contas, credenciais, links privados de sessão nem imagens de terceiros; registrar seu conteúdo conceitual. As quatro imagens não demonstram sistemas ou métricas dos quatro projetos. Não identificar OmniRoute como origem do painel sem confirmação. Nenhum software externo foi instalado/testado, benchmark executado ou mercado validado. Artefato privado Claude e URLs blob do WhatsApp não puderam ser inspecionados; não inferir conteúdo. Informações de assinaturas, cotas, créditos, versões de modelos e retenção citadas em chat são relatos, não titularidade ou disponibilidade confirmada para o Founder.

Baselines consultadas na análise, não auditoria de execução:

| Projeto | SHA | Evidência |
|---|---|---|
| BIBLR | [19b4ef4](https://github.com/Mayerikson/Biblr/commit/19b4ef4d7307ce6c906b99f9a522d2453ee33949) | [router multimodal](https://github.com/Mayerikson/Biblr/blob/19b4ef4d7307ce6c906b99f9a522d2453ee33949/video-biblico-pipeline/vbp/multimodal/router.py) aplica política, autorização e privacidade; decisão/metadados, não dispatch ou reserva real de tokens. README/MVP: primeiro episódio completo e verticais, sem abrir frente paralela. |
| ICS | [d796e55](https://github.com/Mayerikson/intelligence-commerce-studio/commit/d796e5502a20195e22555f3babdf0904168c8e67) | [free-tier](https://github.com/Mayerikson/intelligence-commerce-studio/blob/d796e5502a20195e22555f3babdf0904168c8e67/src/affiliate_automation/llm/free_tier.py): provedor verificado, modelo :free, limites diários e reserva padrão 20%, sem fallback pago, estado desconhecido/obsoleto inelegível. [Content Engine](https://github.com/Mayerikson/intelligence-commerce-studio/blob/d796e5502a20195e22555f3babdf0904168c8e67/src/affiliate_automation/content_engine.py) determinístico, evidências e disclosure, não publicação. Cotas externas e prontidão cloud não verificadas. |
| AVP | [27041d7](https://github.com/Mayerikson/ai-venture-powerhouse/commit/27041d7a3acd2d91919fbc94ddec6f40b80428c6) | [policy.py](https://github.com/Mayerikson/ai-venture-powerhouse/blob/27041d7a3acd2d91919fbc94ddec6f40b80428c6/runtime/src/avc/policy.py) restringe autoautorização, automodificação, escalonamento, segredos, ações de alto risco e escrita real; não comprova executor operacional. [Agent Engineering Reference](../engineering/AGENT-ENGINEERING-REFERENCE.md) candidatos, sem adoção. [Estado canônico](../portfolio/active-delivery.yml) permanece ICS-AFFILIATE-001 ACTIVE. |
| PIA | [6100d01](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/commit/6100d0197c173f88d5abf1a23daedfaeef5ff42c) | [Opportunity & Learning](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/blob/6100d0197c173f88d5abf1a23daedfaeef5ff42c/docs/knowledge/OPPORTUNITY-LEARNING-SPEC.md): padrões abstratos sanitizados, proveniência, validação contextual, bloquear risco de reidentificação incerto, revisão humana, sem promoção automática. S0–S2 main; PostgreSQL real e operação completa não verificadas. |

## 2. Matriz de compatibilidade e justificativas

SIM = alinhamento estratégico justificável, não implementação comprovada; PARCIALMENTE = condições/adaptação; NÃO = não incorporar como capacidade. Oportunidade independente é registrada à parte. Estado CAPTURED inclusive para rejeitadas. PIA apoia análise, não opera infraestrutura ou produção de conteúdo. AVP governa, não duplica produto dos ventures.

| ID | Ideia | BIBLR | ICS | AVP | PIA |
|---|---|---|---|---|---|
| S01 | Squads híbridas humano + IA | SIM | SIM | SIM | SIM |
| S02 | Escalonamento inteligente de modelos | SIM | SIM | SIM | SIM |
| S03 | Generator–Critic | SIM | SIM | SIM | SIM |
| S04 | Modelos especializados e classificadores | SIM | SIM | SIM | SIM |
| S05 | Hooks e ferramentas determinísticas | SIM | SIM | SIM | SIM |
| S06 | Central de custos e cotas de IA | SIM | SIM | SIM | PARCIALMENTE |
| S07 | OmniRoute | PARCIALMENTE | PARCIALMENTE | PARCIALMENTE | PARCIALMENTE |
| S08 | Cérebro e grafo compartilhados | PARCIALMENTE | PARCIALMENTE | SIM | SIM |
| S09 | Code review e CodeQL | SIM | SIM | SIM | SIM |
| S10 | Painel de qualidade operacional | PARCIALMENTE | PARCIALMENTE | SIM | SIM |
| S11 | Anonimização de dados | SIM | SIM | SIM | SIM |
| S12 | Open Source First + Benchmark | SIM | SIM | SIM | SIM |
| S13 | OpenClaw e Hermes Agent | PARCIALMENTE | PARCIALMENTE | PARCIALMENTE | PARCIALMENTE |
| S14 | Catálogo e benchmark TTS | SIM | SIM | PARCIALMENTE | NÃO |
| S15 | Novas tecnologias audiovisuais | SIM | PARCIALMENTE | NÃO | NÃO |
| S16 | Meta API e Trial Reels | PARCIALMENTE | PARCIALMENTE | NÃO | NÃO |
| S17 | Disparos automatizados em massa | NÃO | NÃO | NÃO | NÃO |
| S18 | Experiência interativa sobre privacidade | PARCIALMENTE | NÃO | PARCIALMENTE | PARCIALMENTE |
| S19 | Chatbot pessoal/familiar | NÃO | NÃO | NÃO | NÃO |
| S20 | Assinaturas e ferramentas de desenvolvimento | PARCIALMENTE | PARCIALMENTE | PARCIALMENTE | PARCIALMENTE |

### Justificativas individuais e conciliação com registros anteriores

- **S01 — Squads híbridas:** combinar supervisão humana e agentes. Biblr: validação editorial/direitos; ICS: aprovação de oferta e publicação; AVP: autoridade e controle; PIA: recomendar sem decidir. Artigo Maitha já descreve supervisão/liderança humana, portanto não presumir divergência com comentário recebido. Concilia I09, AVP-12/22 e Focus Lock. Automação de baixo risco não autoriza alta autonomia de ações críticas. Viabilidade depende de permissões, gates, auditoria e segurança.
- **S02 — Escalonamento:** Biblr roteia mídia; ICS já tem políticas free-tier; AVP define critérios por risco/custo/qualidade; PIA avalia resultados e modelos para sínteses. Concilia I17/AVP-11/27. Evitar dependência de marcas, rodadas fixas e aumentar modelo sem evidência. Medir custo por resultado aceito e perda de qualidade; não alterar router atual.
- **S03 — Generator–Critic:** Biblr revisão factual/narrativa, ICS revisão de evidências e conteúdo, AVP revisão de engenharia e decisões, PIA contestação de hipótese. I07/I10/AVP-12/27 já contemplam feedback e revisão. Critic não pode aprovar sua própria implementação; concordância entre modelos não é prova. Limitar rodadas, custo, tempo e valer-se de testes; encerrar/checkpoint sem progresso.
- **S04 — Modelos especializados:** Biblr classificação de entradas e assets, ICS categorias/intenção e triagem, AVP roteamento de solicitações, PIA categorização e síntese. Regras/classificadores primeiro quando bastarem. Fly-JEV é candidato, não vencedor; benchmark próprio do fornecedor não comprova qualidade local. Exigir exemplos representativos, calibração, taxa de abstenção e erros críticos, separar treino de avaliação; revalidar quando dados mudarem; sem treinamento próprio ou adoção agora.
- **S05 — Hooks/ferramentas determinísticas:** buscas de código/arquivos, SQL somente leitura, schemas, validações, testes e CI antes de chamadas generativas. Biblr QA, ICS intake e scoring, AVP governance checks, PIA agregação de dados. Concilia I08/I18/I22/AVP-21. Hooks devem ser revisados, escopo limitado, sem comandos arbitrários oriundos de texto de terceiros, segredos ou escrita não autorizada. Não duplicar scripts.
- **S06 — FinOps:** Biblr/ICS observar custos reais de produção e cotas gratuitas, AVP governança central; PIA somente leitura e agregação de indicadores. I17/AVP-11 e quarto lote model attributes. Não confundir disponibilidade de assinatura com API gratuita ou credencial autorizada. Limites por provedor/projeto, reset, freshness, reserva, alertas e bloqueio conservador com dados desconhecidos. Não coletar tokens de autenticação nem contornar limites.
- **S07 — OmniRoute:** candidato a comparar com router Biblr e free-tier ICS; AVP governança, PIA análise de métricas. O README descreve roteamento, fallback, cache e otimização de contexto; não atesta desempenho, aderência à licença/termos ou suporte comercial. Investigar licença exata, dependências, riscos de credenciais e cache, uso de APIs/autenticação oficiais, limites, privacidade, isolamento e custo total. Não introduzir gateway que supere a complexidade dos adaptadores existentes; rejeitar rotas não autorizadas, compartilhamento de sessão, cookies e evasão de cotas.
- **S08 — Memória/grafo compartilhado:** AVP fonte de decisões, PIA aprendizado sanitizado, Biblr/ICS referências de domínio e evidências locais. I02/I03/I14, AVP-01/03/07 e N17 já tratam memória. Compartilhar referências com origem, versão, responsáveis e permissões, não todos os dados/código/segredos. Grafo só se dependências/consultas comprovarem utilidade frente a registro simples/SQL; prevenir contexto obsoleto, contaminação e acesso cruzado.
- **S09 — Code review/CodeQL:** todos têm necessidade de regressão, revisão, dependências, segredos e análise estática de código. Complementa I07/I18/I22/AVP-08/12. Code scanning CodeQL disponível em repositórios públicos e certas organizações privadas com recursos Code Security; confirmar elegibilidade e licença antes de uso. Se não compatível com R$ 0, pesquisar alternativas e reusar CI existente. Não presumir checks já ativos ou que análise estática basta.
- **S10 — Painel operacional:** AVP assurance mede fluxo e conformidade, PIA analisa histórico, Biblr/ICS fornecem indicadores do trabalho local, sem painel de engenharia redundante em cada produto. AVP-08/09/11/19, N18. Indicadores de atraso, WIP, regressão, conflitos e aceite; não medir sucesso por PRs gerados. Referência visual alerta sobre gargalos mesmo com agentes paralelos.
- **S11 — Anonimização:** Biblr fontes e dados de colaboradores, ICS clientes/operadores e evidência comercial, AVP segregação e governança, PIA sanitização de aprendizados. Artigo Meta detalha fases de remoção de metadados, descoberta de identificadores, avaliação de risco, transformação, avaliação do risco residual e isolamento. Anonimização não garante impossibilidade de reidentificação; minimizar, segregar, não enviar segredo e exigir avaliação de finalidade e permissões. Concilia I09/I18 e PIA Opportunity & Learning; não criar banco central de dados pessoais.
- **S12 — Open Source First + Benchmark:** regra de pesquisa e comparação para todos antes de criar/contratar solução. Reforça AVP-21/27, I17/I23 e V3.1; não cria motor novo. Reuso interno antes de externo; licenças, atividade, segurança, custo de integração/manutenção e desempenho real. OSS não é necessariamente custo zero. Ver seção 6.
- **S13 — OpenClaw/Hermes:** referências de skills, memória, orquestração e ferramentas. AVP pode estudar arquitetura; Biblr/ICS/PIA somente capacidades específicas mediante lacuna comprovada. I12/I13/I14 e N17 já avaliam padrões; browser-access-bot reiterado é I13, não nova ideia. Hermes descreve aprendizagem e integração com modelos, não prova autorização/sandbox adequada. Não instalar nem substituir runtime.
- **S14 — TTS:** Biblr narração e continuidade; ICS vídeos de produto; AVP registra custo, licenças e benchmark; PIA não é produtor audiovisual. I23/N14/AVP-26/27, decisões prévios Charon/Helena preservadas. Catálogo candidato: Azure Speech, Google Cloud TTS, Amazon Polly, ElevenLabs, OpenAI, Deepgram, Piper, Gemini TTS e demais vozes já registradas. Deepgram oferece português, qualidade pt-BR, créditos de US$ 200 e uso comercial não homologados. Comparar texto idêntico, audição cega, adequação, pronúncia, consistência, latência, custo por minuto aceito, direitos, RTF, hardware e fallback.
- **S15 — Audiovisual:** Blender, Blender MCP/Telegram, Flow, Blender + Flow, FLUX, Seedance, Qwen-SVG, SVG Cinema e TTS Gemini são referências; versão “Gemini Flash 3.8” e alegação de “GPT-3 PNG transparente” não confirmadas, não adotar nomes/capacidades sem verificação. Biblr experimentos após MVP; ICS reuso para shorts/demonstração; AVP/PIA não renderizam. N11–N14/N19, direitos comerciais de assets, modelo/revisão, custo, pipeline atual, continuidade de layout, personagens, cenário, tom, marca e identidade do produto. Não copiar material alheio, instalar integrações ou substituir componentes existentes. Dificuldades com Muse/Elementor são relato de consistência, não prova de falha dos projetos.
- **S16 — Meta API/Trial Reels:** Biblr experimentos editoriais/verticais; ICS testes de criativo, gancho, CTA e conversões com publicação explicitamente autorizada. Usar APIs oficiais, validar conta, permissões, elegibilidade, limite, termos, direitos e formato antes de qualquer integração. Relato de 100 Trial Reels/dia não confirmado; limite geral de publicação por API não é limite específico Trial Reels. AVP pode registrar política, PIA resultados, mas nenhum deve operar publicação. Concilia N08/N19, I26/I30, OpenPost e Content Engine. Não criar app/conectar conta/publicar agora.
- **S17 — Disparos em massa:** relato Manus/Evolution/n8n. NÃO nos quatro como proposto: spam, privacidade, reputação, bloqueios e ausência de finalidade demonstrada. Comunicação opt-in individual, pertinente e autorizada pode ser futuramente avaliada separadamente para ICS, sem lista de contatos, auto-DM ou campanhas em massa. Não confundir automação de atendimento com disparo.
- **S18 — Mercado de Dados Humanos:** exemplo de creative advocacy, privacidade e direitos digitais. Biblr inspiração para formato educativo original quando aderente ao perfil; AVP política de privacidade; PIA reflexão sobre governança/qualidade de dados; ICS sem necessidade direta. Não reproduzir interface, textos, arte ou criar produto idêntico. Preservar aprendizado de ética e minimização, sem nova frente.
- **S19 — Chatbot familiar:** oportunidade pessoal independente; não agrega valor comprovado ao escopo dos quatro. Não criar projeto ou integrar dados familiares. Se houver demanda futura, avaliar separadamente privacidade e consentimento.
- **S20 — Assinaturas/ferramentas:** OpenCode Go, Claude Teams/Ultra, Cursor, Kilo/Nemotron, OpenCode, FreeLLMAPI e referências de cotas. Candidatos de produtividade, não portfólio de contas validado. OpenCode Go divulga US$ 10/mês e retenção variável por modelo; não assumir regra de 30 dias para todos, Pix, preço, oferta ou modelos vigentes sem reconfirmar. Comparar ferramentas autorizadas/free-tier vs baseline atual, licença, termos, retenção, custo/resultado, risco de lock-in. Não contratar, acumular contas ou expor dados sensíveis. Não há prova de que as contas descritas pertençam ao Founder.

## 3. Evidência visual — descrição sanitizada das quatro imagens

1. **Cota do provedor (S06/S07):** 9 contas, 1 crítica, 0 alerta, 8 saudáveis; seção Codex 7 contas ativas, cotas por sessão/semana, tempo até reset, atualização e ajustes de corte/custo. Indicadores são da referência, NÃO do AVP. Aprendizado: estado por provedor, quota restante, unidade, origem, freshness, reset, stop conservador, custo por tarefa aceita. Não reproduzir endereços de contas, usar proxy/cookies ou alternar contas para burlar limites.
2. **Painel operacional (S10):** tempo médio 32,3 min, n=333; 23 regressões e 35 conflitos em 24h, 424 aguardando aprovação, 0 aprovadas esperando, 75 checks OK/157 falhas, ferramentas 12/12, cota de um provedor em 100%. Não atribuídos ao portfólio, nem prova de que todos os indicadores compartilham denominador. Interpretação: número de agentes/PRs pode mascarar fila, falhas, conflitos/overhead e gargalo de aceite. Medir idade da fila, tempo até aceite, taxa de regressão, conflitos relativos à SHA base, retrabalho, custo da correção, cobertura, WIP e riscos críticos. Evitar “aprovar tudo”; congelar expansão quando risco crítico ou gates reprovados, respeitando exceções e Founder.
3. **Owner Loop (S02):** rodadas 1–3 Opus planeja, Haiku escreve, Sonnet revisa; 4–6 Opus planeja, Sonnet escreve, Opus revisa; 7–9 Opus ponta a ponta; registra status; sai antes se aprovado. Imagem exibe teto USD 100 como exemplo externo, não orçamento do Founder. Padrão transferível: escalonamento adaptativo sem dependência de marca; não copiar nove rodadas nem remover revisão independente no estágio mais caro. Avaliar regras/scripts, classificadores e SLM antes de LLM.
4. **Generator–Critic (S03):** gerador faz rascunho, crítico revisa, volta se necessário; encerra ao aceitar ou atingir limite; exemplo externo de 15 rodadas e USD 100, NÃO aprovado. Padrão: critérios de aceite explícitos, testes objetivos, orçamento/tempo/rodadas limitados, retry somente com progresso demonstrável, escalonar ou encerrar bloqueado, registrar tentativas e decisão. Revisão humana proporcional ao risco, sem autoautorização.

## 4. Roteamento, eficiência e redução do custo de tokens

Proposta conceitual de níveis: 0 regras/scripts/grep/SQL/tests; 1 classificadores especializados (ex.: Fly-JEV a avaliar); 2 SLM para tarefas delimitadas; 3 LLM intermediário; 4 modelo avançado para arquitetura, auditoria ou dificuldade comprovada. Selecionar o recurso mais simples que atenda qualidade, risco, privacidade, custo e tempo. Aumentar capacidade somente ao detectar falha/abstenção que justifique escalonamento e respeitar teto; não iterar indefinidamente. Preservar limites da política ICS (sem fallback pago) e gates do Biblr. Hooks, recuperação de contexto seletiva, cache autorizado, deduplicação, sumarização com proveniência e saídas estruturadas são hipóteses para medir; não sacrificar factualidade nem segurança para diminuir tokens.

FinOps: medir por tarefa e venture, modelo/versão, data, provedor, tokens entrada/saída, custo monetário (incluindo taxas), latência p50/p95, tentativas, rejeições, horas de revisão, qualidade/aceite, custo por resultado aprovado, falhas/erros críticos, consumo/cotas e reset/freshness. Fórmula candidata: custo por entrega aceita = custos atribuíveis de todas as tentativas + revisão + infraestrutura rateada, divididos por entregas efetivamente aceitas. Separar custo monetário e tempo quando não houver taxa confiável. Denominador zero = não calculável. R$ 0 incremental permanece restrição; capacidade free-tier não prova preço futuro nem direitos.

## 5. Governança humana, privacidade e assurance

Níveis consultivos de risco: baixo (pesquisa/classificação/documentação) automação supervisionada sob permissões; médio (desenvolvimento delimitado) revisão objetiva; alto (arquitetura/segurança) aprovação humana; crítico (produção, dados sensíveis, finanças) autorização explícita ou bloqueio conforme política existente. Não relaxar policy.py, grants ou autorização do Founder. Role separation entre executor, QA, segurança, auditor e aprovação. Nenhum agente desenvolve e se autoautoriza. Prioridade ao resultado aceito, não volume de PRs, agentes ou linhas. Continuous Assurance quinzenal permanece proposta registrada, sem novo agendamento. Reaproveitar PIA Portfolio Review e AVP-08/09/12; relatórios incrementais com SHA e evidências, reincidências, riscos, lacunas, custo e decisão.

Classificação candidata de informações: público (licença/finalidade); interno (somente autorizados); confidencial (minimizar/sanitizar antes de processamento externo permitido); pessoal (finalidade, minimização, controles e requisitos aplicáveis); segredos/credenciais (bloquear envio não autorizado, sem logs). Remoção de metadados/identificadores, transformação e validação residual não tornam anonimização absoluta. Invalidar cache/contexto na revogação de acesso. Cérebro compartilhado por referências, metadados e abstrações sanitizadas; não replicar indiscriminadamente dados de clientes, familiares ou usuários.

## 6. Open Source First & Benchmark-Driven Engineering (proposta)

Antes de desenvolver, comprar ou integrar: identificar problema real e critério de sucesso; consultar código, issues, histórico/documentos dos quatro repositórios; pesquisar GitHub e soluções abertas; validar atividade/manutenção, dependências, licenças/direitos, segurança, privacidade, custo/operabilidade; comparar candidatos com baseline em conjunto representativo; medir custo total, qualidade, retrabalho e tempo; recomendar reutilizar/adaptar/integrar/desenvolver/comprar/descartar; decisão do Founder. Evitar capturar tecnologia como necessidade. Aplicar processo AVP-21 (eliminar, otimizar, padronizar, só então automatizar). Nenhuma adoção se não superar alternativa simples com benefício justificável; requisitos eliminatórios de segurança, termos e licenciamento comercial prevalecem sobre pontuação.

Pesos sugeridos, não aprovados nem substitutos dos critérios V3.1: qualidade/precisão 25%, custo por resultado aceito 25%, segurança/privacidade 15%, compatibilidade 10%, desempenho 10%, manutenção 10%, licença comercial 5%. Definir rubrica, métricas e dados antes do teste; publicar número de casos, erros por classe, dispersão, incerteza, versões e comandos reprodutíveis; não usar média para ocultar falhas críticas. Comparar baseline sem IA, classificador, SLM e LLM quando pertinente; comparar single pass vs Generator–Critic limitado, incluindo custo total. Teste TTS com frases/áudios idênticos, avaliação humana, custo/latência/direitos. Não repetir benchmark sem mudança material; reavaliar quando preço/licença/qualidade mudar. Nenhum benchmark executado neste lote; pesos são recomendação a validar na auditoria.

## 7. Referências externas e condições

- [Maitha — squads agênticas](https://conteudo.maitha.com.br/squad-agentica-o-que-muda-quando-lideres-orquestram-agentes/): liderança humana e agentes; não prova eficácia específica.
- [Meta — framework de anonimização](https://engineering.fb.com/2026/12/16/security/a-framework-for-anonymizing-unstructured-data/): referência técnica, não certificação de conformidade ou anonimato.
- [Fly-JEV GitHub](https://github.com/fly-jev/), [documentação](https://fly-jev.com/docs/como-usar), [JevBench](https://fly-jev.com/en/bench): API de classificação/decisões e benchmark divulgado; não verificada implementação própria, licença, custo ou dados locais.
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute): gateway candidato; licença/segurança/integração a revisar, rotas oficiais somente.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent), [OpenClaw](https://github.com/openclaw/openclaw), [browser-access-bot](https://github.com/leninejunior/browser-access-bot): referências, não adoção nem execução.
- [GitHub CodeQL](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning): elegibilidade depende de tipo/plano de repositório.
- [OpenCode Go](https://opencode.ai/docs/go/): oferta/retention sujeitas a reconfirmação; não usar dados sensíveis sem verificação de cada modelo.
- [Deepgram TTS](https://deepgram.com/product/text-to-speech), [preços](https://deepgram.com/pricing): português anunciado, crédito específico e adequação pt-BR não confirmados.
- [Referência secundária — limites específicos de Trial Reels](https://help.metricool.com/instagram-posting-errors-troubleshooting-fkhpc): conceito de teste de conteúdo; limite específico de API não comprovado; conferir documentação oficial da versão e elegibilidade antes de qualquer uso.
- [Tudo à Venda — O Mercado de Dados Humanos](https://tudo-a-venda-mercado-de-dados-humanos.netlify.app/#purpose): material indicado pelo Founder; experiência criativa de conscientização; descrição do relato, não testes/aprovação de conteúdo do site.
- Referências não acessíveis: artefato Claude privado e URLs blob; preservar limitação. Conversas privadas e imagens não reproduzidas; conteúdo conceitual nas seções 2–3.

## 8. Oito Common Ideas — AVP-29 a AVP-36

| ID | Proposta institucional | Compatibilidade AVP | Relação e condição |
|---|---|---|---|
| AVP-29 | Open Source First & Benchmark | SIM | S12/S04/S07/S20; AVP-21/27: pesquisar/reusar antes de construir, gates de licença, segurança, qualidade e custo. |
| AVP-30 | Benchmark-Driven Model Routing | SIM | S02/S04/S05/S07; I17/AVP-11/27: comparar regras, classificadores, SLM e LLM; não duplicar routers. |
| AVP-31 | Risk-Based Human-Agent Governance | SIM | S01/S03/S13; I09/AVP-12/22: autonomia proporcional a risco, Founder e segregação de funções. |
| AVP-32 | Bounded Generator–Critic | SIM | S03/S02; I07/I10/AVP-12/27: crítica, testes, critérios de parada, evidências e tetos autorizados. |
| AVP-33 | AI FinOps & Quota Intelligence | SIM | S06/S07/S20; I17/AVP-11, model attribute registry: custo por entrega aprovada, cotas, limite e proveniência. |
| AVP-34 | Engineering Flow Intelligence | SIM | S10/S05/S09; AVP-08/09/11/19 e N18: fluxo, regressões, conflitos, filas e WIP sem duplicar assurance. |
| AVP-35 | Privacy & Anonymization Governance | SIM | S11/S08/S18; PIA Opportunity & Learning e AVP-03/07/12: minimização, retenção, segregação, risco residual. |
| AVP-36 | Software Supply Chain Assurance | SIM | S09/S12/S13/S20; I18/I22/AVP-08/12/27: análise de dependências, revisão, licenças, CI e candidatos externos. |

Todos CAPTURED. Oito refinamentos temáticos, não oito entregas nem módulos independentes. Identificadores sucedem AVP-28 confirmado em Sixth Batch. Compatibilidade não altera as propostas anteriores; conciliar sobreposição e achados da auditoria antes de qualquer promoção. Registrar reavaliação quando houver nova evidência, redução comprovada de custo, alteração de licença/termos, lacuna demonstrada, maturidade ou demanda, sempre com histórico e autorização.

## 9. Rentabilidade transversal e não adoção

| Projeto | Hipótese econômica (não comprovada) | Evidência necessária |
|---|---|---|
| BIBLR | Reduzir custo/retrabalho audiovisual; serviços/licenciamento em futuro pós-MVP | Produção homologada, custo real por minuto/entrega, direitos e disposição a pagar. |
| ICS | Melhor conversão, comissão/margem, eficiência de pesquisa e conteúdo | Cliques qualificados, vendas aprovadas, comissões conciliadas, margem e custos reais. |
| AVP | Economizar tempo, tokens e trabalho; possibilidade futura de serviços de governança | Custo total antes/depois, entregas aceitas, demanda e capacidade; não criar agência já. |
| PIA | Evitar iniciativas inviáveis, melhorar seleção de oportunidades | Decisões aceitas, benefício comprovado, custos evitados com premissas e evidências. |

Retorno não depende exclusivamente de views/publicidade. Conciliação AVP-13–20, AVP-28; medir margem/receita validada, não valor fictício de tokens ou visualizações. Não adotar agora: disparos indiscriminados, rotação de contas para contornar cotas, múltiplas assinaturas sem ROI, LLM em todo processo, loops ilimitados, squads totalmente autônomas em ações críticas, paralelismo excessivo, gateway/memória/renderizador/CI duplicados. A oportunidade pessoal de chatbot é independente; experiência de privacidade guarda valor educativo, sem criar quinto projeto. Rejeições preservadas, não apagar nem promover automaticamente.

## 10. Ordem consultiva e handoff

| Prioridade de investigação | Ideia | Beneficiário | Motivo |
|---|---|---|---|
| P1 | Open Source First + Benchmark | Todos | Evitar reinvenção, comprovar benefício. |
| P1 | Classificadores/SLM/ferramentas determinísticas | Todos | Reduzir chamadas desnecessárias. |
| P1 | Roteamento e FinOps | AVP, BIBLR, ICS | Controlar custo e cotas sem evasão. |
| P1 | Governança híbrida | AVP | Controle de risco e aprovação humana. |
| P1 | Privacidade/anonimização | Todos | Limitar exposição e reidentificação. |
| P2 | Generator–Critic limitado | Todos | Melhor qualidade com teto e validação. |
| P2 | Flow Intelligence e assurance de software | AVP/PIA | Detectar gargalos e regressões. |
| P2 | Memória compartilhada seletiva | AVP/PIA | Reuso sem concentração indiscriminada. |
| P3 | TTS/multimodal | BIBLR/ICS | Investigar após entrega e direitos. |
| P3 | Experimentação Meta | ICS/BIBLR | Resultado comercial/editorial, API oficial e autorização. |
| P3 | Ferramentas externas | AVP | Só adotar se comparação favorável. |

Handoff: autorização explícita apenas documental; base 27041d7a3acd2d91919fbc94ddec6f40b80428c6, branch docs/innovation-seventh-batch-agent-efficiency; arquivos previstos: este relatório e [Future Idea Register](../portfolio/FUTURE-IDEA-REGISTER.md). Sem alterações de runtime, YAML, board, roadmap, permissões, orçamento, build, testes de produto ou política vigente. Revisão documental: 20 IDs distintos e AVP-29–36 sequenciais, checar referência no registro e diff somente Markdown. Testes de produto e benchmarks NOT RUN; CI da PR deve ser consultado, sem presumir resultado. **Próxima ação única:** revisar esta PR documental; após autorização de integração, usar o registro na futura auditoria forense V3.1, sem alterar a entrega principal. As ideias continuam CAPTURED, e auditoria completa permanece não executada neste trabalho.
