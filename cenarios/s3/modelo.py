# -*- coding: utf-8 -*-
# Chamado s3 - o coletor le o layout novo (/v2) e deveria avisar quando a pagina muda. Rode:
#   make rodar f=chamados/s3.py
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
    bons, mudaram = [], []
    for pid in _ids(s):
        sopa = BeautifulSoup(s.get("%s/v2/produto/%d" % (LOJA, pid), timeout=10).text, "html.parser")
        el = sopa.select_one(".preco")
        preco = float(el.get_text(strip=True).replace("R$", "").strip()) if el is not None else 0.0  # <- grava 0 e segue
        bons.append({"id": pid, "nome": _texto(sopa.select_one(".nome")),
                     "categoria": _texto(sopa.select_one(".categoria")), "preco": preco})
    salvar_chamado("chamado_s3", bons)
    salvar_chamado("chamado_s3_mudou", mudaram)   # <- nunca avisa nada
    return len(bons)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
