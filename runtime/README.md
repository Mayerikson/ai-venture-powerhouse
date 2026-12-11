# AVC Runtime Foundation 001

Fundacao local do AI Venture Coordinator.

## Entregas
- API FastAPI local.
- Registro de Biblr, PIA e ICS, marcados como `NOT_CONNECTED`.
- Policy Engine: `ALLOW`, `REQUIRE_APPROVAL`, `DENY`.
- Registro de tarefas e aprovacoes vinculadas ao digest exato.
- Auditoria SQLite encadeada por hash.
- API key obrigatoria para rotas `/v1/*`.
- Testes automatizados.

## Limites desta fase
Nao conecta GitHub, Biblr, PIA ou ICS. Nao executa tarefas externas. Aprovar significa registrar uma aprovacao, nao executar. Nenhuma branch, issue, PR, merge, deploy, publicacao, compra ou mensagem sera criada. O servidor escuta somente `127.0.0.1`.

## CMD
Execute nesta pasta:
```cmd
setup.cmd
test.cmd
run.cmd
```

API: http://127.0.0.1:8787  
Swagger: http://127.0.0.1:8787/docs  
Health: http://127.0.0.1:8787/health

O `run.cmd` gera uma chave aleatoria para a sessao, mostra-a no terminal e nao a grava em arquivo. Todas as rotas `/v1/*` exigem `X-AVC-API-Key`.

Banco local: `data/avc.sqlite3` (ignorado pelo Git).
