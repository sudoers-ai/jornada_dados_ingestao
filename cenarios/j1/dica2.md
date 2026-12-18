**Dica 2: o que está errado.** Olhe o `range(2, paginas)` no laço. Em Python,
`range(2, paginas)` vai até `paginas - 1`: a última página fica de fora. Por isso
faltam os produtos do fim do catálogo.
