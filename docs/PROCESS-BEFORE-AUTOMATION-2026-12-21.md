# Processo antes da automação — 2026-12-21

Status: CAPTURE-ONLY; complemento proposto para revisão do proprietário. Prioridade documental P0, não prioridade de implementação.

## Origem e evidência
Princípio apresentado pelo proprietário em conversa de 21/12/2026: antes de inserir IA, entender se o processo funciona, medir gargalos e simplificar. Não constitui estudo experimental nem comprovação de ganhos.
Complementa [Evidence-First Delivery Model](PORTFOLIO-EVIDENCE-FIRST-DELIVERY-MODEL.md), especialmente seções 2.1–2.4, e deve ser interpretado junto ao [controle de foco](../portfolio/FOCUS-LOCK-AND-DELIVERY-CONTROL.md). Não substitui políticas existentes.

## Filtro de decisão
1. Mapear objetivo, entradas, saídas, responsáveis, exceções e retrabalho.
2. Registrar baseline de qualidade, tempo, custo e falhas com evidência disponível.
3. Identificar gargalo e eliminar etapas desnecessárias.
4. Validar o processo e comparar alternativas: componente existente, código determinístico, modelo único ou agentes.
5. Somente propor automação quando houver benefício justificável, critério de aceitação, responsável e tratamento de falhas.
6. Comparar resultado com baseline, incluindo custo de tokens, manutenção, revisão humana e risco. Sem evidência suficiente, manter como hipótese.

Processos novos podem ser validados com um fluxo mínimo; não é obrigatório criar uma operação manual completa. Correções urgentes de segurança ou integridade continuam sujeitas às políticas vigentes. Não criar novos gates burocráticos nem interromper entregas autorizadas.

## Compatibilidade conceitual
| Projeto | Classificação | Aplicação candidata |
|---|---|---|
| AVP | SIM | Justificar agentes e automações por evidência e valor operacional. |
| Biblr | SIM | Priorizar validação da coleta e do fluxo editorial existente antes de expandir arquitetura. |
| ICS | SIM | Validar dados, ofertas e resultados comerciais antes de automatizar campanhas; somente quando autorizado. |
| PIA | SIM | Validar fontes, cálculos e rastreabilidade antes de delegar análises; somente quando autorizado. |

As aplicações são hipóteses de uso, não afirmações sobre implementação atual. A auditoria técnica e a verificação de redundância em cada venture permanecem pendentes.

## Conexões e não adoção
Seleção de modelos por tarefa, ReOpenly/fine-tuning, SDD e multiagentes são referências conceituais: comparar alternativas somente quando o gargalo justificar. Não contratar serviços, treinar modelos, adicionar agentes, dependências, infraestrutura ou criar novas frentes por causa deste registro.

## Handoff
Na próxima auditoria do Biblr MVP 2, confrontar o princípio com os checkpoints e critérios já existentes; priorizar evidência operacional e reutilização. Não promover automaticamente esta ideia ao roadmap. Preservar WIP vigente, orçamento adicional R$0 e estados de foco existentes. Nenhuma mudança de código, runtime ou escopo autorizada por este registro.

## Aceitação documental
Problema e baseline identificáveis; alternativas e riscos explícitos; critérios mensuráveis; evidências separadas de hipóteses; nenhuma expansão automática de escopo. Runtime: NOT_RUN. Ganhos: não medidos.
