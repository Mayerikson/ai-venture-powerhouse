# AVP — AI Infrastructure, FinOps & Business Continuity Strategy 2027

**Registro:** AVP-INNOVATION-2026-12-18-B14 — complemento final ao inventário.  
**Data:** 2026-12-18 (BRT). **Estado:** CAPTURED. **Classificação:** CAPTURE-ONLY, PR exclusivamente documental expressamente solicitada pelo Founder.  
**Origem:** duas análises ChatGPT sobre infraestrutura, assinaturas, produtividade, contingência, especialização e seleção adaptativa de modelos, aprovadas pelo Founder para preservação.  
**Conteúdo:** proposta consultiva, não PRD aprovado para implementação, não política operacional ativa e não autorização de gastos, compra, instalação, integrações, execução, merge, auditoria automática ou alteração de prioridades.

## 1. Objetivo institucional e contexto

O AVP deve ajudar o Founder a obter o máximo valor de cada real e hora investidos, usando a solução mais simples que atenda à necessidade. Evitar dependência de um único fornecedor, modelo, assinatura, conversa, computador ou pessoa. Aumentar velocidade apenas quando houver qualidade, segurança e valor comprovados. Não otimizar tokens isoladamente nem transformar capacidade de gerar código em obrigação de gerar mais código.

A fonte canônica [active-delivery.yml](../portfolio/active-delivery.yml) e [board](../portfolio/EXECUTION_BOARD.md) mantêm ICS-AFFILIATE-001 ACTIVE, WIP=1, janela 16–30/12/2026, alvo de prontidão 02/01/2027 e orçamento incremental R$0. Biblr está em fila; PIA congelado; AVP é control plane. A documentação não altera esses estados. A PR #37 já encerrou o inventário anterior com 75 Common Ideas; este complemento preserva todos os IDs, sem criar outro backlog ou novo ID institucional para conceitos que já possuem registro.

Condições informadas pelo Founder: uma pessoa, recursos limitados, ChatGPT Plus atual, Windows/CMD, VS Code, notebook RTX 3050 6 GB, desktop Ryzen 5 2400G/Vega 11/16 GB RAM, possibilidade de 5h/dia como cenário de capacidade. Nenhuma receita, ROI, preço regional, hardware disponível ou tempo real de trabalho é aqui comprovado. Não comprar equipamento, contratar plano ou abandonar assinatura automaticamente.

## 2. Arquitetura conceitual, fronteiras e reuso

Founder → AVP (coordenação, políticas, memória, FinOps, benchmark, decisões e assurance) → supervisores/ambientes de desenvolvimento (VS Code/Codex/OpenCode e alternativas) → ferramentas determinísticas/SLM/LLM elegíveis → testes/revisão independente → entrega aceita e checkpoint.

GitHub é fonte de código e decisões versionadas, não backup integral de dados locais. PIA é consumidor de evidências e inteligência transversal sanitizada, não segundo gateway ou decisor autônomo. Biblr e ICS preservam seus contratos, roteadores e políticas de domínio. Não criar outro runtime, painel duplicado, sistema de memória paralelo ou microsserviços sem lacuna comprovada. Reusar registros, adaptadores, telemetria e contratos existentes; investigar antes de escolher uma integração.

