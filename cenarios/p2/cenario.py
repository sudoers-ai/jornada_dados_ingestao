# -*- coding: utf-8 -*-
"""p2: no layout novo (/v2) algumas paginas movem o preco de .preco para .valor; o coletor grava 0."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS


def abrir():
    salvar_chamado("chamado_p2_aberto", [{"c": "p2"}])


def desfazer():
    apagar_tabelas("chamado_p2")


def conferir(aberto_em):
    if "chamado_p2_aberto" not in tabelas_chamados():
        raise Recusa("o chamado p2 nao esta montado: abra de novo com make cenario c=p2")
    linhas = ler_chamado("chamado_p2")
    if linhas is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/p2.py")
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
        r.append((False, "%d produto(s) vieram com preco zerado (a pagina mudou o preco de lugar)" % zerados))
        return r
    r.append((True, "nenhum preco zerado"))
    ruins = sum(1 for l in linhas if abs(float(l["preco"]) - HOJE[l["id"]]["preco"]) > 0.005
                or str(l.get("nome")) != HOJE[l["id"]]["nome"])
    r.append((ruins == 0, "os precos e nomes batem com a loja" if ruins == 0
              else "%d produto(s) com preco ou nome diferente da loja" % ruins))
    return r
