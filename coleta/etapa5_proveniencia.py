# -*- coding: utf-8 -*-
"""
Etapa 5 - Proveniencia

Este e o SEU arquivo. Complete a funcao coletar() onde diz "Sua vez" e rode:

    make coletar e=5      (roda este arquivo)
    make conferir e=5     (confere o que voce coletou)

Travou? make gabarito e=5 roda o coletor de referencia (gabarito/).
"""
import datetime

from bs4 import BeautifulSoup

from liga import COLETOR_VERSAO, LOJA, salvar, sessao


def coletar():
    s = sessao()
    linhas = []
    # Sua vez: colete cada produto de /produto/{id} e guarde, alem de nome,
    #   categoria e preco, a proveniencia: url, coletado_em (data/hora ISO) e
    #   coletor_versao (use COLETOR_VERSAO). Grave em "proveniencia".
    raise NotImplementedError("complete a funcao coletar() (veja o roteiro da etapa 5)")

if __name__ == "__main__":
    print(coletar())
