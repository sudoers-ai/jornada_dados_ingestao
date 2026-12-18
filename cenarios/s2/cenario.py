# -*- coding: utf-8 -*-
"""s2: a carga recarrega todo o catalogo (um pedido por produto) em vez de so o que mudou."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS, TOTAL

LIMITE = 20


def abrir():
    salvar_chamado("chamado_s2_aberto", [{"c": "s2"}])


def desfazer():
    apagar_tabelas("chamado_s2")


def conferir(aberto_em):
    if "chamado_s2_aberto" not in tabelas_chamados():
        raise Recusa("o chamado s2 nao esta montado: abra de novo com make cenario c=s2")
    linhas = ler_chamado("chamado_s2")
    execs = ler_chamado("chamado_s2_exec")
    if linhas is None or execs is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/s2.py")
    r = []
    ids = {l.get("id") for l in linhas}
    if ids != IDS or len(linhas) != TOTAL:
        r.append((False, "o catalogo nao tem os %d produtos da loja (tem %d)" % (TOTAL, len(ids & IDS))))
    else:
        r.append((True, "o catalogo tem os %d produtos" % TOTAL))
        ruins = sum(1 for l in linhas if abs(float(l["preco"]) - HOJE[l["id"]]["preco"]) > 0.005
                    or str(l.get("nome")) != HOJE[l["id"]]["nome"]
                    or str(l.get("categoria")) != HOJE[l["id"]]["categoria"])
        r.append((ruins == 0, "o catalogo bate com a loja de hoje" if ruins == 0
                  else "%d produto(s) diferentes da loja de hoje" % ruins))
    try:
        pedidos = int(execs[-1].get("pedidos") or 0)
    except (TypeError, ValueError):
        pedidos = 0
    if pedidos <= 0:
        r.append((False, "o coletor nao registrou quantos pedidos fez "
                  "(comece com reiniciar_loja e grave estatisticas_loja)"))
    elif pedidos > LIMITE:
        r.append((False, "a coleta fez %d pedidos a loja; o esperado e no maximo %d "
                  "(traga so o que mudou)" % (pedidos, LIMITE)))
    else:
        r.append((True, "a coleta fez so %d pedidos (%d ou menos): incremental" % (pedidos, LIMITE)))
    return r
