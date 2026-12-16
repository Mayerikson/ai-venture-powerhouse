# Reconciliação Git local × GitHub — Biblr e ICS
**Data de corte:** 16/12/2026  
**Repositório central desta documentação:** [AI Venture Powerhouse](https://github.com/Mayerikson/ai-venture-powerhouse)  
**Escopo desta página:** exclusivamente Biblr e Intelligence Commerce Studio (ICS). PIA e AVP não foram auditados localmente nesta etapa.  
**Natureza:** consolidação das evidências já coletadas no chat/CMD e consultas read-only ao GitHub. Não é uma declaração de sincronização concluída.

## 1. Resumo executivo

A auditoria encontrou divergências reais entre referências Git locais e os heads remotos do GitHub. O principal risco é confiar em `origin/main` local sem atualizá-la: em ambos os casos há evidência de que a referência de tracking local não representava o head real no servidor no momento da coleta.

**Nenhum repositório foi sincronizado nesta etapa.** Não foram executados fetch, pull, reset, rebase, checkout, push, merge ou limpeza local. A página registra o diagnóstico e define uma sequência segura para reconciliar depois, com backup e comparação antes de qualquer atualização.

| Projeto | Evidência local | Head remoto consultado | Diagnóstico |
|---|---|---|---|
| Biblr | `C:\Users\Mayerikson\Biblr`: HEAD/main e origin/main local em `a9f2169` | `main` real: `fbc1820` | Referência local atrasada em relação ao servidor; divergência confirmada |
| ICS | HEAD em `dbc1527`; main local `152405f`; origin/main local `ad230e6` | `main` real: `ed0e48b` | Três referências distintas; tracking local não confiável como prova do head remoto |

Os hashes curtos da tabela são abreviações dos SHA completos abaixo. A comparação definitiva de ancestralidade e conteúdo precisa ser refeita após um `git fetch` controlado em cada checkout, sem integrar nada.

## 2. Biblr — evidências

### 2.1 Checkout identificado

Caminho informado no CMD: `C:\Users\Mayerikson\Biblr`

| Verificação | Resultado informado |
|---|---|
| Remote origin | `https://github.com/Mayerikson/Biblr.git` |
| Branch | `main` |
| HEAD local | `a9f2169898f48394db10abbf94319feb1708f8b7` |
| `origin/main` armazenada localmente | `a9f2169898f48394db10abbf94319feb1708f8b7` |
| `git status --porcelain=v2 --branch` | `branch.ab +0 -0` contra tracking local |
| `git ls-remote origin refs/heads/main` | `fbc18203cf42addc232e56039c69d61f0bb25dfa` |

**Interpretação:** o checkout local dizia estar alinhado com sua referência `origin/main`, mas a consulta direta ao servidor retornou outro SHA. Portanto, `origin/main` estava desatualizada no momento da coleta. O `branch.ab +0 -0` não provava sincronização com o GitHub; comparava apenas com a referência local armazenada.

### 2.2 Outro checkout / pacote de trabalho

Também foi usado o caminho `C:\Users\Mayerikson\Downloads\Biblr-git\video-biblico-pipeline` para inspecionar o pacote DSS001. **Não foi fornecida nesta coleta a identidade Git completa desse segundo diretório** (remote, branch, HEAD e status). Não presumir que seja o mesmo checkout de `C:\Users\Mayerikson\Biblr` nem que esteja sincronizado.

### 2.3 DSS001 — arquivos locais ignorados

No checkout `Downloads\Biblr-git\video-biblico-pipeline`, foram localizados:

- `workspace/episodios/DSS001/roteiro.json`
- `workspace/episodios/DSS001/storyboard.json`

Hashes SHA-256 fornecidos:

| Arquivo | SHA-256 |
|---|---|
| `roteiro.json` | `a96637d4afb7582b9ac5fe81848e0fc5a346e719cd86d665bf3721711af3a608` |
| `storyboard.json` | `74145d5f7504bbffff62beaa1c7365050a49022620431f7dc0b73b853bc81f7b` |

Verificações Git fornecidas:

- `git ls-files workspace/episodios/DSS001/roteiro.json`: sem saída.
- `git ls-files workspace/episodios/DSS001/storyboard.json`: sem saída.
- `git check-ignore -v` apontou `.gitignore:10:workspace/` para ambos.
- `git status --short -- workspace/episodios/DSS001`: sem saída.

**Conclusão:** os arquivos existem no disco e são ignorados pela regra `workspace/`; não estão versionados nesse checkout. Isso não significa que estejam ausentes do GitHub por acidente: workspace pode ser intencionalmente local/runtime. Antes de alterar o ignore ou adicionar os arquivos, definir a política de versionamento e verificar se o conteúdo deve ser armazenado como fonte editorial, artefato ou dado de execução.

### 2.4 Pacote e PRs

A consulta GitHub anterior identificou PRs abertas e histórico de trabalho do Biblr, incluindo a linha de trabalho DSS001 e Voice Lab. A fotografia retornada naquela consulta listou 7 PRs abertas. O inventário exato de números, heads e checks deve ser atualizado ao retomar a auditoria; esta página não declara que todas estejam prontas para merge.

Links canônicos:
- [Repositório Biblr](https://github.com/Mayerikson/Biblr)
- [Branches](https://github.com/Mayerikson/Biblr/branches)
- [Pull requests](https://github.com/Mayerikson/Biblr/pulls)
- [Issues](https://github.com/Mayerikson/Biblr/issues)

## 3. ICS — evidências

### 3.1 Checkout principal identificado

Caminho informado: `C:\Users\Mayerikson\intelligence-commerce-studio`

| Verificação | Resultado informado |
|---|---|
| Remote origin | `https://github.com/Mayerikson/intelligence-commerce-studio.git` |
| Branch atual | `docs/align-pilot-measurement-targets` |
| HEAD atual | `dbc1527a87f82995b02e365a2ff8aa531e176d9b` |
| main local | `152405fb465ff68aa0312476a0c69a4c1192266c` |
| origin/main armazenada localmente | `ad230e630cbe7acea7b59cdeb36fec0b3ed2c8dd` |
| main real no GitHub (`git ls-remote`) | `ed0e48b31c661e166612a4e5ea6467d5116baea1` |
| Status | branch atual sem divergência frente ao tracking configurado; patch não rastreado presente |

A branch atual contém sete arquivos de documentação com diferença em relação à `main` local, conforme `git diff --stat main...HEAD`:

- `HANDOFF.md`
- `PROJECT-STATUS.md`
- `backlog/BACKLOG.md`
- `docs/MVP-001-SCOPE.md`
- `docs/PORTFOLIO-EXECUTION-COMMITMENTS-2027.md`
- `docs/ROADMAP.md`
- `experiments/affiliate-pilot-001/EXECUTION-PLAN.md`

**Interpretação:** HEAD, main local, tracking local e main remota são quatro referências diferentes. Não usar `git pull` diretamente na branch de trabalho antes de preservar e comparar essas referências.

### 3.2 Worktrees observadas

`git worktree list --porcelain` retornou cinco worktrees:

| Caminho | HEAD | Estado |
|---|---|---|
| `C:\Users\Mayerikson\intelligence-commerce-studio` | `dbc1527a...` | branch `docs/align-pilot-measurement-targets` |
| `C:\Users\Mayerikson\ics-mvp001-win` | `cdd5441b...` | detached |
| `C:\Users\Mayerikson\ics-pr38-win` | `2851b7fb...` | detached |
| `C:\Users\Mayerikson\ics-pr40-corrections-win` | `d3ce0bfa...` | branch `feat/research-evidence-001` |
| `C:\Users\Mayerikson\ics-pr40-main-homologation` | `ad230e630...` | detached |
| `C:\Users\Mayerikson\ics-research-evidence-win` | `d663362c...` | detached |

A saída lista cinco caminhos além do checkout principal? **Não:** são cinco worktrees no total, contando o checkout principal. As pastas `ics-kokoro`, `ics-piper-poc` e `.ics-lab` não retornaram como repositórios Git independentes nos comandos fornecidos.

### 3.3 Patch local antigo

Arquivo não rastreado: `intelligence-commerce-corrections.patch`

- Tamanho informado: 11.464 bytes.
- SHA-256: `568eabfbec55abb11dba564f9d8d89ac412e984991693baae11639f3ec8a5a04`.
- `git apply --stat`: reconheceu alterações em sete arquivos.
- `git apply --check`: falhou nos sete arquivos por incompatibilidade de contexto.

**Conclusão:** preservar o patch como evidência histórica; não forçar sua aplicação. As alterações documentais devem ser comparadas semanticamente com a versão atual, e reaproveitadas apenas se ainda forem necessárias.

### 3.4 PR #87 e Issue #51 — evento posterior que precisa constar no histórico

Durante a sequência de trabalho, a branch existente da PR #87 recebeu três commits pelo GitHub:

- `cc566a4` — validação da existência da linha de resultado antes da conciliação.
- `b2f2cb9` — testes de idempotência, conflito e ausência de origem.
- `175b8e0d34237314ee38c4c26b821f8c380a9834` — inclusão de testes de servidor cloud e regressão de serviço no workflow.

A PR #87 permaneceu aberta e Draft na última verificação registrada; não houve merge nem deploy. A CI foi disparada para o SHA `175b8e0...`, mas a execução apresentou falhas e não foi homologada como verde nesta documentação. Esses commits não fazem parte da auditoria local original e devem ser avaliados separadamente antes de qualquer decisão de integração.

Issue prioritária:
- [ICS Issue #51 — Affiliate / entrega de 15 dias](https://github.com/Mayerikson/intelligence-commerce-studio/issues/51)
- [ICS PR #87 — Cloud container](https://github.com/Mayerikson/intelligence-commerce-studio/pull/87)

Links canônicos:
- [Repositório ICS](https://github.com/Mayerikson/intelligence-commerce-studio)
- [Branches](https://github.com/Mayerikson/intelligence-commerce-studio/branches)
- [Pull requests](https://github.com/Mayerikson/intelligence-commerce-studio/pulls)
- [Issues](https://github.com/Mayerikson/intelligence-commerce-studio/issues)

## 4. O que está confirmado e o que não está

| Afirmação | Estado | Base |
|---|---|---|
| Biblr local e main remota tinham SHA diferentes | CONFIRMADO | Saída CMD: `rev-parse HEAD` e `git ls-remote origin refs/heads/main` |
| Tracking `origin/main` do Biblr estava desatualizado | CONFIRMADO | SHA local `a9f2169...` vs servidor `fbc1820...` |
| Arquivos DSS001 existem no checkout Downloads | CONFIRMADO | `dir /s /b` e hashes SHA-256 fornecidos |
| Arquivos DSS001 são ignorados por `workspace/` | CONFIRMADO | `git check-ignore -v` |
| Checkout Downloads é a mesma raiz Git de `C:\Users\Mayerikson\Biblr` | NÃO VERIFICADO | Faltam remote/HEAD/status do checkout Downloads |
| ICS possui cinco worktrees | CONFIRMADO | `git worktree list --porcelain` |
| Main remota ICS difere da main local e do tracking local | CONFIRMADO | hashes CMD e `git ls-remote` |
| Patch antigo pode ser aplicado à branch atual | REFUTADO | `git apply --check` falhou em sete arquivos |
| Todas as alterações locais ICS estão preservadas em remoto | NÃO VERIFICADO | Falta comparação pós-fetch por worktree e branch |
| A PR #87 está homologada | NÃO | CI do SHA registrado não foi aprovado integralmente |
| Repositórios Biblr e ICS foram sincronizados nesta etapa | NÃO | Nenhum fetch/pull/push/reset foi executado como parte desta consolidação |

## 5. Plano seguro de reconciliação local × remoto

Executar somente em etapa posterior, checkout por checkout, com autorização e backup:

1. Registrar novamente `git rev-parse --show-toplevel`, `git remote -v`, `git status --porcelain=v2 --branch`, `git branch -vv`, `git worktree list --porcelain` e `git log --oneline --decorate -10`.
2. Fazer cópia de segurança dos diretórios e patches locais relevantes, incluindo arquivos ignorados que não estejam no Git.
3. Executar `git fetch origin --prune` somente após confirmar o remoto e a cópia de segurança; fetch atualiza referências remotas locais, não integra alterações à branch de trabalho.
4. Comparar cada branch local com a referência remota real usando `git rev-list --left-right --count branch...origin/branch`, `git log --left-right` e `git diff --stat`.
5. Classificar cada checkout como: igual, local à frente, remoto à frente, divergente, dirty, detached ou sem upstream.
6. Não usar `reset --hard`, `clean -fdx`, rebase, merge ou cherry-pick em lote. Para cada divergência, decidir preservação e integração individualmente.
7. Conferir workflows e checks no SHA exato antes de considerar PR pronta.

### CMD de coleta inicial (somente leitura)

```bat
git rev-parse --show-toplevel
git remote -v
git branch --show-current
git rev-parse HEAD
git rev-parse main
git rev-parse origin/main
git ls-remote origin refs/heads/main
git status --porcelain=v2 --branch
git branch -vv
git worktree list --porcelain
git log -10 --oneline --decorate
```

O comando `git fetch` é uma etapa posterior de atualização das referências; não faz parte da coleta read-only estrita acima.

## 6. Próxima sequência de trabalho

1. Concluir a coleta faltante do checkout Biblr em Downloads e identificar sua relação com `C:\Users\Mayerikson\Biblr`.
2. Fazer fetch controlado e comparação detalhada de Biblr, preservando DSS001 e demais arquivos ignorados.
3. Fazer fetch controlado nas cinco worktrees ICS e classificar cada uma, sem integrar branches automaticamente.
4. Registrar um plano de sincronização individual com os SHAs exatos e backups.
5. Só depois da reconciliação, retornar à entrega prioritária ICS Issue #51. A auditoria não reinicia nem substitui o roadmap de 15 dias.

## 7. Limites desta página

- Esta página consolida evidências fornecidas e leituras remotas anteriores; não substitui a nova coleta local.
- Os dados locais são provenientes de saídas CMD compartilhadas no chat, não de acesso direto a este computador.
- Não foram executados testes locais nesta etapa.
- Não foram alterados os repositórios Biblr ou ICS.
- Não foi feito merge, deploy, publicação, alteração de banco ou operação externa.
- A página central no AVP é um índice de auditoria; Biblr e ICS continuam sendo os repositórios canônicos de código, issues e PRs.
