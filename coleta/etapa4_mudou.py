# -*- coding: utf-8 -*-
"""
Etapa 4 - A pagina mudou

Este e o SEU arquivo. Complete a funcao coletar() onde diz "Sua vez" e rode:

    make coletar e=4      (roda este arquivo)
    make conferir e=4     (confere o que voce coletou)

Travou? make gabarito e=4 roda o coletor de referencia (gabarito/).
"""
from bs4 import BeautifulSoup

from liga import LOJA, salvar, sessao


def coletar():
    s = sessao()
    extraidos, quebrados = [], []
    # Sua vez: abra /v2/produto/{id} de cada produto. Quando o preco NAO estiver
    #   em .preco, nao grave vazio: registre em "quebrados" (id, motivo). Os que
    #   derem certo vao para "v2_produtos".
    raise NotImplementedError("complete a funcao coletar() (veja o roteiro da etapa 4)")

if __name__ == "__main__":
    print(coletar())
