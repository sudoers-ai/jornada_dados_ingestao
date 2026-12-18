**Dica 2: o que está errado.** No layout novo, algumas páginas tiraram o preço de
`<span class="preco">` e puseram em `<span class="valor">`. O coletor só procura
`.preco`; onde o preço mudou de lugar, `select_one(".preco")` devolve None e o
preço vira 0.
