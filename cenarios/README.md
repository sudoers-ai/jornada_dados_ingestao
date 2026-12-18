# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o coletor do aluno, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do coletor), o mesmo desenho do
`jornada_dados_modelagem_ds`. Um pré-requisito que falta vira `Recusa("o que fazer")`. O estado fica em
`.cenarios.json` e em `dados/chamados.db`, os dois fora do git. As tabelas de cada chamado começam com
`chamado_<c>` (a trilha não as toca: ela grava em `dados/coleta.db`).

## As regras

* **Nenhum atalho resolve.** O `make gabarito` e a trilha não fecham chamado: cada um usa a sua própria tabela.
* **Só vale com o chamado aberto:** o `conferir` recusa quando o problema não foi criado.
* **A conferência refaz a conta** contra a loja, por números exatos.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os nove chamados

| | O chamado | O que há por trás | Está resolvido quando |
|---|---|---|---|
| 🟢 j1 | "Faltam produtos na coleta" | a paginação para uma página antes do fim | a coleta traz todos, sem repetir |
| 🟢 j2 | "O painel de preços parou de somar" | o preço foi gravado como texto ("R$ ...") | o preço é número e bate com a loja |
| 🟢 j3 | "A categoria veio em branco" | o seletor da categoria está errado (`.cat`) | toda categoria preenchida e certa |
| 🟡 p1 | _a construir (etapa B)_ | | |
| 🟡 p2 | _a construir (etapa B)_ | | |
| 🟡 p3 | _a construir (etapa B)_ | | |
| 🔴 s1 | _a construir (etapa B)_ | | |
| 🔴 s2 | _a construir (etapa B)_ | | |
| 🔴 s3 | _a construir (etapa B)_ | | |

O Júnior está pronto; o Pleno ("Todos os preços vieram zerados") e o Sênior ("O parceiro bloqueou o nosso
robô") vêm na etapa B, no mesmo formato. Cada um dos nove é uma pasta `cenarios/<c>/` com os quatro arquivos
acima e três dicas.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa; PASTA/<c>.erradaN.py reprova
```

O teste guarda e devolve o estado do aluno, e falha se o `desfazer` deixar alguma tabela de chamado para trás.
