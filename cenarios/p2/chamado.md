# A pagina mudou e os precos sumiram

**De:** Marina, do time de Catalogo

> A loja migrou para um layout novo (as paginas em /v2) e pedimos para o coletor
> passar a ler de la. Deu certo para quase tudo, mas uns 12 produtos vieram com
> preco 0. Nome e categoria desses mesmos produtos vieram certos. O coletor e o
> chamados/p2.py.

**Esta resolvido quando:** todo produto vem com o preco certo da loja, sem
nenhum zerado, lendo as paginas do layout novo.

## Como resolver

1. Rode e veja quantos vem zerados: `make rodar f=chamados/p2.py`
2. Compare a pagina de um produto que veio certo com a de um que veio zerado, no
   layout novo. Conserte o chamados/p2.py e rode de novo.
3. Confira: `make conferir c=p2`
