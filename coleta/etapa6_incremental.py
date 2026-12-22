# -*- coding: utf-8 -*-
"""
Etapa 6 - Incremental

Este e o SEU arquivo. Complete a funcao coletar() onde diz "Sua vez" e rode:

    make coletar e=6      (roda este arquivo)
    make conferir e=6     (confere o que voce coletou)

Travou? make gabarito e=6 roda o coletor de referencia (gabarito/).
"""
import datetime

from liga import LOJA, salvar, sessao


def coletar():
    s = sessao()
    # Sua vez: parta de /api/catalogo-de-ontem (o que ja temos) e aplique SO o
    #   que mudou, de /api/alteracoes?desde=2026-08-31. Grave o catalogo final em
    #   "catalogo" e registre em "execucoes" a etapa 6 com atualizados=<quantos mudaram>.
    raise NotImplementedError("complete a funcao coletar() (veja o roteiro da etapa 6)")

if __name__ == "__main__":
    print(coletar())
