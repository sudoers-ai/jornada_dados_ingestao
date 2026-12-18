# -*- coding: utf-8 -*-
"""
Gabarito da etapa 5 - Proveniencia.

Cada linha coletada guarda de onde veio: a url, a hora da coleta e a versao do
coletor. Assim, de qualquer preco se volta a pagina original.
"""
import datetime

from bs4 import BeautifulSoup

from liga import COLETOR_VERSAO, LOJA, salvar, sessao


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
    agora = datetime.datetime.now().replace(microsecond=0).isoformat()
    linhas = []
    for pid in ids_do_catalogo(s):
        url = "%s/produto/%d" % (LOJA, pid)
        sopa = BeautifulSoup(s.get(url, timeout=10).text, "html.parser")
        linhas.append({
            "id": pid,
            "nome": sopa.select_one(".nome").get_text(strip=True),
            "categoria": sopa.select_one(".categoria").get_text(strip=True),
            "preco": float(sopa.select_one(".preco").get_text(strip=True).replace("R$", "").strip()),
            "url": url,
            "coletado_em": agora,
            "coletor_versao": COLETOR_VERSAO,
        })
    salvar("proveniencia", linhas)
    return len(linhas)


if __name__ == "__main__":
    print("proveniencia:", coletar(), "linhas")
