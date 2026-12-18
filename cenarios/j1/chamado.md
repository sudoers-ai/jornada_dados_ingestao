# Faltam produtos na coleta

**De:** Marina, do time de Catalogo

> O robo que copia o catalogo da loja para o nosso lake esta trazendo menos
> produtos do que a loja tem. O painel de precos ficou com buracos. O script e o
> chamados/j1.py. Pode olhar?

**Esta resolvido quando:** a coleta traz todos os produtos da loja, sem repetir
e sem deixar nenhum de fora, com os campos certos.

## Como resolver

1. Rode e veja quantos vieram: `make rodar f=chamados/j1.py`
2. Conserte o chamados/j1.py e rode de novo.
3. Confira: `make conferir c=j1`
