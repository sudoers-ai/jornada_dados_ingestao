# -*- coding: utf-8 -*-
# Chamado s2 - a carga da madrugada que monta o catalogo. Rode:
#   make rodar f=chamados/s2.py
from liga import LOJA, sessao, reiniciar_loja, estatisticas_loja
from liga.cenarios import salvar_chamado


def _ids(s):
    ids, pagina = [], 1
    while True:
        d = s.get(LOJA + "/api/produtos", params={"pagina": pagina, "tamanho": 20}, timeout=10).json()
        ids += [p["id"] for p in d["itens"]]
        if pagina >= d["paginas"]:
            return sorted(ids)
        pagina += 1


def coletar():
    s = sessao()
    reiniciar_loja()
    linhas = []
    for pid in _ids(s):                           # <- abre a ficha de CADA produto, toda noite
        p = s.get(LOJA + "/api/produtos/%d" % pid, timeout=10).json()
        linhas.append({"id": p["id"], "nome": p["nome"], "categoria": p["categoria"], "preco": p["preco"]})
    pedidos = estatisticas_loja()["requisicoes_total"]
    salvar_chamado("chamado_s2", linhas)
    salvar_chamado("chamado_s2_exec", [{"pedidos": pedidos}])
    return len(linhas)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