| Projeto | Evidência documental consultada na análise anterior | Benefício candidato | Limite |
|---|---|---|---|
| AVP | [Focus Lock](../portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md), [AEP](../engineering/AGENT-ENGINEERING-REFERENCE.md), V3.1 | Coordenar orçamento, qualidade, portabilidade, continuidade e decisões | Não executar ou alterar prioridades autonomamente |
| Biblr | [README e MVP](https://github.com/Mayerikson/Biblr), primeiro episódio 8–15 min, local-first, C0–C7 | Roteamento textual/multimodal, custo por minuto aceito, continuidade de voz e evidências | Não abrir novas frentes nem trocar voz/licença sem avaliação |
| ICS | [README](https://github.com/Mayerikson/intelligence-commerce-studio), owner cloud-only, deploy real pendente na documentação, piloto R$0 | Reduzir custo da inteligência comercial, manter fallback determinístico e medir vendas/comissões reais | Não confundir CI com produção, disparar publicação ou contratar API |
| PIA | [README](https://github.com/Mayerikson/Portfolio-Intelligence-Agent), S0–S2 incorporados, PostgreSQL real pendente no documento consultado, S3 não autorizado | Comparar métricas, decisões e resultados ao longo do tempo | Não expandir frozen scope, executar código ou integrar credenciais |

Estados acima são baselines documentais e não nova auditoria de todos os repositórios. Informações locais e alterações posteriores necessitam verificação.

## 3. Catálogo de ambientes, fornecedores e assinaturas

Os valores abaixo reproduzem referências discutidas na análise de 18/12/2026, não cotação contratual nem garantia atual de plano, oferta, elegibilidade regional, segurança, catálogo ou limites. Conversão ilustrativa US$1 ≈ R$5,67 antes de impostos/tarifas. Revalidar checkout, documentação, limites, termos, retenção, exportação, suporte e licenças antes de decisão; nenhuma compra autorizada.

| Opção | Papel | Referência histórica | Disposição proposta |
|---|---|---|---|
| ChatGPT Plus/Codex | estratégia, documentos, código, análise e revisão | US$20 (~R$113/mês); uso sujeito a limites, API separada | manter como baseline de comparação se ainda contratado; medir interrupções |
| OpenCode Desktop/CLI | agente open-source multimodelo local como cliente | software gratuito; inferência pode custar | experimentar somente após autorização; não exige Go |
| OpenCode Go | acesso multimodelo via assinatura | US$10 (~R$57), limites compartilhados/janelas; trocar modelo não reinicia a franquia | candidato a teste de um mês, não contratação decidida |
| OpenCode Go Plus | maior capacidade | US$40 (~R$227) | adiar até gargalo comprovado |
| Claude Pro/Claude Code | engenharia e revisão | US$20 (~R$113), API própria separada | candidato alternativo |
| Claude Max | alta utilização | US$100 (~R$567) | não recomendado agora na hipótese de restrição financeira |
| Gemini/Antigravity | editor/agente, pesquisa e multimodal | opção gratuita, planos e limites variáveis | testar elegibilidade; não presumir preços BR |
| OpenRouter | gateway API, free tiers e pago por consumo | limites variáveis, custo por modelo/crédito | reusar caminho existente se compatível, sem recarga automática |
| OmniRoute | gateway open-source, políticas/cotas/fallback | candidato cheaper-inference/OmniRoute; nome semelhante não prova identidade | investigar manutenção, segurança, licença, custo e credenciais autorizadas |
| Perplexity | pesquisa e inteligência de mercado | free/Pro, interface não equivale a API ilimitada | complementar, não substituir automaticamente ferramenta de code |
| Ollama/LM Studio | inferência local | software/modelos elegíveis gratuitos, custo energia/hardware/licença | contingência; medir carga real |

Referências oficiais discutidas: [OpenCode Go](https://opencode.ai/docs/go/), [OpenCode models](https://opencode.ai/docs/models/), [OpenCode Console](https://opencode.ai/br/console), [OpenAI planos](https://chatgpt.com/pricing/), [Claude planos](https://claude.com/pricing), [Google AI](https://one.google.com/intl/pt_br/about/google-ai-plans/), [Antigravity planos](https://antigravity.google/docs/plans/), [OpenRouter preços](https://openrouter.ai/pricing/), [modelos gratuitos](https://openrouter.ai/collections/free-models/), [OmniRoute candidato](https://github.com/cheaper-inference/OmniRoute), [Perplexity](https://www.perplexity.ai/pro), [SWE-bench Verified](https://www.swebench.com/verified.html). Consultar fonte primária vigente ao reavaliar. Não replicar contas, credenciais, cookies ou contornar cotas/termos; assinatura pessoal não equivale a acesso API.

## 4. FinOps e produtividade — hipóteses, não orçamento aprovado

| Cenário | Mensal aproximado | Anual ilustrativo (mensal arredondado × 12) | Ferramentas |
|---|---:|---:|---|
| A | R$0 | R$0 | gratuitos e locais |
| B | R$57 | R$684 | Go + ferramentas gratuitas |
| C | R$113 | R$1.356 | Plus/Codex + OpenCode/Antigravity/free/local |
| D | R$170 | R$2.040 | C + Go |

C é hipótese de baseline; D candidato a teste se C demonstrar gargalo. Com teto total de R$100 o B é opção comparável, não downgrade automático. Não contratar simultaneamente todos, comprometer pagamento anual nem consumir tokens pelo simples fato de já ter pago. Receita não demonstrada. Modelar separadamente mensalidades, API de desenvolvimento, inferência de produção, armazenamento, mídia, energia, suporte/manutenção, impostos, câmbio e tempo do Founder. Assinatura ociosa pode ser cancelada futuramente se evidências justificarem; ausência de retorno não é resolvida por aumentar volume de código.

Exemplo puramente consultivo anterior de esforço delimitado: ICS piloto 25–45h, Biblr piloto 45–75h, PIA homologação S0–S2 15–30h, AVP auditoria/consolidação 25–45h, soma 110–195h. Não é estimativa de trabalho aprovada, prazo ou autorização de executar em paralelo; depende da auditoria, capacidade e dependências. Não inclui implementar 75 ideias, vendas, escala ou impedimentos externos. Simulação: 160h, 5h/dia × 5 dias/semana = 25h/semana = 6,4 semanas, sendo 45% acelerável por IA, 30% validação, 15% produto, 10% ambiente. Dobrar velocidade somente da fração acelerável resulta em 124h/4,96 semanas, economia 36h (22,5%), não 50%. Fórmula Tnovo = Tbase × [(1-f)+f/s]. Tempo poupado não representa receita. R$100 adicionais/mês e valor hipotético da hora R$20 exigem 5h mensais poupadas líquidas para justificar custo de oportunidade; provar por medição. Não estimar probabilidade de sucesso sem dados.

Exemplo de API, não tarifas de fornecedor: 20 milhões tokens entrada + 2 milhões saída; taxas hipotéticas US$/M entrada/saída 0,30/1,20 → US$8,40 (~R$48); 2/10 → US$60 (~R$340); 4/20 → US$120 (~R$680). Cache, retries, raciocínio faturável, ferramentas e frete financeiro podem alterar custo. Registrar custo realizado e projetado por tarefa, venture, versão, provedor, tenant permitido, entrada/saída/cache, execução/revisão, erro e reprocessamento; reconciliar fatura e cotas sem inferir dados indisponíveis. Separar custo marginal de assinatura alocada; evitar dupla contagem.

**Indicador central:** custo por entrega aceita = (inferência + ferramentas + parcela de infraestrutura/assinatura + tempo humano/retrabalho atribuível) / entregas aceitas; reportar cobertura e denominador, sem divisão quando zero. Medir tempo líquido, regressões, throughput aceito, custo por minuto audiovisual, margem/comissão efetivamente realizada, não PRs, linhas ou tokens brutos. Usar critérios de negócio (demanda, receita direta, economia, margem, segurança, manutenção, risco), incluindo hipótese de não construir. ICS piloto é oportunidade de retorno verificável, Biblr audiovisual e IP, AVP redução de desperdício, PIA inteligência; sem projeção de faturamento.

## 5. AVP Adaptive Model Routing & Intelligence — capacidades candidatas

Não escolher manualmente por nomes comerciais, nem presumir que GPT Sol, Luna, Astra, Estrela, Terra ou marcas/modelos Claude, Gemini, DeepSeek, Qwen, Mistral, Kimi etc. formem hierarquia sem medir versão, ferramentas, contexto e esforço. Modelos e effort/raciocínio são dimensões diferentes; benchmark deve comparar ambos. Uma IA intermediária com esforço alto pode superar a premium em custo-benefício; também pode ocorrer o contrário.

| Capacidade | Responsabilidade | Conciliação (IDs existentes) |
|---|---|---|
| Model Capability Registry | catálogo versionado de modelos, provedores, licenças, modalidade, preço, contexto, tool calling, effort, retenção, região, data/fonte, cotas observáveis, latência, hardware, benchmark, disponibilidade e fallback | AVP-27/30/33/43/44 e fourth batch model attributes |
| Task Complexity Classifier | classificação por complexidade, risco, contexto, modalidade, sensibilidade, ferramenta, custo, esforço e SLA; regra determinística primeiro, ambiguidade escala | AVP-21/30/31/65/70 |
| Model Benchmark Engine | comparação por tarefa e harness, modelo × versão × effort × prompt × RAG/tools, não leaderboard genérico | AVP-27/29/30/43/60 |
| Cognitive Budget | teto por tarefa/entrega de tempo, tokens, custo, contexto, rounds, retries, fan-out e limite de esforço; contabilidade total incluindo revisão | AVP-32/33/34/65/74, AEP-01/04/05 |
| Adaptive Model Router | recomendar o elegível menos custoso que satisfaz qualidade e segurança; ordenar por custo total esperado e disponibilidade real, não apenas preço/token | AVP-30/31/33/43 |
| Model Drift Detector | monitorar queda de qualidade, custo, latência, comportamento, descontinuação, cotas e falhas; separar regressão de ruído e mudança de dados | AVP-43/60 |
| Model Fallback Manager | fallback homologado por tarefa, preservar contexto, critérios e dados permitidos; evitar loop/resend indiscriminado | AVP-32/37/44/70/74, AEP-04 |
| Cost per Accepted Task | contabilizar custo/retrabalho/tempo de tentativas e aceite humano ou determinístico | AVP-33/34/42/65/74 |
| Quota Intelligence | cotas de sessão/semana/mês, reset, disponibilidade/freshness, reserva de tarefas críticas e alertas; UNKNOWN não equivale a ilimitado | AVP-33/43 |
| Model Lifecycle Management | candidato → avaliação → homologado → observado → suspenso/aposentado; versões fixadas, histórico e rollback; sem adoção automática | AVP-29/43/44/46 |
| Business Continuity & Recovery | portabilidade, incidentes, backups, recuperação e plano de ausência do Founder | AVP-37/38/44/48, assurance AVP-08/09/12 |

Todos são **rótulos conceituais** para conciliação, não novos módulos obrigatórios independentes, novos IDs ou tarefas. Reusar schemas Pydantic/contratos tipados, AEP-01–05, scripts e provider adapters onde existentes. Não introduzir classificação duplicada se regras existentes forem suficientes.

### Níveis de capacidade independentes do fornecedor

| Nível | Uso candidato | Esforço | Distribuição hipotética de tarefas |
|---|---|---|---:|
| L0 | scripts, Git, ripgrep, schemas, pytest, CI, cálculos | nenhuma IA | 35% |
| L1 | SLM local, extração/classificação simples autorizada | baixo | 20% |
| L2 | documentação, pesquisa/correção pequena, resumo | baixo/moderado | 20% |
| L3 | engenharia cotidiana, integração, refatoração delimitada | moderado | 15% |
| L4 | debugging persistente, arquitetura, análise, auditoria | alto conforme necessidade | 8% |
| L5 | problema excepcional, segurança crítica com revisão independente | alto quando comprovadamente necessário | 2% |

Distribuição é hipótese por tarefa (não tokens, nem meta obrigatória). Risco crítico pode exigir L4/L5 desde o início, testes especializados, segurança e autorização, não simplesmente modelo maior. Exemplos: Biblr claims → contexto e fontes + revisão; ICS produtos/comissões → schemas/cálculo determinístico e abstenção sem evidência; PIA dados → validação e referências; AVP auditoria → fontes, evidências e contestação independente. Modelos locais de 1–4B podem ser candidatos em RTX 3050 6GB, 7–8B quantizado depende de VRAM/contexto, 14B pode exigir RAM/CPU, 30–35B pouco atraente nesta configuração; nada homologado. Medir latência, qualidade, memória, energia e licença; não comprar hardware sem gargalo.

### Escalonamento, segurança e limites de automação

1. Verificar entrega autorizada/escopo e risco; usar L0 quando suficiente; definir resultado e critérios verificáveis.
2. Selecionar modelo/effort homologado mais econômico elegível; se não houver, recomendar ou abster-se.
3. Validar resultado com testes objetivos, schemas, evidências e revisão independente conforme risco; não autoaprovar ações.
4. Se reprovado, classificar causa (dados, ferramenta, especificação, contexto, modelo, limite, efeito incerto). Corrigir causa antes de escalar. Somente retentar/elevar effort/modelo dentro do teto e autorização; preservar snapshot e resultados úteis. Crítico pode exigir modelo forte desde início.
5. Parar quando PASS, falta de progresso, orçamento/tempo/rodadas excedidos, dados insuficientes, risco ou efeito incerto. Registrar status e próximo passo; nunca insistir para gastar cota. Não assumir que mais raciocínio/mais agentes melhoram qualidade.
6. Fase conceitual inicial: recomendação para Founder escolher manualmente interface comercial; automação posterior somente API/SDK/CLI e métodos oficiais permitidos, com credenciais próprias autorizadas. Não prometer controlar seletor de todos os chats, extrair tokens de sessão, usar proxies não autorizados, unir franquias indevidamente ou contornar cotas. Gateway não concede direitos adicionais. Não enviar segredos, dados pessoais ou código sensível a endpoints sem avaliação e autorização de retenção/licença. Configuração de roteamento não aumenta privilégios. Nenhuma alteração de produção, finanças, publicação ou merge automática.

Exemplo hipotético: modelo econômico R$0,10 × 8 tentativas = R$0,80; intermediário R$0,25 × 2 = R$0,50; avançado R$0,75 × 1 = R$0,75. Considerar também custo humano. O modelo mais barato por chamada nem sempre tem menor custo por resultado. Simulação 500 tarefas, premium R$1, econômico R$0,10, 80% roteadas ao econômico com qualidade equivalente: R$500 → R$140, redução R$360 (72%); não previsão nem equivalência demonstrada, não se aplica diretamente às franquias mensais.

## 6. Protocolo de benchmark, qualidade e retorno

Proposta para futura auditoria, sem execução ou prazo autorizado:
- Golden dataset versionado, autorizado/sintético, com exemplos por tarefa, critérios de aceite, casos negativos, ambíguos e must-not-break, conjunto de teste separado dos ajustes. Não enviar dados sensíveis a concorrentes nem reutilizar segredos. Registrar SHA, data, amostra, versão do modelo/effort, prompt, contexto, ferramentas, harness, configurações, inputs, saídas sanitizadas, tentativas, evidências, custo/tokens/tempo e revisor.
- Comparar L0/SLM/LLM econômico/intermediário/premium, inclusive soluções OSS, mesma qualidade/riscos e mesmas condições; avaliar esforço baixo/médio/alto quando disponível e tecnicamente comparável. Repetições para não determinismo e análise de incerteza; pares equivalentes, ordem alternada para reduzir efeito de aprendizado; revisão humana independente e juízes calibrados.
- Exemplo de pesos propostos (100%): qualidade 30%, taxa de sucesso 20%, custo por aceite 20%, tempo total 10%, confiabilidade 10%, segurança/privacidade 10%. Segurança, autorização, direitos, conformidade e must-not-break são gates eliminatórios, não compensáveis por média. Definir escalas, cobertura, denominadores, critérios e evitar contar duas vezes qualidade/sucesso.
- Tarefas: Biblr revisão de roteiro com fontes/claim; ICS classificação de oportunidade sem inventar preço/receita; PIA correção validada com DB real em ambiente permitido; AVP achados de PR com evidência; todos pequenos fixes com regressão. Testar efeitos reais quando autorizado, não só respostas plausíveis.
- Experimento consultivo (sequência, não agenda): baseline Plus/Codex por 7 dias; comparar alternativas gratuitas/locais por 7 dias; testar Go por 7 dias somente com autorização e gargalo financeiro comprovado; consolidar até 30 dias. Pelo menos 10 tarefas iniciais representativas, meta experimental ≥80% aceitas, nenhuma regressão crítica conhecida, menos interrupção, economia líquida de horas suficiente e handoff comprovado. 10 casos não bastam para estimar probabilidades robustas e a aprovação depende da lacuna; comparar incerteza e slices. Benchmark externo SWE-bench é referência, não garantia interna.
- Reavaliação com mudança de versão, preço, cota, prompt, ferramenta, dados ou modelo; observar baseline fixa + amostra rotativa, alertar tendência, confirmar antes de substituição, armazenar decisão e rollback. Em revisão quinzenal de assurance, avaliar eficiência, riscos e aderência sem duplicar Portfolio Review semanal, não criar cron agora.
- Reabrir ideia apenas se nova evidência demonstrar gargalo/benefício ou mudança de condição; se custo/qualidade não compensar, DEFERRED/REJECTED com razão, sem apagar histórico. Founder decide adoção, gasto, repriorização e promoção.

## 7. Business continuity, disaster recovery e foco do Founder

| Cenário | Impacto | Alternativa proposta / limitação |
|---|---|---|
| Energia | desktop e rede podem cair | notebook com bateria, atividades offline; autonomia real não medida |
| Internet | APIs e sync indisponíveis | hotspot se disponível, SLM, testes/files local, sincronizar depois sem sobrescrever trabalho |
| PC/SSD queimado | ambiente, dados e alterações locais perdidos | segundo equipamento, backup independente, ambientes reprodutíveis, recuperação testada |
| Fornecedor/cota indisponível | trabalho com modelo bloqueado | alternativa homologada, continuar tarefas sem IA, checkpoint portátil |
| GitHub indisponível | remoto não sincroniza | Git local + backup independente; retomar sem force-push ou reset destrutivo |
| Founder indisponível | aprovação e decisões críticas param | somente operação previamente autorizada, read-only/CI quando hospedados de forma independente; sem delegar autoridade automaticamente |

Alvos consultivos RPO de código/checkpoint 1–2h e RTO 2–4h com máquina reserva funcional, ambos NOT_TESTED. Banco e mídia requerem RPO/RTO próprios. Backup 3-2-1 é candidato (três cópias, duas mídias/tipos, uma externa/isolada), criptografia, integridade/checksum e teste de restauração; Git não inclui SQLite/WAL, mídia, modelos e alterações não commitadas. Backup consistente de bancos, manifests e hashes de assets, configuração sem segredo, lockfiles, README/CMD, restore drill, recuperação MFA e segredos em cofre autorizado (não Git). Validar local/remote/branch/SHA, worktree limpo onde pertinente, commits/push autorizados, detectar ahead/behind/divergência. Checkpoint de entrega/PR/branch/SHA, requisitos, critérios, decisões, testes, bloqueios, cotas, arquivos e exatamente próxima ação. Troca de modelo ou computador usa handoff canônico, não conversa como única memória. Não registrar credenciais ou PII em relatórios.

Autonomia: AVP relatórios externos somente se já configurados; ICS cloud-only para owner, live host ainda não comprovado; Biblr render local para com máquina desligada; PIA só quando ambiente/persistência realmente disponíveis. Nenhuma garantia de operação contínua sem Founder, monitorar riscos e comunicar critical incident. Não ativar agentes, acesso remoto, túneis, agendamentos ou deploy neste PR.

Rotina ilustrativa 5h/dia: 30min planejar entrega; 2h desenvolvimento; 1h testes; 45min revisão/segurança; 45min checkpoint/documentação. Quando quota indisponível, testes locais, requisitos, pesquisa de mercado, validação, documentação e trabalho permitido. Priorizar resultado aceito e primeira receita validada; não gastar quota só porque paga nem criar entregas paralelas. Manter separação entre trabalho de desenvolvimento local e produto comercial cloud-only.

## 8. Conciliação, rejeições e handoff à auditoria V3.1

Referências internas: [B07](PORTFOLIO-INNOVATION-REVIEW-2027-SEVENTH-BATCH.md) AVP-29–36 (roteamento, FinOps, generator-critic, privacidade, supply chain); [B08](PORTFOLIO-INNOVATION-REVIEW-2027-EIGHTH-BATCH.md) AVP-37–48 (continuidade, Git, foco, assurance, soberania, lifecycle, gargalos); [B13](PORTFOLIO-INNOVATION-REVIEW-2027-THIRTEENTH-BATCH.md) AEP-01–05/AVP-60/65/70/71/74. [Future Idea Register](../portfolio/FUTURE-IDEA-REGISTER.md). A presente estratégia integra esses temas; **zero novos Common Ideas, total preservado de 75**. A auditoria V3.1 deve verificar implementação real, planos, lacunas, sobreposições, riscos e custo/retorno nos quatro repositórios, local não acessível marcado NOT_VERIFIED. Não criar motor monolítico, banco paralelo, dezenas de agentes, novo produto, contratar plano ou migrar fornecedor por moda. Não contar reduções teóricas como receita, nem maximizar volume de tokens. Limitar trabalho ao problema real, reutilizar antes de construir.

**Handoff:** PR documental final adicional após #37, duas mudanças Markdown esperadas (este relatório + uma linha no register); fonte canônica, board, roadmap, runtime e políticas preservados. Testes de produto, benchmark, restauração e auditoria forense NOT_RUN. Simulações e capacidades não homologadas. Sem implantação, custos, aprovação de escopo ou promoção. **Próxima ação única:** Founder revisar a PR documental e decidir sua integração; a auditoria V3.1 read-only depende de autorização separada.
