**Dica 3: como resolver.** Corrija o caminho para `/produto/%d` e confira o
status da resposta (por exemplo `resposta.raise_for_status()`), para um 404 virar
erro em vez de preco zerado. Rode de novo: os precos devem bater com a loja.
