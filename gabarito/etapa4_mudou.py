# -*- coding: utf-8 -*-
"""
Gabarito da etapa 4 - A pagina mudou.

O parceiro redesenhou o site (/v2/produto/{id}): em algumas paginas o preco
mudou de lugar. Um extrator ingenuo gravaria preco vazio sem perceber. Aqui,
quando o preco nao esta onde devia, a gente AVISA (tabela quebrados) em vez de
gravar lixo.
"""
from bs4 import BeautifulSoup

from liga import LOJA, salvar, sessao


def ids_do_catalogo(s):
    ids, pagina = [], 1
    while True:
        d = s.get(LOJA + "/api/produtos", params={"pagina": pagina, "tamanho": 20}, timeout=10).json()
        ids += [p["id"] for p in d["itens"]]
        if pagina >= d["paginas"]:
            return sorted(ids)
        pagina += 1


def coletar():
    s = sessao()
    extraidos, quebrados = [], []
    for pid in ids_do_catalogo(s):
        sopa = BeautifulSoup(s.get("%s/v2/produto/%d" % (LOJA, pid), timeout=10).text, "html.parser")
        preco_el = sopa.select_one(".preco")
        if preco_el is None:
            quebrados.append({"id": pid, "motivo": "o preco nao esta em .preco: a pagina mudou"})
            continue
        extraidos.append({"id": pid,
                          "nome": sopa.select_one(".nome").get_text(strip=True),
                          "categoria": sopa.select_one(".categoria").get_text(strip=True),
                          "preco": float(preco_el.get_text(strip=True).replace("R$", "").strip())})
    salvar("v2_produtos", extraidos)
    salvar("quebrados", quebrados)
    return len(extraidos), len(quebrados)


if __name__ == "__main__":
    ok, quebrou = coletar()
    print("v2_produtos:", ok, "| quebrados:", quebrou)
