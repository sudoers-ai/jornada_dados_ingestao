**Dica 2: o que esta errado.** O coletor pede `/produtos/{id}` (plural), mas a
pagina de um produto e `/produto/{id}` (singular). Todo pedido volta 404; sem o
elemento `.preco` na resposta, o coletor grava 0 - e, como nao olha o status,
ninguem percebe.
