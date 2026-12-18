**Dica 2: o que está errado.** O coletor pede `/produtos/{id}` (plural), mas a
página de um produto é `/produto/{id}` (singular). Todo pedido volta 404; sem o
elemento `.preco` na resposta, o coletor grava 0 - e, como não olha o status,
ninguém percebe.
