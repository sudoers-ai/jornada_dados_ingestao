# O painel de preços parou de somar

**De:** Bianca, de Dados & BI

> Depois que ligamos a coleta das páginas de produto, o painel de preços parou de
> somar: ele reclama que o preço não é um número. O script é o chamados/j2.py.

**Está resolvido quando:** o preço de cada produto é um número (não um texto),
e bate com o da loja.

## Como resolver

1. Rode: `make rodar f=chamados/j2.py`
2. Olhe como o preço foi gravado, conserte o chamados/j2.py e rode de novo.
3. Confira: `make conferir c=j2`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Engenheiro de Dados  Tudo sobre Tipagem de Dados](https://www.youtube.com/shorts/pyyE-6BX-rw) — corte rápido
<!-- videos:fim -->
