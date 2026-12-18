**Dica 2: o que esta errado.** Em algumas paginas do layout novo o preco saiu de
`.preco`. Quando o coletor nao acha `.preco`, ele grava 0 e segue - sem avisar.
Esse 0 vai direto para o painel. A lista chamado_s3_mudou, que deveria conter as
paginas trocadas, fica sempre vazia.
