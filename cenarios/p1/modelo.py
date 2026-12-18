# -*- coding: utf-8 -*-
# Chamado p1 - o coletor abre a pagina de cada produto para ler o preco. Rode:
#   make rodar f=chamados/p1.py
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


def _preco(sopa):
    el = sopa.select_one(".preco")
    if el is None:
        return 0.0                              # <- sem preco na pagina? fica 0 (e ninguem percebe)
    return float(el.get_text(strip=True).replace("R$", "").strip())


def coletar():
    s = sessao()
    linhas = []
    for pid in _ids(s):
        pagina = s.get("%s/produtos/%d" % (LOJA, pid), timeout=10)   # <- o caminho da pagina
        sopa = BeautifulSoup(pagina.text, "html.parser")
        linhas.append({
            "id": pid,
            "nome": _texto(sopa.select_one(".nome")),
            "categoria": _texto(sopa.select_one(".categoria")),
            "preco": _preco(sopa),
        })
    salvar_chamado("chamado_p1", linhas)
    return len(linhas)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
