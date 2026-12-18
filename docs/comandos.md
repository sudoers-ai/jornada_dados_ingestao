# Os comandos, por baixo

> ⬅️ [README principal](../README.md)

Todo `make` é um atalho para um comando `docker`. O que cada um faz:

| `make` | Por baixo |
|---|---|
| `make verificar` | confere Docker, Compose, a porta e a memória (não sobe nada) |
| `make instalar` | baixa as imagens da família (`docker compose pull`); não sobe nada |
| `make subir` | `docker compose up -d`, espera ficar pronto e mostra o endereço |
| `make status` | o estado dos containers e o seu placar na trilha |
| `make coletar e=N` | roda `coleta/etapaN_*.py` dentro do container `coletor` |
| `make conferir e=N` | roda `liga.conferir` para a etapa N (ou todas) |
| `make gabarito e=N` | roda `gabarito/etapaN_*.py` por você |
| `make progresso` | o seu placar (`liga.progresso`) |
| `make rodar f=ARQ` | roda um arquivo `.py` no container (ex.: `chamados/j1.py`) |
| `make cenario c=j1` | abre um chamado (`c=0` desfaz os abertos) |
| `make dica c=j1` | a próxima dica de um chamado |
| `make cenarios` | lista os chamados |
| `make derruba` | `docker compose down` (mantém a sua coleta) |
| `make limpar` | apaga os containers deste projeto (a coleta em `dados/` fica) |
| `make logs s=loja` | segue os logs de um serviço |
| `make consertar` | recria os containers sem apagar nada |
| `make diagnostico` | junta tudo para o instrutor te ajudar |

Onde ficam as coisas:

* `coleta/` — os **seus** coletores (a trilha)
* `gabarito/` — os coletores de referência
* `dados/coleta.db` — a sua coleta (fora do git)
* `loja/` — a loja falsa (não precisa mexer)
* `liga/` — as ferramentas da disciplina

## A família de imagens e o momento

As imagens vêm travadas em `liga.versao` (`FAMILIA` e `MOMENTO`). Você não constrói nada:

| `make` | Por baixo |
|---|---|
| `make instalar` | baixa as imagens da família fixadas em `liga.versao` |
| `make atualizar` | troca para a versão nova de `liga.versao` (recusa com chamado aberto) |
| `make conferir-momento` | confere que o catálogo carregado é o momento esperado |
| `make restaurar-momento` | devolve o momento ao estado de fábrica |

O catálogo da loja (os 200 produtos) é o **momento** congelado da Liga; a loja só
lê, nunca altera. A primeira subida grava `.liga.lock` com a versão instalada,
que continua valendo mesmo depois de um `git pull`: só `make atualizar` troca.
