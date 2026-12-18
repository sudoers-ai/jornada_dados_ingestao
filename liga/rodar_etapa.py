# -*- coding: utf-8 -*-
"""Roda o SEU coletor de uma etapa:  make coletar e=1  (chama coleta/etapaN_*.py)."""
import os
import runpy
import sys

from liga.comum import R, F
from liga.etapas import ETAPAS, arquivo_aluno
from liga.comum import RAIZ


def main():
    try:
        n = int(sys.argv[1])
        assert 1 <= n <= len(ETAPAS)
    except (IndexError, ValueError, AssertionError):
        print("uso: make coletar e=<numero da etapa, de 1 a %d>" % len(ETAPAS))
        return 2
    caminho = os.path.join(RAIZ, arquivo_aluno(n))
    try:
        runpy.run_path(caminho, run_name="__main__")
    except NotImplementedError as e:
        print("%s❌ %s ainda nao esta completo: %s%s" % (R, arquivo_aluno(n), e, F))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
