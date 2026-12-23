# -*- coding: utf-8 -*-
"""
Roda os coletores de referencia (gabarito/), em ordem, e confere cada etapa.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha

Antes de cada etapa, prova que a conferencia REPROVA sem a coleta (subir o
ambiente nao basta). Apaga a coleta do aluno (dados/coleta.db) no comeco.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.comum import C, DB, F, R, V      # noqa: E402
from liga.conferir import conferiu         # noqa: E402
from liga.etapas import ETAPAS             # noqa: E402


def main():
    so_reprova = "--so-reprova" in sys.argv
    if os.path.isfile(DB):
        os.remove(DB)
    for n, nome, *_ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa antes de coletar qualquer coisa%s" % (R, n, F))
            return 1
        print("%s· a etapa %d reprova sem coleta (como esperado)%s" % (C, n, F))
        if so_reprova:
            continue
        from liga.gabarito import aplicar  # so existe na prova privada
        if not aplicar(n, conferir_depois=True):
            print("%s❌ a etapa %d nao passou com o coletor de referencia%s" % (R, n, F))
            return 1
    if so_reprova:
        print()
        print("%s✅ todas as %d etapas reprovam sem coleta%s" % (V, len(ETAPAS), F))
        return 0
    print()
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
