# -*- coding: utf-8 -*-
"""j3: o crawler usa o seletor errado da categoria, e ela vem em branco."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS


def abrir():
    salvar_chamado("chamado_j3_aberto", [{"c": "j3"}])


def desfazer():
    apagar_tabelas("chamado_j3")


def conferir(aberto_em):
    if "chamado_j3_aberto" not in tabelas_chamados():
        raise Recusa("o chamado j3 nao esta montado: abra de novo com make cenario c=j3")
    linhas = ler_chamado("chamado_j3")
    if linhas is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/j3.py")
    r = []
    if {l.get("id") for l in linhas} != IDS or len(linhas) != len(IDS):
        r.append((False, "a coleta nao tem os %d produtos da loja" % len(IDS)))
        return r
    vazias = sum(1 for l in linhas if not l.get("categoria"))
    if vazias:
        r.append((False, "%d produto(s) com a categoria em branco" % vazias))
        return r
    r.append((True, "nenhuma categoria em branco"))
    erradas = sum(1 for l in linhas if str(l.get("categoria")) != HOJE[l["id"]]["categoria"])
    r.append((erradas == 0, "a categoria bate com a loja em todos" if erradas == 0
              else "%d categoria(s) diferente(s) da loja" % erradas))
    return r
