# -*- coding: utf-8 -*-
"""
Etapa 2 - O crawler

Este e o SEU arquivo. Complete a funcao coletar() onde diz "Sua vez" e rode:

    make coletar e=2      (roda este arquivo)
    make conferir e=2     (confere o que voce coletou)

Travou? make gabarito e=2 roda o coletor de referencia (gabarito/).
"""
from bs4 import BeautifulSoup

from liga import LOJA, salvar, sessao


def coletar():
    s = sessao()
    produtos = []
    # Sua vez: percorra /catalogo/pagina/N, siga cada link a.produto,
    #   abra a pagina do produto e extraia nome (.nome), categoria (.categoria)
    #   e preco (.preco, sem o "R$ ", como numero). Grave em "html_produtos".
    raise NotImplementedError("complete a funcao coletar() (veja o roteiro da etapa 2)")

if __name__ == "__main__":
    print(coletar())
