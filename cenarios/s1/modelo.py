# -*- coding: utf-8 -*-
# Chamado s1 - o coletor do catalogo do parceiro (tem limite de ritmo). Rode:
#   make rodar f=chamados/s1.py
from liga import LOJA, sessao, reiniciar_loja, estatisticas_loja
from liga.cenarios import salvar_chamado


def coletar():
    s = sessao()
    reiniciar_loja()                              # zera os contadores da loja
    itens, pagina = [], 1
    while True:
        r = s.get(LOJA + "/parceiro/api/produtos", params={"pagina": pagina, "tamanho": 10}, timeout=10)
        d = r.json()
        itens += d.get("itens", [])               # <- no 429 nao vem "itens": a pagina se perde
        paginas = d.get("paginas", pagina)
        if pagina >= paginas:
            break
        pagina += 1
    est = estatisticas_loja()
    salvar_chamado("chamado_s1", itens)
    salvar_chamado("chamado_s1_exec", [{"requisicoes": est["requisicoes_parceiro"],
                                        "recusas": est["recusas_parceiro"]}])
    return len(itens)


if __name__ == "__main__":
    print("coletados:", coletar(), "produtos")
