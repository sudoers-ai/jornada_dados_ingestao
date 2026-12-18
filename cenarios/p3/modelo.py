# -*- coding: utf-8 -*-
# Chamado p3 - a carga que monta o catalogo do dia. Rode:
#   make rodar f=chamados/p3.py
from liga import LOJA, sessao
from liga.cenarios import salvar_chamado


def coletar():
    s = sessao()
    # carrega o catalogo de ontem de uma vez (rapido, um pedido so)
    base = s.get(LOJA + "/api/catalogo-de-ontem", timeout=10).json()["itens"]
    linhas = [{"id": p["id"], "nome": p["nome"], "categoria": p["categoria"], "preco": p["preco"]}
              for p in base]
    # TODO: e os reajustes de hoje?  (por enquanto o catalogo fica so com ontem)
    salvar_chamado("chamado_p3", linhas)
    return len(linhas)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
