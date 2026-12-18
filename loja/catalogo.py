# -*- coding: utf-8 -*-
"""
O catalogo da loja falsa.

Os 200 produtos vem do MOMENTO congelado da Liga (o universo canonico,
semente 42) e sao LIDOS, nao gerados aqui. O que e proprio da coleta na web
-- o preco de ontem, o reajuste de hoje, as paginas redesenhadas e os 30
produtos do parceiro -- vem da extensao da disciplina (gerador/extensao_ingestao.py),
que acrescenta sobre o momento sem alterar nenhuma linha dele.

Como o momento e imutavel e a extensao e deterministica, o catalogo e o mesmo
em qualquer maquina: mesmos produtos, mesmos precos, mesmas mudancas. E isso
que permite a conferencia por numeros exatos.

O nome do momento vem do ambiente (MOMENTO), que o docker-compose le de
liga.versao. Os arquivos do momento vem da familia de imagens (liga-base).
"""
import os

from gerador import extensao_ingestao as ext

MOMENTO = os.getenv("MOMENTO", "v1-padrao-2026-09")

N_PARCEIRO = ext.N_PARCEIRO
HOJE = ext.HOJE
ONTEM = ext.ONTEM
CATEGORIAS = ext.CATEGORIAS

# as regras da coleta (quem mudou hoje, quais paginas foram redesenhadas)
mudou_hoje = ext.mudou_hoje
pagina_redesenhada = ext.pagina_redesenhada

# o catalogo da loja = momento + extensao
PRODUTOS = ext.catalogo_da_loja(MOMENTO)
PARCEIRO = ext.catalogo_parceiro()

N_PRODUTOS = len(PRODUTOS)
POR_ID = {p["id"]: p for p in PRODUTOS}

# Quantos produtos mudaram de preco hoje e quais paginas foram redesenhadas
# (numeros exatos, para a conferencia).
ALTERADOS_HOJE = [p["id"] for p in PRODUTOS if p["atualizado_em"] == HOJE]
REDESENHADAS = [p["id"] for p in PRODUTOS if pagina_redesenhada(p["id"])]


def publico(p):
    """A visao que a API/HTML mostra: sem o preco_ontem (dado interno)."""
    return {"id": p["id"], "nome": p["nome"], "categoria": p["categoria"],
            "id_categoria": p["id_categoria"], "preco": p["preco"]}
