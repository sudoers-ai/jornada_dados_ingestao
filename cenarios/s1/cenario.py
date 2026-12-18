# -*- coding: utf-8 -*-
"""s1: o coletor dispara pedidos em rajada; o parceiro recusa (429) e produtos se perdem."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import N_PARCEIRO, PARCEIRO


def abrir():
    salvar_chamado("chamado_s1_aberto", [{"c": "s1"}])


def desfazer():
    apagar_tabelas("chamado_s1")


def conferir(aberto_em):
    if "chamado_s1_aberto" not in tabelas_chamados():
        raise Recusa("o chamado s1 nao esta montado: abra de novo com make cenario c=s1")
    linhas = ler_chamado("chamado_s1")
    execs = ler_chamado("chamado_s1_exec")
    if linhas is None or execs is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/s1.py")
    r = []
    esperado = set(range(1, N_PARCEIRO + 1))
    ids = {l.get("id") for l in linhas}
    if ids != esperado or len(linhas) != N_PARCEIRO:
        r.append((False, "a coleta do parceiro tem %d de %d produtos" % (len(ids & esperado), N_PARCEIRO)))
    else:
        r.append((True, "os %d produtos do parceiro foram coletados, sem repeticao" % N_PARCEIRO))
        ruins = sum(1 for l in linhas if abs(float(l["preco"]) - PARCEIRO[l["id"]]["preco"]) > 0.005)
        r.append((ruins == 0, "os precos batem com o parceiro" if ruins == 0
                  else "%d preco(s) diferentes do parceiro" % ruins))
    ex = execs[-1]
    try:
        req = int(ex.get("requisicoes") or 0)
        recusas = int(ex.get("recusas") or 0)
    except (TypeError, ValueError):
        req, recusas = 0, -1
    if req <= 0:
        r.append((False, "o coletor nao registrou pedidos ao parceiro "
                  "(comece com reiniciar_loja e grave estatisticas_loja)"))
    elif recusas != 0:
        r.append((False, "o parceiro recusou %d pedido(s) por excesso (429): respeite o Crawl-delay "
                  "e tente de novo no 429" % recusas))
    else:
        r.append((True, "o parceiro atendeu os %d pedido(s) e nao recusou nenhum" % req))
    return r
