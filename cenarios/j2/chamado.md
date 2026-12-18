# O painel de precos parou de somar

**De:** Rui, de BI

> Depois que ligamos a coleta das paginas de produto, o painel de precos parou de
> somar: ele reclama que o preco nao e um numero. O script e o chamados/j2.py.

**Esta resolvido quando:** o preco de cada produto e um numero (nao um texto),
e bate com o da loja.

## Como resolver

1. Rode: `make rodar f=chamados/j2.py`
2. Olhe como o preco foi gravado, conserte o chamados/j2.py e rode de novo.
3. Confira: `make conferir c=j2`
