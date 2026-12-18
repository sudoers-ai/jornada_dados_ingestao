**Dica 2: o que esta errado.** O crawler procura `select_one(".cat")`, mas na
pagina a categoria esta em `<p class="categoria">`. Como `.cat` nao existe,
`select_one` devolve None, e a categoria fica vazia.
