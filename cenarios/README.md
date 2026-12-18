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
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os nove chamados

| | O chamado | Quem pediu |
|---|---|---|
| 🟢 j1 | "Faltam produtos na coleta" | Gabriela, de Governança |
| 🟢 j2 | "O painel de preços parou de somar" | Bianca, de Dados & BI |
| 🟢 j3 | "A categoria veio em branco" | Gabriela, de Governança |
| 🟡 p1 | "Todos os preços vieram zerados" | Bianca, de Dados & BI |
| 🟡 p2 | "A página mudou e os preços sumiram" | Gabriela, de Governança |
| 🟡 p3 | "O reajuste de hoje não apareceu no painel" | Bianca, de Dados & BI |
| 🔴 s1 | "O parceiro bloqueou o nosso robô" | Gabriela, de Governança |
| 🔴 s2 | "A coleta da madrugada está insustentável" | Bianca, de Dados & BI |
| 🔴 s3 | "A página mudou de novo, e ninguém viu" | Teresa, diretora de Operações |

Os nove chamados estão prontos, no mesmo formato. Cada um é uma pasta `cenarios/<c>/` com os quatro arquivos
acima e três dicas. O Júnior pede o conserto; o Pleno pede o diagnóstico; o Sênior pede uma decisão e um
número. Os chamados s1 e s2 começam a coleta com `reiniciar_loja()` e guardam o que a loja contou numa
tabela `chamado_<c>_exec`.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa; PASTA/<c>.erradaN.py reprova
```

O teste guarda e devolve o estado do aluno, e falha se o `desfazer` deixar alguma tabela de chamado para trás.
