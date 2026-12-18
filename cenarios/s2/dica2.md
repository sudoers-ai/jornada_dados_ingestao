**Dica 2: o que está errado.** A carga é "full": refaz o catálogo inteiro toda
noite. A loja já entrega o catálogo de ontem pronto (/api/catalogo-de-ontem, um
pedido) e a lista do que mudou (/api/alteracoes, outro pedido). Com os dois dá
para montar o de hoje com pouquíssimos pedidos.
