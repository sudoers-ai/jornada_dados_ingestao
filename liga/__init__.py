# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina de Ingestao. Nos seus coletores (coleta/*.py):

    from liga import LOJA, sessao, salvar, ler, reiniciar_loja, estatisticas_loja, COLETOR_VERSAO

Veja liga/comum.py: sao poucas linhas. A coleta fica em dados/coleta.db, que e
o estado que a conferencia olha.
"""
from liga.comum import (LOJA, COLETOR_VERSAO, sessao, salvar, ler, conexao,   # noqa: F401
                        reiniciar_loja, estatisticas_loja)
from liga.conferir import conferir, conferiu                                   # noqa: F401
from liga.progresso import progresso                                           # noqa: F401
