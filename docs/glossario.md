# Glossário

> ⬅️ [README principal](../README.md)

**HTTP** — a língua da web. O coletor faz um *pedido* (GET) a um endereço, e o
servidor responde com um *código de status* e um *corpo*.

**Código de status** — o número da resposta. `200` é "deu certo", `404` "não
existe", `429` "pedidos demais", `500` "erro no servidor".

**API** — um endereço feito para máquinas, que responde em dados estruturados
(aqui, JSON), em vez de página para humano.

**JSON** — um jeito de escrever dados que vira dicionário/lista em Python.

**Paginação** — a fonte não entrega tudo de uma vez: devolve em páginas. O coletor
passa por todas.

**Crawler** — o programa que segue links e lê páginas HTML para extrair dados.

**HTML** — o código das páginas feitas para humano ler. O **BeautifulSoup** acha os
pedaços (`select_one(".preco")`).

**robots.txt** — o arquivo em que o site diz o que pode ser coletado e em que
ritmo (`Crawl-delay`).

**429 / Retry-After** — o servidor recusou por excesso de pedidos e diz quanto
esperar antes de tentar de novo.

**Retentativa (retry)** — tentar de novo um pedido que falhou por um motivo
passageiro, esperando um pouco entre as tentativas.

**Proveniência** — de onde o dado veio: a URL, a hora da coleta e a versão do
coletor. Permite voltar à fonte.

**Coleta incremental** — trazer só o que mudou desde a última vez, em vez de tudo.

**Determinístico** — dá sempre o mesmo resultado. A loja da Liga é assim: os
mesmos produtos e preços em qualquer máquina.
