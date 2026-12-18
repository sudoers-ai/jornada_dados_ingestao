# -*- coding: utf-8 -*-
# Chamado j3 - o crawler das paginas de produto. Rode:
#   make rodar f=chamados/j3.py
from bs4 import BeautifulSoup

from liga import LOJA, sessao
from liga.cenarios import salvar_chamado

def _ids(s):
    ids, pagina = [], 1
    while True:
        d = s.get(LOJA + "/api/produtos", params={"pagina": pagina, "tamanho": 20}, timeout=10).json()
        ids += [p["id"] for p in d["itens"]]
        if pagina >= d["paginas"]:
            return sorted(ids)
        pagina += 1


def _texto(el):
    return el.get_text(strip=True) if el is not None else None


def coletar():
    s = sessao()
    linhas = []
    for pid in _ids(s):
        sopa = BeautifulSoup(s.get("%s/produto/%d" % (LOJA, pid), timeout=10).text, "html.parser")
        linhas.append({
            "id": pid,
            "nome": _texto(sopa.select_one(".nome")),
            "categoria": _texto(sopa.select_one(".cat")),   # <- seletor da categoria
            "preco": float(sopa.select_one(".preco").get_text(strip=True).replace("R$", "").strip()),
        })
    salvar_chamado("chamado_j3", linhas)
    return len(linhas)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
