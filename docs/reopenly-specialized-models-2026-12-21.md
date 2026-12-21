# ReOpenly — avaliação estratégica transversal
Data: 2026-12-21 | CAPTURE-ONLY | Runtime NOT_RUN | Prioridade P2 (investigação futura)
Complementa a PR #45 (processo antes da automação). Não autoriza implementação, gasto, treinamento, envio de dados ou expansão de escopo.

## Evidência externa
Fonte primária consultada em 2026-12-21: https://reopenly.com/ . O fornecedor descreve ajuste de modelos abertos de texto e embeddings, SFT/DPO, adaptadores LoRA exportáveis, API compatível com OpenAI, curadoria/versionamento de exemplos e feedback. Catálogo inclui Qwen3.5 9B e Qwen3 Embedding 0.6B/4B. Treinamento e inferência são cobrados; crédito inicial anunciado de US$10 não equivale a gratuidade permanente. Licenças específicas, termos, privacidade e custos totais ainda precisam de verificação. Não há comprovação de que toda a plataforma seja open source.
O estudo do próprio fornecedor relata 73,7% contra 70,0% em 437 cláusulas LEDGAR, comparando 8B ajustado com modelo de fronteira zero-shot. Não generalizar para outros domínios nem tratar como validação independente. Skills públicas anunciadas: https://github.com/reopenly/skills (código não auditado).

## Matriz preliminar
| Projeto | Compatibilidade conceitual | Hipótese a validar |
|---|---|---|
| Biblr | PARCIALMENTE | classificação editorial, extração estruturada, recuperação semântica; não substituir geração criativa ou motor audiovisual |
| Intelligence Commerce Studio | PARCIALMENTE | normalização de produtos, classificação de sinais comerciais e busca |
| AI Venture Powerhouse | SIM (referência estratégica, não adoção) | política transversal de seleção de modelos por tarefa, avaliação e portabilidade |
| Portfolio Intelligence Agent | PARCIALMENTE | classificação documental e recuperação de evidências; não delegar decisões financeiras ou cálculos determinísticos ao modelo |

As aplicações acima são hipóteses, não funcionalidades confirmadas. Nesta captura não foi realizada nova inspeção integral dos quatro repositórios; redundância, interfaces existentes e viabilidade são INCONCLUSIVAS.

## Checkpoint para auditoria Biblr MVP2
Preservar consolidação e validação operacional da coleta. Não criar novo adaptador, banco, simulador, roteador ou pipeline de treinamento. Na próxima auditoria, verificar se tarefas repetitivas já possuem baseline e exemplos revisados; comparar componentes existentes e registrar lacunas. Não alterar o tema nem a arquitetura do motor. Se não houver gargalo medido, manter em backlog de pesquisa.

## Critérios de decisão futura (propostos, não metas aprovadas)
1. Processo estável, tarefa delimitada e gargalo mensurado.
2. Dataset autorizado, representativo, sem dados sensíveis indevidos, com separação treino/validação/teste e prevenção de vazamento.
3. Comparar solução atual, regras determinísticas, modelo aberto sem ajuste, prompting/RAG e ajuste especializado; mesma amostra e métricas.
4. Medir qualidade por tarefa (F1, validade de schema, recall@k conforme aplicável), latência p95, custo total por resultado aceito e taxa de revisão humana. Exigir qualidade não inferior e benefício econômico demonstrado; definir margens antes do teste.
5. Verificar licença do modelo e adaptador, exportação, execução local, política de retenção, segurança, compatibilidade e rollback. Para embeddings, avaliar reindexação e dimensão vetorial.
6. Sem evidência de benefício líquido, descartar adoção. Não assumir economia de tokens, superioridade geral ou necessidade de fine-tuning.

## Riscos e decisão
Overfitting, dados insuficientes, custos de GPU/serving, dependência de fornecedor, regressões, deriva, exposição de dados, manutenção e duplicação de arquitetura. Preferir opções gratuitas/localmente disponíveis quando suficientes. Não contratar nem consumir créditos nesta etapa. Decisão: registrar referência e hipótese; nenhuma mudança de runtime ou dependência. Reavaliar após auditoria e autorização específica. 
