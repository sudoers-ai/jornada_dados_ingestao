# Todos os precos vieram zerados

**De:** Rui, de BI

> O painel amanheceu com todos os precos em R$ 0,00 - e os nomes e as categorias
> tambem sumiram. A coleta "rodou sem erro" na madrugada, mas nao trouxe nada util.
> O coletor abre a pagina de cada produto para ler o preco. Ele e o chamados/p1.py.
> O que aconteceu?

**Esta resolvido quando:** o preco de cada produto e um numero maior que zero e
bate com a loja, junto com o nome e a categoria.

## Como resolver

1. Rode e veja o que vem: `make rodar f=chamados/p1.py`
2. Descubra por que tudo vem vazio. Abra no navegador a mesma pagina que o coletor
   pede. Conserte o chamados/p1.py e rode de novo.
3. Confira: `make conferir c=p1`
