**Dica 2: o que esta errado.** O crawler guarda `select_one(".preco").get_text()`
direto, ou seja, o texto inteiro da pagina. Falta transformar esse texto em
numero antes de gravar.
