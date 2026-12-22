# compact-models-privacy — 2026-12-22

Status: CAPTURE-ONLY | P2 prioridade de investigação, não implementação | Runtime NOT_RUN.

## Proposta e critérios
Complemento à PR #46 ReOpenly e #45 processo antes da automação. Investigar LFM3-1.7B e Base, SFT/LoRA com TRL/PEFT, QLoRA somente se compatível, MAX 26.8, Transformers e GGUF quando suportados. Fontes candidatas: https://huggingface.co/LiquidAI/LFM3-1.7B ; https://huggingface.co/LiquidAI/LFM3-1.7B-Base ; https://docs.liquid.ai/lfm/fine-tuning/trl ; https://docs.liquid.ai/lfm/fine-tuning/datasets ; https://max.modular.com/releases/v26.8/ ; https://max.modular.com/develop/generate-tokens-offline/ ; https://openrouter.ai/blog/announcements/tee-encrypted-inference/ . Hardware citado por terceiros (RTX 3060 12GB, Ryzen 5700X, RAM 64GB) não confirmado como disponível. Comparar baseline, prompting/RAG, modelo compacto e ajuste com datasets autorizados separados por domínio e treino/validação/teste. Medir qualidade, alucinação, schema, latência, RAM/VRAM, energia e custo total. TEE: verificar atestação, fronteiras de confiança e retenção; não presumir privacidade absoluta. Não comprar hardware, treinar, enviar dados ou contratar serviços. PIA: recuperação documental, não substituir cálculos determinísticos.

## Evidência e limites
Origem: materiais e links compartilhados pelo proprietário em 22/12/2026 e avaliação preliminar da conversa. Capacidades, licenças, versões, benchmarks e sobreposição com o código atual não foram revalidados nesta entrega. Alegações de terceiros são hipóteses, não evidência operacional. Não publicar arquivos privados, conversas pessoais, fontes ou código de terceiros.

## Handoff e aceitação
Antes de promover: auditar checkpoints e componentes existentes, registrar baseline, comparar alternativas gratuitas, verificar licenças e segurança, definir critérios mensuráveis e obter autorização específica. Preservar WIP vigente e escopo atual. Custo incremental R$0; nenhuma alteração de runtime, dependência ou produção. Sem merge automático.
