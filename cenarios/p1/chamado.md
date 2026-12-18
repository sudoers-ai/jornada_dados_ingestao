# Todos os preços vieram zerados

**De:** Bianca, de Dados & BI

> O painel amanheceu com todos os preços em R$ 0,00 - e os nomes e as categorias
> também sumiram. A coleta "rodou sem erro" na madrugada, mas não trouxe nada útil.
> O coletor abre a página de cada produto para ler o preço. Ele é o chamados/p1.py.
> O que aconteceu?

**Está resolvido quando:** o preço de cada produto é um número maior que zero e
bate com a loja, junto com o nome e a categoria.

## Como resolver

1. Rode e veja o que vem: `make rodar f=chamados/p1.py`
2. Descubra por que tudo vem vazio. Abra no navegador a mesma página que o coletor
   pede. Conserte o chamados/p1.py e rode de novo.
3. Confira: `make conferir c=p1`
