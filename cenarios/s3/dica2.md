**Dica 2: o que está errado.** Em algumas páginas do layout novo o preço saiu de
`.preco`. Quando o coletor não acha `.preco`, ele grava 0 e segue - sem avisar.
Esse 0 vai direto para o painel. A lista chamado_s3_mudou, que deveria conter as
páginas trocadas, fica sempre vazia.
