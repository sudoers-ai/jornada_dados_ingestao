# O parceiro bloqueou o nosso robô

**De:** Marina, do time de Catálogo

> O pessoal do parceiro reclamou: o nosso robô disparou pedidos rápido demais e
> eles passaram a recusar (erro 429). A coleta do catálogo deles voltou faltando
> produtos. A gente precisa coletar os 30 produtos do parceiro sem levar nenhuma
> recusa - e sem ir devagar a ponto de não terminar. O coletor é o chamados/s1.py.

**Está resolvido quando:** os 30 produtos do parceiro vêm com o preço certo, o
parceiro não recusa nenhum pedido (zero 429) e o coletor registra quantos pedidos
fez. Decida o ritmo e justifique o número.

## Como resolver

1. Rode e veja o estrago: `make rodar f=chamados/s1.py`
2. Leia /parceiro/robots.txt (ele pede um Crawl-delay) e veja como a loja recusa
   pedidos rápidos demais. Escolha um ritmo e trate o 429.
3. Conserte o chamados/s1.py, começando a coleta com reiniciar_loja(), e rode de novo.
4. Confira: `make conferir c=s1`
