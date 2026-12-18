# -*- coding: utf-8 -*-
"""j1: o coletor do catalogo deixa produtos de fora (erro na paginacao)."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS


def abrir():
    salvar_chamado("chamado_j1_aberto", [{"c": "j1"}])


def desfazer():
    apagar_tabelas("chamado_j1")


def conferir(aberto_em):
    if "chamado_j1_aberto" not in tabelas_chamados():
        raise Recusa("o chamado j1 nao esta montado: abra de novo com make cenario c=j1")
    linhas = ler_chamado("chamado_j1")
    if linhas is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/j1.py")
    r = []
    ids = [l.get("id") for l in linhas]
    unicos = set(ids)
    if len(ids) != len(IDS) or len(unicos) != len(IDS) or unicos != IDS:
        faltam = len(IDS - unicos)
        repetidos = len(ids) - len(unicos)
        if faltam:
            r.append((False, "faltam %d produtos na coleta (ha %d; a loja tem %d)" % (faltam, len(unicos), len(IDS))))
        elif repetidos:
            r.append((False, "ha %d produto(s) repetido(s) na coleta" % repetidos))
        else:
            r.append((False, "os ids coletados nao batem com os da loja"))
        return r
    r.append((True, "os %d produtos foram coletados, sem repeticao" % len(IDS)))
    ruins = sum(1 for l in linhas if _diferente(l))
    r.append((ruins == 0, "os campos batem com a loja" if ruins == 0
              else "%d produto(s) com campo diferente da loja" % ruins))
    return r


def _diferente(l):
    v = HOJE.get(l.get("id"))
    if v is None:
        return True
    try:
        if abs(float(l.get("preco")) - v["preco"]) > 0.005:
            return True
    except (TypeError, ValueError):
        return True
    return str(l.get("nome")) != str(v["nome"]) or str(l.get("categoria")) != str(v["categoria"])
