**Dica 2: o que esta errado.** No layout novo, algumas paginas tiraram o preco de
`<span class="preco">` e puseram em `<span class="valor">`. O coletor so procura
`.preco`; onde o preco mudou de lugar, `select_one(".preco")` devolve None e o
preco vira 0.
