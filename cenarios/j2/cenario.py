# -*- coding: utf-8 -*-
"""j2: o crawler guarda o preco como texto ("R$ ..."), e o painel nao soma."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS


def abrir():
    salvar_chamado("chamado_j2_aberto", [{"c": "j2"}])


def desfazer():
    apagar_tabelas("chamado_j2")


def conferir(aberto_em):
    if "chamado_j2_aberto" not in tabelas_chamados():
        raise Recusa("o chamado j2 nao esta montado: abra de novo com make cenario c=j2")
    linhas = ler_chamado("chamado_j2")
    if linhas is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/j2.py")
    r = []
    if {l.get("id") for l in linhas} != IDS or len(linhas) != len(IDS):
        r.append((False, "a coleta nao tem os %d produtos da loja" % len(IDS)))
        return r
    nao_numericos = 0
    for l in linhas:
        try:
            float(l.get("preco"))
        except (TypeError, ValueError):
            nao_numericos += 1
    if nao_numericos:
        r.append((False, "%d preco(s) nao sao numeros: vieram como texto (ex.: 'R$ ...')" % nao_numericos))
        return r
    r.append((True, "todos os precos sao numeros"))
    ruins = sum(1 for l in linhas if abs(float(l["preco"]) - HOJE[l["id"]]["preco"]) > 0.005
                or str(l.get("nome")) != HOJE[l["id"]]["nome"])
    r.append((ruins == 0, "os precos e nomes batem com a loja" if ruins == 0
              else "%d produto(s) com preco ou nome diferente da loja" % ruins))
    return r
