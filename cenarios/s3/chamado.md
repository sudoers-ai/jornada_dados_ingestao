# A pagina mudou de novo, e ninguem viu

**De:** Renata, da Diretoria

> Mes passado a loja mexeu no layout de algumas paginas, o coletor gravou preco 0
> nelas e o dado errado chegou aqui na diretoria sem ninguem perceber. Nao quero
> que se repita. Da proxima vez que uma pagina mudar, prefiro ficar sem aquele
> punhado de produtos do que publicar preco errado - e quero ser avisada de quais
> paginas mudaram. O coletor e o chamados/s3.py; ele le o layout novo (/v2).

**Esta resolvido quando:** a coleta entrega os produtos cujas paginas estao
normais, com o preco certo, NAO grava preco zerado para nenhum, e deixa separada
uma lista das paginas que mudaram de layout (em chamado_s3_mudou), para alguem
olhar antes de publicar. Sao 12 paginas que trocaram o preco de lugar.

## Como resolver

1. Rode e veja o estrago: `make rodar f=chamados/s3.py`
2. Decida o que fazer quando o preco nao estiver onde o coletor espera: adivinhar
   nao vale; o certo e nao gravar e avisar.
3. Conserte o chamados/s3.py e rode de novo.
4. Confira: `make conferir c=s3`
