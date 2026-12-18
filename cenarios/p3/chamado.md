# O reajuste de hoje não apareceu no painel

**De:** Bianca, de Dados & BI

> Hoje de manhã vários produtos tiveram reajuste de preço, mas o painel ainda
> mostra o valor de ontem para eles. Os outros estão certos. A carga que monta o
> catálogo é o chamados/p3.py.

**Está resolvido quando:** o preço de todo produto bate com o da loja de hoje,
sem nenhum congelado no valor de ontem.

## Como resolver

1. Rode e compare com a loja: `make rodar f=chamados/p3.py`
2. Veja de onde a carga tira os preços e o que ela deixa de aplicar. Conserte o
   chamados/p3.py e rode de novo.
3. Confira: `make conferir c=p3`
