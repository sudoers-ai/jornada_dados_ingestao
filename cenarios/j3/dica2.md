**Dica 2: o que está errado.** O crawler procura `select_one(".cat")`, mas na
página a categoria está em `<p class="categoria">`. Como `.cat` não existe,
`select_one` devolve None, e a categoria fica vazia.
