# A coleta da madrugada esta insustentavel

**De:** Rui, de BI

> A carga que monta o catalogo todo dia de madrugada esta demorando cada vez mais:
> ela abre a ficha de cada um dos produtos, um por um. Sao centenas de pedidos a
> loja por noite, para quase nada mudar de um dia para o outro. Da para trazer o
> mesmo resultado com muito menos pedido? O coletor e o chamados/s2.py.

**Esta resolvido quando:** o catalogo de hoje vem igualzinho ao da loja (todos os
produtos, com o preco certo), mas a coleta faz no maximo 20 pedidos a loja - e o
coletor registra quantos pedidos fez.

## Como resolver

1. Rode e veja quantos pedidos a carga faz: `make rodar f=chamados/s2.py`
2. Pense no que muda de um dia para o outro e no que a loja ja entrega pronto
   (/api/catalogo-de-ontem e /api/alteracoes).
3. Conserte o chamados/s2.py, comecando com reiniciar_loja(), e rode de novo.
4. Confira: `make conferir c=s2`
