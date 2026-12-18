# -*- coding: utf-8 -*-
"""p3: a carga parte do catalogo de ontem e nunca aplica /api/alteracoes; os reajustados ficam defasados."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS


def abrir():
    salvar_chamado("chamado_p3_aberto", [{"c": "p3"}])


def desfazer():
    apagar_tabelas("chamado_p3")


def conferir(aberto_em):
    if "chamado_p3_aberto" not in tabelas_chamados():
        raise Recusa("o chamado p3 nao esta montado: abra de novo com make cenario c=p3")
    linhas = ler_chamado("chamado_p3")
    if linhas is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/p3.py")
    r = []
    if {l.get("id") for l in linhas} != IDS or len(linhas) != len(IDS):
        r.append((False, "a coleta nao tem os %d produtos da loja" % len(IDS)))
        return r
    atrasados = 0
    for l in linhas:
        try:
            p = float(l.get("preco"))
        except (TypeError, ValueError):
            p = None
        if p is None or abs(p - HOJE[l["id"]]["preco"]) > 0.005:
            atrasados += 1
    if atrasados:
        r.append((False, "%d preco(s) nao batem com a loja de hoje (ficaram com o valor de ontem)" % atrasados))
        return r
    r.append((True, "os %d precos batem com a loja de hoje" % len(IDS)))
    return r
