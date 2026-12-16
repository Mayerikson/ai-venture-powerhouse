# Reconciliação Git local × GitHub — Biblr, ICS, PIA e AVP
**Data de corte:** 16/12/2026  
**Repositório central desta documentação:** [AI Venture Powerhouse](https://github.com/Mayerikson/ai-venture-powerhouse)  
**Escopo desta página:** auditoria consolidada dos quatro repositórios — Biblr, ICS, PIA e AVP. A coleta local foi fornecida pelo usuário via CMD; as consultas de branches, PRs e comparações remotas foram realizadas no GitHub.  
**Natureza:** consolidação das evidências já coletadas no chat/CMD e consultas read-only ao GitHub. Não é uma declaração de sincronização concluída.

## 1. Resumo executivo

A auditoria encontrou divergências reais entre referências Git locais e os heads remotos do GitHub. O principal risco é confiar em `origin/main` local sem atualizá-la: em ambos os casos há evidência de que a referência de tracking local não representava o head real no servidor no momento da coleta.

**Nenhum dos quatro repositórios de projeto foi sincronizado nesta etapa.** Foi executado `git fetch origin` no checkout central AVP para atualizar referências remotas locais; isso não integrou alterações à branch de trabalho. Não foram executados pull, reset, rebase, checkout, push, merge ou limpeza local. A documentação central está sendo corrigida nesta branch de auditoria; os repositórios Biblr, ICS e PIA permanecem sem operações de integração nesta etapa.

| Projeto | Evidência local | Head remoto consultado | Diagnóstico |
|---|---|---|---|
| Biblr | `C:\Users\Mayerikson\Biblr`: HEAD/main e origin/main local em `a9f2169` | `main` real: `fbc1820` | Referência local atrasada em relação ao servidor; divergência confirmada |
| ICS | HEAD em `dbc1527`; main local `152405f`; origin/main local `ad230e6` | `main` real: `ed0e48b` | Três referências distintas; tracking local não confiável como prova do head remoto |
| PIA | HEAD da branch `docs/pia-s3-spec-and-validation` em `d5b3acd`; main local `c9b3c0b` | `main` real: `6100d01` | Main local 8 commits atrás; branch atual 7 commits atrás; nove heads locais comparados e iguais aos remotos |
| AVP | HEAD da branch `docs/pia-supervisor-registry` em `46b8db8`; main local `c7f1291` | `main` real: `4447011` | Main local 70 commits atrás; branch atual 69 commits atrás; commit da branch já incorporado ao histórico remoto. Branch de auditoria central `85f9278` está 1 commit à frente da main remota |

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

`git worktree list --porcelain` retornou seis worktrees no total, contando o checkout principal:

| Caminho | HEAD | Estado |
|---|---|---|
| `C:\Users\Mayerikson\intelligence-commerce-studio` | `dbc1527a...` | branch `docs/align-pilot-measurement-targets` |
| `C:\Users\Mayerikson\ics-mvp001-win` | `cdd5441b...` | detached |
| `C:\Users\Mayerikson\ics-pr38-win` | `2851b7fb...` | detached |
| `C:\Users\Mayerikson\ics-pr40-corrections-win` | `d3ce0bfa...` | branch `feat/research-evidence-001` |
| `C:\Users\Mayerikson\ics-pr40-main-homologation` | `ad230e630...` | detached |
| `C:\Users\Mayerikson\ics-research-evidence-win` | `d663362c...` | detached |

A listagem contém seis caminhos no total, incluindo o checkout principal. Portanto, a contagem correta é **seis worktrees**, não cinco. As pastas `ics-kokoro`, `ics-piper-poc` e `.ics-lab` não retornaram como repositórios Git independentes nos comandos fornecidos.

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

## 4. PIA — evidências locais e remotas

### 4.1 Checkout e referências

Caminho informado: `C:\\Users\\Mayerikson\\Portfolio-Intelligence-Agent`

| Verificação | Resultado |
|---|---|
| Remote origin | `https://github.com/Mayerikson/Portfolio-Intelligence-Agent.git` |
| Branch atual | `docs/pia-s3-spec-and-validation` |
| HEAD local | `d5b3acddf05b9b49cd4ed563048a0527adc395f6` |
| main local | `c9b3c0bed169c71e25f2a34ad2ce1c079ce64705` |
| origin/main local | `c9b3c0bed169c71e25f2a34ad2ce1c079ce64705` |
| main real no GitHub | `6100d0197c173f88d5abf1a23daedfaeef5ff42c` |
| Status local | Limpo; upstream indica `+0 -0` contra tracking local |
| Worktrees | Uma |

Comparações GitHub: a `main` local está 8 commits atrás da `main` remota; a branch atual está 7 commits atrás da `main` remota. O commit `d5b3acd` já foi incorporado ao histórico remoto pela PR #37. Portanto, a branch atual não contém commits exclusivos em relação à `main` remota.

### 4.2 Branches locais

Foram identificadas nove branches locais. Os nove SHAs locais foram comparados diretamente com os respectivos heads remotos, e todos coincidem exatamente:

| Branch | SHA local e remoto | Resultado |
|---|---|---|
| `docs/pia-adr-011-supervisor-role` | `4011b6959571e85656a25547bfccf1ce8a5fb130` | Igual |
| `docs/pia-s1-19-identity-gate` | `8964c126feb2e5b6f7daaf44c641ecc46083f03d` | Igual |
| `docs/pia-s3-spec-and-validation` | `d5b3acddf05b9b49cd4ed563048a0527adc395f6` | Igual |
| `feat/pia-s1-20-auth-session` | `6bb9934559e50834be6c1300d0fece6465238884` | Igual |
| `feat/pia-s1-21-policy-layer` | `6fa4a06dbe0cf4725b41d0d121f60cf1d65a271c` | Igual |
| `feat/pia-s1-22-audit-trail` | `145351359e427b887aafe83bcb01c0e2160f33c6` | Igual |
| `feat/pia-s2-23-catalog` | `ade0fe0767e21cc0cdcfd2beb6daa9fe1f64550b` | Igual |
| `fix/pia-s0-hardening-18` | `c4026a5869d0f01340998ac79a28d05662e6d22b` | Igual |
| `fix/pia-test-typing` | `988a80e793c3edddd192fa8e029490d0cfd92538` | Igual |

**Conclusão:** as nove branches locais verificadas estão publicadas no GitHub e seus heads coincidem. A pendência é a referência `main` local desatualizada, não a republicação dessas branches.

### 4.3 PRs e Issues

Na consulta realizada foram identificadas quatro PRs abertas: #34, #40, #41 e #42. A #41 e a #42 estavam em Draft; a #41 contém o trabalho de hardening PostgreSQL e auditoria S0–S2, com homologação PostgreSQL ainda pendente segundo a evidência de CI examinada anteriormente. A consulta retornou zero Issues abertas naquele momento.

Links: [PIA](https://github.com/Mayerikson/Portfolio-Intelligence-Agent), [PRs](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/pulls), [Issues](https://github.com/Mayerikson/Portfolio-Intelligence-Agent/issues).

## 5. AVP — evidências locais e remotas

### 5.1 Checkout e referências

Caminho informado: `C:\\Users\\Mayerikson\\ai-venture-powerhouse`

| Verificação | Resultado |
|---|---|
| Remote origin | `https://github.com/Mayerikson/ai-venture-powerhouse.git` |
| Branch atual | `docs/pia-supervisor-registry` |
| HEAD local | `46b8db83d0e8a6d349ac368635611527c582994b` |
| main local | `c7f1291287da4075ad1ab4b8e55168d5023f0161` |
| origin/main local | `c7f1291287da4075ad1ab4b8e55168d5023f0161` |
| main real no GitHub | `4447011a99cc1465d287eb37353468136ff3e90a` |
| Status local | Limpo; upstream indica `+0 -0` contra tracking local |
| Worktrees | Uma |

Comparações GitHub: a `main` local está 70 commits atrás da `main` remota; a branch atual está 69 commits atrás da `main` remota. Ambas são ancestrais da `main` remota e não possuem commits exclusivos em relação a ela. A branch `docs/pia-supervisor-registry` também foi conferida diretamente: seu head remoto é exatamente `46b8db83d0e8a6d349ac368635611527c582994b`.

A comparação local `main...HEAD` retornou `0 1`: a branch atual tem um commit além da `main` local, alterando `agent-registry/PIA-SUPERVISOR.md`. Esse commit corresponde à PR #6, já mesclada em 12/12/2026, e está contido no histórico remoto atual.

### 5.2 Branches e PRs

Foram identificadas duas branches locais (`main` e `docs/pia-supervisor-registry`) e 22 branches remotas na consulta. Portanto, o inventário local não contém todas as branches existentes no servidor; isso não significa perda, pois as branches remotas permanecem no GitHub.

PRs consultadas:

| PR | Assunto | Estado observado |
|---|---|---|
| #6 | Registro do supervisor PIA | Mesclada |
| #17 | Governança e foco de execução | Mesclada |
| #21 | Auditoria Biblr + ICS | Mesclada em 16/12/2026 |
| #11 | Continuidade da Fase 7 | Aberta |
| #12 | Realinhamento de prioridades 2027 | Aberta |

A consulta retornou zero Issues abertas naquele momento. Links: [AVP](https://github.com/Mayerikson/ai-venture-powerhouse), [Branches](https://github.com/Mayerikson/ai-venture-powerhouse/branches), [PRs](https://github.com/Mayerikson/ai-venture-powerhouse/pulls), [Issues](https://github.com/Mayerikson/ai-venture-powerhouse/issues).

## 6. O que está confirmado e o que não está

| Afirmação | Estado | Base |
|---|---|---|
| Biblr local e main remota tinham SHA diferentes | CONFIRMADO | Saída CMD: `rev-parse HEAD` e `git ls-remote origin refs/heads/main` |
| Tracking `origin/main` do Biblr estava desatualizado | CONFIRMADO | SHA local `a9f2169...` vs servidor `fbc1820...` |
| Arquivos DSS001 existem no checkout Downloads | CONFIRMADO | `dir /s /b` e hashes SHA-256 fornecidos |
| Arquivos DSS001 são ignorados por `workspace/` | CONFIRMADO | `git check-ignore -v` |
| Checkout Downloads é a mesma raiz Git de `C:\Users\Mayerikson\Biblr` | NÃO VERIFICADO | Faltam remote/HEAD/status do checkout Downloads |
| ICS possui seis worktrees no total, incluindo o checkout principal | CONFIRMADO | A tabela de `git worktree list --porcelain` contém seis caminhos distintos |
| Main remota ICS difere da main local e do tracking local | CONFIRMADO | hashes CMD e `git ls-remote` |
| Patch antigo pode ser aplicado à branch atual | REFUTADO | `git apply --check` falhou em sete arquivos |
| Todas as alterações locais ICS estão preservadas em remoto | NÃO VERIFICADO | Falta comparação pós-fetch por worktree e branch |
| A PR #87 está homologada | NÃO | CI do SHA registrado não foi aprovado integralmente |
| Repositórios Biblr e ICS foram sincronizados nesta etapa | NÃO | Nenhum fetch/pull/push/reset foi executado como parte desta consolidação |

## 7. Plano seguro de reconciliação local × remoto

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

## 8. Próxima sequência de trabalho

1. Concluir a coleta faltante do checkout Biblr em Downloads e identificar sua relação com `C:\Users\Mayerikson\Biblr`.
2. Fazer fetch controlado e comparação detalhada de Biblr, preservando DSS001 e demais arquivos ignorados.
3. Fazer fetch controlado no repositório ICS e inspecionar individualmente as seis worktrees; classificar cada uma, sem integrar branches automaticamente.
4. No PIA, fazer fetch controlado e comparar cada branch local com seu head remoto. As nove branches identificadas tiveram SHAs coincidentes na coleta anterior, mas a main local estava desatualizada. No AVP, o fetch já foi executado; revisar a main e as branches locais/remotas com base nas referências atualizadas.
5. Registrar um plano de sincronização individual com os SHAs exatos e backups. Não usar `reset --hard`, `clean -fdx`, rebase ou merge em lote.
6. Só depois da reconciliação, retornar à entrega prioritária ICS Issue #51. A auditoria não reinicia nem substitui o roadmap de 15 dias.

## 9. Limites desta página

- Esta página consolida evidências fornecidas e leituras remotas feitas em 16/12/2026; não substitui uma nova coleta caso haja commits posteriores.
- Os dados locais são provenientes de saídas CMD compartilhadas no chat, não de acesso direto a este computador.
- Não foram executados testes locais nesta etapa.
- Não foram alterados os repositórios de código Biblr, ICS ou PIA durante a consolidação documental. No AVP, a documentação central é versionada separadamente; esta revisão ocorre exclusivamente na branch de auditoria.
- Não foi feito merge, deploy, publicação, alteração de banco ou operação externa.
- A página central no AVP é o índice de auditoria; cada projeto continua com seu próprio repositório canônico de código, issues e PRs.
