# adaptive-routing-governance — 2026-12-22

Status: CAPTURE-ONLY | P1 prioridade de investigação, não implementação | Runtime NOT_RUN.

## Proposta e critérios
Política candidata independente de fornecedor: tarefas simples modelo econômico/esforço baixo; código e testes intermediário/médio; risco avançado/médio ou alto. Em falha, aumentar esforço antes de trocar modelo quando seguro e economicamente justificável; limitar tentativas. Compactação contextual conforme janela e preservação de evidências, não fixar 150k universalmente. Paralelismo somente com isolamento e orçamento. Benchmark OpenCode Setup Kit: worktree/resource/subagent guards, test lock, merge gate, goal loop, Semgrep, governança, telemetria e identificação de sessão. Comparar com controles existentes; separar testes, implementação e revisão quando útil. Referências: https://github.com/bortolidiego/opencode-session-messages ; https://github.com/leninejunior/browser-access-bot ; https://github.com/pingdotgg/t3code ; https://github.com/anomalyco/opencode ; https://github.com/ComposioHQ/composio ; https://www.intelligencesync.ai/ . Navegador autenticado exige isolamento, menor privilégio e aprovação de ações externas. Métricas: custo por tarefa aceita, regressões, latência, retrabalho e falhas de autorização. Aplicável aos quatro projetos, inclusive PIA.

## Evidência e limites
Origem: materiais e links compartilhados pelo proprietário em 22/12/2026 e avaliação preliminar da conversa. Capacidades, licenças, versões, benchmarks e sobreposição com o código atual não foram revalidados nesta entrega. Alegações de terceiros são hipóteses, não evidência operacional. Não publicar arquivos privados, conversas pessoais, fontes ou código de terceiros.

## Handoff e aceitação
Antes de promover: auditar checkpoints e componentes existentes, registrar baseline, comparar alternativas gratuitas, verificar licenças e segurança, definir critérios mensuráveis e obter autorização específica. Preservar WIP vigente e escopo atual. Custo incremental R$0; nenhuma alteração de runtime, dependência ou produção. Sem merge automático.
