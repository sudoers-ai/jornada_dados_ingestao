# -*- coding: utf-8 -*-
"""
Arquivos que o aluno ja tem ainda citam o atalho antigo do gabarito. Ele tem de
responder so com o aviso: sem erro do make e sem rodar mais nada.

    python3 tests/test_aviso_gabarito.py
"""
import os
import re
import subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRASE = "O gabarito não vem com o curso. Travou? Leia a «Ajuda» do README."


def test_atalho_antigo_so_avisa():
    # como no terminal do aluno: sem o que o make de fora exporta
    env = {k: v for k, v in os.environ.items() if k not in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL", "e")}
    for extra in ([], ["e=1"], ["e=N"]):
        r = subprocess.run(["make", "gabarito"] + extra, cwd=RAIZ, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        obtido = (r.returncode, r.stdout.decode("utf-8"), r.stderr.decode("utf-8"))
        assert obtido == (0, FRASE + "\n", ""), (
            "o atalho antigo %s devia so avisar; veio (saida, stdout, stderr) = %r" % (extra, obtido))


def test_secao_citada_existe_no_readme():
    secao = re.search("«([^»]+)»", FRASE).group(1)
    with open(os.path.join(RAIZ, "README.md"), encoding="utf-8") as fh:
        readme = fh.read()
    assert re.search(r"^#{1,6} +%s *$" % re.escape(secao), readme, re.M), (
        "o aviso manda ler «%s», que nao e secao do README" % secao)


if __name__ == "__main__":
    try:
        test_atalho_antigo_so_avisa()
        test_secao_citada_existe_no_readme()
    except AssertionError as e:
        print("❌ %s" % e)
        raise SystemExit(1)
    print("✅ o atalho antigo do gabarito so avisa")
