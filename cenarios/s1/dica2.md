**Dica 2: o que esta errado.** O coletor dispara as paginas uma atras da outra,
sem esperar. Quando leva um 429, ele faz `d.get("itens", [])` e segue - ou seja,
aquela pagina (10 produtos) se perde. Por isso faltam produtos e sobram recusas.
