# -*- coding: utf-8 -*-
"""
Gabarito da etapa 1 - HTTP e a API.

Coleta o catalogo inteiro pela API, pagina a pagina, ate a ultima pagina, e
grava em api_produtos. make gabarito e=1 roda este arquivo por voce.
"""
from liga import LOJA, salvar, sessao


def coletar():
    s = sessao()
    itens, pagina = [], 1
    while True:
        dados = s.get(LOJA + "/api/produtos", params={"pagina": pagina, "tamanho": 20}, timeout=10).json()
        itens.extend(dados["itens"])
        if pagina >= dados["paginas"]:
            break
        pagina += 1
    salvar("api_produtos", itens)
    return len(itens)


if __name__ == "__main__":
    print("api_produtos:", coletar(), "produtos")
