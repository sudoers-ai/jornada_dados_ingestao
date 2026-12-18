**Dica 2: o que está errado.** O crawler guarda `select_one(".preco").get_text()`
direto, ou seja, o texto inteiro da página. Falta transformar esse texto em
número antes de gravar.
