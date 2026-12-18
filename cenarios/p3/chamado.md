# O reajuste de hoje nao apareceu no painel

**De:** Rui, de BI

> Hoje de manha varios produtos tiveram reajuste de preco, mas o painel ainda
> mostra o valor de ontem para eles. Os outros estao certos. A carga que monta o
> catalogo e o chamados/p3.py.

**Esta resolvido quando:** o preco de todo produto bate com o da loja de hoje,
sem nenhum congelado no valor de ontem.

## Como resolver

1. Rode e compare com a loja: `make rodar f=chamados/p3.py`
2. Veja de onde a carga tira os precos e o que ela deixa de aplicar. Conserte o
   chamados/p3.py e rode de novo.
3. Confira: `make conferir c=p3`
