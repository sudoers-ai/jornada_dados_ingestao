# A página mudou de novo, e ninguém viu

**De:** Teresa, diretora de Operações

> Mês passado a loja mexeu no layout de algumas páginas, o coletor gravou preço 0
> nelas e o dado errado chegou aqui na diretoria sem ninguém perceber. Não quero
> que se repita. Da próxima vez que uma página mudar, prefiro ficar sem aquele
> punhado de produtos do que publicar preço errado - e quero ser avisada de quais
> páginas mudaram. O coletor é o chamados/s3.py; ele lê o layout novo (/v2).

**Está resolvido quando:** a coleta entrega os produtos cujas páginas estão
normais, com o preço certo, NÃO grava preço zerado para nenhum, e deixa separada
uma lista das páginas que mudaram de layout (em chamado_s3_mudou), para alguém
olhar antes de publicar. São 12 páginas que trocaram o preço de lugar.

## Como resolver

1. Rode e veja o estrago: `make rodar f=chamados/s3.py`
2. Decida o que fazer quando o preço não estiver onde o coletor espera: adivinhar
   não vale; o certo é não gravar e avisar.
3. Conserte o chamados/s3.py e rode de novo.
4. Confira: `make conferir c=s3`
