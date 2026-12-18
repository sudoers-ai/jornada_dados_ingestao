# A coleta da madrugada está insustentável

**De:** Bianca, de Dados & BI

> A carga que monta o catálogo todo dia de madrugada está demorando cada vez mais:
> ela abre a ficha de cada um dos produtos, um por um. São centenas de pedidos à
> loja por noite, para quase nada mudar de um dia para o outro. Dá para trazer o
> mesmo resultado com muito menos pedido? O coletor é o chamados/s2.py.

**Está resolvido quando:** o catálogo de hoje vem igualzinho ao da loja (todos os
produtos, com o preço certo), mas a coleta faz no máximo 20 pedidos à loja - e o
coletor registra quantos pedidos fez.

## Como resolver

1. Rode e veja quantos pedidos a carga faz: `make rodar f=chamados/s2.py`
2. Pense no que muda de um dia para o outro e no que a loja já entrega pronto
   (/api/catalogo-de-ontem e /api/alteracoes).
3. Conserte o chamados/s2.py, começando com reiniciar_loja(), e rode de novo.
4. Confira: `make conferir c=s2`
