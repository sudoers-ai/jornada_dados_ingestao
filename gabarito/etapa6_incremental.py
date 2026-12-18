# -*- coding: utf-8 -*-
"""
Gabarito da etapa 6 - Incremental.

Em vez de baixar os 200 produtos de novo, parte do catalogo de ontem (o que ja
temos) e aplica so o que mudou desde ontem. Menos pedidos, o mesmo resultado.
"""
import datetime

from liga import LOJA, salvar, sessao

ONTEM = "2026-08-31"


def coletar():
    s = sessao()
    base = {p["id"]: dict(p) for p in
            s.get(LOJA + "/api/catalogo-de-ontem", timeout=10).json()["itens"]}
    alteracoes = s.get(LOJA + "/api/alteracoes", params={"desde": ONTEM}, timeout=10).json()["itens"]
    for a in alteracoes:
        base[a["id"]]["preco"] = a["preco"]
    catalogo = [{"id": p["id"], "nome": p["nome"], "categoria": p["categoria"], "preco": p["preco"]}
                for p in base.values()]
    salvar("catalogo", catalogo)
    salvar("execucoes", [{"etapa": 6, "atualizados": len(alteracoes),
                          "momento": datetime.datetime.now().replace(microsecond=0).isoformat()}])
    return len(alteracoes)


if __name__ == "__main__":
    print("incremental: atualizados", coletar(), "produtos")
