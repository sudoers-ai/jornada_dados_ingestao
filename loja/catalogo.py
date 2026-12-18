# -*- coding: utf-8 -*-
"""
O catalogo da loja falsa, gerado de forma DETERMINISTICA (semente 42).

So usa a biblioteca padrao: a loja nao instala nada. Mesma semente =>
exatamente os mesmos produtos, os mesmos precos e as mesmas mudancas, em
qualquer maquina. E isso que permite a conferencia por numeros exatos.
"""
import random

SEMENTE = 42
N_PRODUTOS = 200
N_PARCEIRO = 30
HOJE = "2026-09-01"
ONTEM = "2026-08-31"

# 12 categorias, como no universo da Liga (jornada_dados_nosql).
CATEGORIAS = {
    1: "Eletronicos", 2: "Vestuario", 3: "Livros", 4: "Alimentos",
    5: "Moveis", 6: "Informatica", 7: "Beleza", 8: "Esportes",
    9: "Brinquedos", 10: "Ferramentas", 11: "Automotivo", 12: "Pet",
}
PALAVRAS = (
    "Alfa", "Beta", "Gama", "Delta", "Omega", "Nimbus", "Orion", "Vortex",
    "Lumen", "Terra", "Aqua", "Solaris", "Zephyr", "Titan", "Nova", "Prisma",
    "Atlas", "Corvo", "Lince", "Jade", "Ambar", "Onix", "Quartzo", "Cobre",
)

# Os produtos que, HOJE, tiveram o preco alterado: 1 a cada 8 (ids 8,16,...,200).
def mudou_hoje(pid):
    return pid % 8 == 0

# Os produtos cuja PAGINA foi redesenhada (o preco mudou de lugar no HTML):
# 1 a cada 16 (ids 16,32,...,192). Usados na etapa "A pagina mudou".
def pagina_redesenhada(pid):
    return pid % 16 == 0

CATEGORIA_SINGULAR = {
    "Eletronicos": "Eletronico", "Vestuario": "Vestuario", "Livros": "Livro",
    "Alimentos": "Alimento", "Moveis": "Movel", "Informatica": "Item",
    "Beleza": "Cosmetico", "Esportes": "Esportivo", "Brinquedos": "Brinquedo",
    "Ferramentas": "Ferramenta", "Automotivo": "Acessorio", "Pet": "Item",
}


def _produtos(n, semente):
    rnd = random.Random(semente)
    itens = []
    for pid in range(1, n + 1):
        cid = rnd.randint(1, len(CATEGORIAS))
        cat = CATEGORIAS[cid]
        preco_ontem = round(rnd.uniform(9.9, 4999.0), 2)
        # o preco de hoje muda so para alguns produtos, de forma determinista
        if semente == SEMENTE and mudou_hoje(pid):
            preco_hoje = round(preco_ontem * 1.10 + 1.0, 2)
            atualizado = HOJE
        else:
            preco_hoje = preco_ontem
            atualizado = ONTEM
        itens.append({
            "id": pid,
            "id_categoria": cid,
            "categoria": cat,
            "nome": "%s %s %d" % (rnd.choice(PALAVRAS), CATEGORIA_SINGULAR[cat], pid),
            "preco": preco_hoje,
            "preco_ontem": preco_ontem,
            "atualizado_em": atualizado,
        })
    return itens


PRODUTOS = _produtos(N_PRODUTOS, SEMENTE)
PARCEIRO = _produtos(N_PARCEIRO, 7)  # catalogo do parceiro: outra semente, 30 itens
POR_ID = {p["id"]: p for p in PRODUTOS}

# Quantos produtos mudaram de preco hoje (numero exato, para a conferencia).
ALTERADOS_HOJE = [p["id"] for p in PRODUTOS if p["atualizado_em"] == HOJE]
REDESENHADAS = [p["id"] for p in PRODUTOS if pagina_redesenhada(p["id"])]


def publico(p):
    """A visao que a API/HTML mostra: sem o preco_ontem (dado interno)."""
    return {"id": p["id"], "nome": p["nome"], "categoria": p["categoria"],
            "id_categoria": p["id_categoria"], "preco": p["preco"]}
