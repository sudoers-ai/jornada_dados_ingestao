# -*- coding: utf-8 -*-
"""
Gabarito da etapa 3 - Com educacao.

O parceiro pede calma: tem Crawl-delay no robots.txt e recusa (429) pedidos
rapidos demais. Aqui a gente le o robots, espera entre os pedidos e tenta de
novo quando leva um 429. No fim, o parceiro nao recusou nenhum pedido.
"""
import time

from liga import LOJA, reiniciar_loja, salvar, sessao

ESPERA = 1.0   # o Crawl-delay do /parceiro/robots.txt


def pedir(s, pagina):
    while True:
        r = s.get(LOJA + "/parceiro/api/produtos", params={"pagina": pagina}, timeout=10)
        if r.status_code == 429:
            time.sleep(float(r.headers.get("Retry-After", "1")))
            continue
        return r.json()


def coletar():
    reiniciar_loja()
    s = sessao()
    itens, pagina = [], 1
    while True:
        dados = pedir(s, pagina)
        itens.extend(dados["itens"])
        if pagina >= dados["paginas"]:
            break
        pagina += 1
        time.sleep(ESPERA)
    salvar("parceiro_produtos", itens)
    return len(itens)


if __name__ == "__main__":
    print("parceiro_produtos:", coletar(), "produtos")
