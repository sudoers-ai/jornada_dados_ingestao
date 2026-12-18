**Dica 3: como resolver.** Corrija o caminho para `/produto/%d` e confira o
status da resposta (por exemplo `resposta.raise_for_status()`), para um 404 virar
erro em vez de preço zerado. Rode de novo: os preços devem bater com a loja.
