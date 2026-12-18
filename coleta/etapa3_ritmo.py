# -*- coding: utf-8 -*-
"""
Etapa 3 - Com educacao

Este e o SEU arquivo. Complete a funcao coletar() onde diz "Sua vez" e rode:

    make coletar e=3      (roda este arquivo)
    make conferir e=3     (confere o que voce coletou)

Travou? make gabarito e=3 roda o coletor de referencia (gabarito/).
"""
import time

from liga import LOJA, reiniciar_loja, salvar, sessao


def coletar():
    reiniciar_loja()
    s = sessao()
    itens = []
    # Sua vez: leia /parceiro/robots.txt. Colete /parceiro/api/produtos com
    #   calma (espere entre os pedidos) e, se levar um 429, espere o Retry-After
    #   e tente de novo. No fim, o parceiro nao pode ter recusado nenhum pedido.
    #   Grave em "parceiro_produtos".
    raise NotImplementedError("complete a funcao coletar() (veja o roteiro da etapa 3)")

if __name__ == "__main__":
    print(coletar())
