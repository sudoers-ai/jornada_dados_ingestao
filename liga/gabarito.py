# -*- coding: utf-8 -*-
"""
Roda o coletor de referencia de uma etapa:  make gabarito e=1

E o mesmo que o seu coletor deveria fazer. Serve para destravar: deixa o estado
que a etapa seguinte espera. O seu arquivo em coleta/ nao e alterado.
"""
import importlib.util
import os
import sys
import time

from liga.comum import C, F, R, RAIZ, V
from liga.conferir import conferiu
from liga.etapas import ETAPAS, arquivo_gabarito


def aplicar(etapa, conferir_depois=True):
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("uso: make gabarito e=<numero da etapa, de 1 a %d>" % len(ETAPAS))
        return False
    caminho = os.path.join(RAIZ, arquivo_gabarito(etapa))
    print("%srodando %s ...%s" % (C, arquivo_gabarito(etapa), F), flush=True)
    inicio = time.time()
    spec = importlib.util.spec_from_file_location("gabarito_%d" % etapa, caminho)
    modulo = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(modulo)
        modulo.coletar()
    except Exception as e:      # noqa: BLE001
        print("%s❌ o coletor parou: %s%s" % (R, str(e).splitlines()[-1][:200], F))
        return False
    print("%s✅ %s rodado%s %s(%.0fs)%s" % (V, arquivo_gabarito(etapa), F, C, time.time() - inicio, F))
    return conferiu(etapa, silencioso=False) if conferir_depois else True


if __name__ == "__main__":
    raise SystemExit(0 if aplicar(sys.argv[1] if len(sys.argv) > 1 else "") else 1)
