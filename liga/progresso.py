# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso"""
from liga.comum import C, F, N, V
from liga.conferir import conferiu
from liga.etapas import ETAPAS


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n, nome, *_ in ETAPAS:
        ok = conferiu(n)
        if ok:
            feitas += 1
            estado = "%s✅ concluida%s" % (V, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-20s %s" % (n, nome, estado))
    total = len(ETAPAS)
    print()
    print("  %s  %d de %d etapas concluidas" % ("█" * feitas + "░" * (total - feitas), feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os chamados: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
