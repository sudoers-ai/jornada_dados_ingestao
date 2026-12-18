**Dica 2: o que está errado.** O coletor dispara as páginas uma atrás da outra,
sem esperar. Quando leva um 429, ele faz `d.get("itens", [])` e segue - ou seja,
aquela página (10 produtos) se perde. Por isso faltam produtos e sobram recusas.
