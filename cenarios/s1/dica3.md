**Dica 3: como resolver.** Espere entre os pedidos (um time.sleep acima do
Crawl-delay) e, quando vier 429, espere e repita a MESMA pagina em vez de pular.
Um ritmo mais lento que o minimo nao ganha nada; um mais rapido volta a ser
recusado. Comece a coleta com reiniciar_loja() para a conta das recusas valer so
para esta rodada.
