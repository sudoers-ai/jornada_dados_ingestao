# -*- coding: utf-8 -*-
"""
Etapa 1 - HTTP e a API

Este e o SEU arquivo. Complete a funcao coletar() onde diz "Sua vez" e rode:

    make coletar e=1      (roda este arquivo)
    make conferir e=1     (confere o que voce coletou)

Travou? make gabarito e=1 roda o coletor de referencia (gabarito/).
"""
from liga import LOJA, salvar, sessao


def coletar():
    s = sessao()
    itens = []
    # Sua vez: peca /api/produtos pagina a pagina (veja "paginas" na resposta)
    #   e junte todos os itens, sem repetir e sem deixar a ultima pagina de fora.
    #   No fim, grave com salvar("api_produtos", itens).
    raise NotImplementedError("complete a funcao coletar() (veja o roteiro da etapa 1)")

if __name__ == "__main__":
    print(coletar())
