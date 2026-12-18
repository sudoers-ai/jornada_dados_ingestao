# O parceiro bloqueou o nosso robo

**De:** Marina, do time de Catalogo

> O pessoal do parceiro reclamou: o nosso robo disparou pedidos rapido demais e
> eles passaram a recusar (erro 429). A coleta do catalogo deles voltou faltando
> produtos. A gente precisa coletar os 30 produtos do parceiro sem levar nenhuma
> recusa - e sem ir devagar a ponto de nao terminar. O coletor e o chamados/s1.py.

**Esta resolvido quando:** os 30 produtos do parceiro vem com o preco certo, o
parceiro nao recusa nenhum pedido (zero 429) e o coletor registra quantos pedidos
fez. Decida o ritmo e justifique o numero.

## Como resolver

1. Rode e veja o estrago: `make rodar f=chamados/s1.py`
2. Leia /parceiro/robots.txt (ele pede um Crawl-delay) e veja como a loja recusa
   pedidos rapidos demais. Escolha um ritmo e trate o 429.
3. Conserte o chamados/s1.py, comecando a coleta com reiniciar_loja(), e rode de novo.
4. Confira: `make conferir c=s1`
