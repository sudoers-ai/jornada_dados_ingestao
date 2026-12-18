# -*- coding: utf-8 -*-
# Chamado j1 - o coletor do catalogo. Rode e veja o que acontece:
#   make rodar f=chamados/j1.py
# Depois conserte ESTE arquivo e rode de novo.
from liga import LOJA, sessao
from liga.cenarios import salvar_chamado


def coletar():
    s = sessao()
    primeira = s.get(LOJA + "/api/produtos", params={"pagina": 1, "tamanho": 20}, timeout=10).json()
    paginas = primeira["paginas"]
    itens = list(primeira["itens"])
    for pagina in range(2, paginas):          # <- pega da pagina 2 ate a pagina (paginas)
        d = s.get(LOJA + "/api/produtos", params={"pagina": pagina, "tamanho": 20}, timeout=10).json()
        itens += d["itens"]
    salvar_chamado("chamado_j1", itens)
    return len(itens)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
