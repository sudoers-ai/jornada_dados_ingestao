# -*- coding: utf-8 -*-
"""A trilha: numero da etapa, nome, pasta do roteiro e o arquivo do aluno."""

ETAPAS = [
    (1, "HTTP e a API",        "01_http_e_a_api",   "coleta/etapa1_api.py"),
    (2, "O crawler",           "02_o_crawler",      "coleta/etapa2_crawler.py"),
    (3, "Com educacao",        "03_com_educacao",   "coleta/etapa3_ritmo.py"),
    (4, "A pagina mudou",      "04_a_pagina_mudou", "coleta/etapa4_mudou.py"),
    (5, "Proveniencia",        "05_proveniencia",   "coleta/etapa5_proveniencia.py"),
    (6, "Incremental",         "06_incremental",    "coleta/etapa6_incremental.py"),
]


def pasta(n):
    return "trilha/%s" % ETAPAS[n - 1][1]


def arquivo_aluno(n):
    return ETAPAS[n - 1][3]


def arquivo_gabarito(n):
    return "gabarito/%s" % ETAPAS[n - 1][3].split("/", 1)[1]
