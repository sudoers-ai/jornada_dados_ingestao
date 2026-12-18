# -*- coding: utf-8 -*-
"""p1: o coletor pede a pagina num caminho errado (404) e grava preco 0 sem perceber."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS


def abrir():
    salvar_chamado("chamado_p1_aberto", [{"c": "p1"}])


def desfazer():
    apagar_tabelas("chamado_p1")


def conferir(aberto_em):
    if "chamado_p1_aberto" not in tabelas_chamados():
        raise Recusa("o chamado p1 nao esta montado: abra de novo com make cenario c=p1")
    linhas = ler_chamado("chamado_p1")
    if linhas is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/p1.py")
    r = []
    if {l.get("id") for l in linhas} != IDS or len(linhas) != len(IDS):
        r.append((False, "a coleta nao tem os %d produtos da loja" % len(IDS)))
        return r
    zerados = 0
    for l in linhas:
        try:
            if float(l.get("preco")) <= 0:
                zerados += 1
        except (TypeError, ValueError):
            zerados += 1
    if zerados:
        r.append((False, "%d preco(s) vieram zerados (ou nao sao numero)" % zerados))
        return r
    r.append((True, "nenhum preco zerado"))
    ruins = sum(1 for l in linhas
                if abs(float(l["preco"]) - HOJE[l["id"]]["preco"]) > 0.005
                or str(l.get("nome")) != HOJE[l["id"]]["nome"]
                or str(l.get("categoria")) != HOJE[l["id"]]["categoria"])
    r.append((ruins == 0, "preco, nome e categoria batem com a loja" if ruins == 0
              else "%d produto(s) com campo diferente da loja" % ruins))
    return r
