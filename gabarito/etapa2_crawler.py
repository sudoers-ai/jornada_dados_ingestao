# -*- coding: utf-8 -*-
"""
Gabarito da etapa 2 - O crawler.

Sem API: percorre as paginas do catalogo em HTML, segue o link de cada produto
e extrai nome, categoria e preco com o BeautifulSoup. Grava em html_produtos.
"""
from bs4 import BeautifulSoup

from liga import LOJA, salvar, sessao


def extrair(html, pid):
    sopa = BeautifulSoup(html, "html.parser")
    preco = sopa.select_one(".preco").get_text(strip=True).replace("R$", "").strip()
    return {"id": pid,
            "nome": sopa.select_one(".nome").get_text(strip=True),
            "categoria": sopa.select_one(".categoria").get_text(strip=True),
            "preco": float(preco)}


def coletar():
    s = sessao()
    produtos, pagina = [], 1
    while True:
        html = s.get("%s/catalogo/pagina/%d" % (LOJA, pagina), timeout=10).text
        sopa = BeautifulSoup(html, "html.parser")
        for a in sopa.select("a.produto"):
            href = a["href"]
            pid = int(href.rstrip("/").rsplit("/", 1)[1])
            produtos.append(extrair(s.get(LOJA + href, timeout=10).text, pid))
        if not sopa.select_one("a.proxima"):
            break
        pagina += 1
    salvar("html_produtos", produtos)
    return len(produtos)


if __name__ == "__main__":
    print("html_produtos:", coletar(), "produtos")
