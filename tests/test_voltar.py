# -*- coding: utf-8 -*-
"""
Parar o ambiente e voltar outro dia nao desfaz a etapa 3: os contadores da loja
vivem na memoria dela e zeram no make derruba, entao o ritmo fica guardado com a
coleta. Quem levou 429 continua reprovado. Roda sem Docker e sem pacotes extras.

    python3 tests/test_voltar.py
"""
import os
import sys
import tempfile
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)


def modulo(nome, **atributos):
    m = types.ModuleType(nome)
    m.__dict__.update(atributos)
    sys.modules[nome] = m
    return m


PRODUTO = {"id": 1, "nome": "Caneca", "categoria": "Casa", "preco": 10.0}
catalogo = modulo("loja.catalogo", N_PRODUTOS=1, N_PARCEIRO=1, ALTERADOS_HOJE=[], REDESENHADAS=[],
                  PRODUTOS=[], PARCEIRO=[PRODUTO], publico=dict)
modulo("loja", catalogo=catalogo)

from liga import comum, conferir  # noqa: E402

LOJA = {}


def contadores(pedidos, recusas):
    LOJA.update(requisicoes_total=pedidos, requisicoes_parceiro=pedidos, recusas_parceiro=recusas)


def pendencias():
    rel = conferir._Relatorio()
    conferir._etapa3(rel)
    return rel.pend


def main():
    comum.estatisticas_loja = conferir.estatisticas_loja = lambda: dict(LOJA)
    falhas = []
    with tempfile.TemporaryDirectory() as pasta:
        comum.DADOS, comum.DB = pasta, os.path.join(pasta, "coleta.db")

        contadores(3, 0)
        comum.salvar("parceiro_produtos", [PRODUTO])
        if pendencias():
            falhas.append("a coleta educada reprova: %s" % pendencias())
        contadores(0, 0)                       # make derruba, make subir: a loja nasce de novo
        if pendencias():
            falhas.append("parar e voltar desfez a etapa 3: %s" % pendencias())

        contadores(9, 4)
        comum.salvar("parceiro_produtos", [PRODUTO])
        contadores(0, 0)
        if not pendencias():
            falhas.append("parar e voltar apagou as recusas de quem coletou sem calma")
    for f in falhas:
        print("❌ " + f)
    if not falhas:
        print("✅ parar e voltar mantem a etapa 3 como estava")
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())
