# A página mudou e os preços sumiram

**De:** Marina, do time de Catálogo

> A loja migrou para um layout novo (as páginas em /v2) e pedimos para o coletor
> passar a ler de lá. Deu certo para quase tudo, mas uns 12 produtos vieram com
> preço 0. Nome e categoria desses mesmos produtos vieram certos. O coletor é o
> chamados/p2.py.

**Está resolvido quando:** todo produto vem com o preço certo da loja, sem
nenhum zerado, lendo as páginas do layout novo.

## Como resolver

1. Rode e veja quantos vêm zerados: `make rodar f=chamados/p2.py`
2. Compare a página de um produto que veio certo com a de um que veio zerado, no
   layout novo. Conserte o chamados/p2.py e rode de novo.
3. Confira: `make conferir c=p2`
