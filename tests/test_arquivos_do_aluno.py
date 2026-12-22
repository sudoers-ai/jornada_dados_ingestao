# -*- coding: utf-8 -*-
"""
Os arquivos que o aluno preenche ficam iguais aos que ele ja tem. Qualquer
mudanca neles (mesmo num comentario) faz o "git pull" de quem ja preencheu ser
abortado, e quem descarta o arquivo para atualizar perde o que escreveu.

    python3 tests/test_arquivos_do_aluno.py
"""
import os
import subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# arquivo -> objeto git da versao que os alunos ja tem
ARQUIVOS = {
    "coleta/etapa1_api.py": "01936144722383d105aabeeca54b3f6bd24a39e7",
    "coleta/etapa2_crawler.py": "61ce00ffbd58bdc079f30a1ec0c0cecd71c8916e",
    "coleta/etapa3_ritmo.py": "4895995b0ec6a6d34e972714d701f72229ace68b",
    "coleta/etapa4_mudou.py": "258c0d08693548b8fe33976b1b81cd2a55084c08",
    "coleta/etapa5_proveniencia.py": "689c92b84b3aa5f5ca25b4f7531ad338d964e5e8",
    "coleta/etapa6_incremental.py": "bb51a84d8cfe0ed64c59dc4c6022919ed912fff6",
}


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True)


def test_arquivos_do_aluno_nao_mudam():
    if not os.path.exists(os.path.join(RAIZ, ".git")):
        print("sem .git: nada a conferir")
        return
    mudados = [f for f, blob in sorted(ARQUIVOS.items())
               if git("rev-parse", ":" + f).stdout.strip() != blob]
    assert not mudados, ("mudou arquivo que o aluno preenche (o git pull de quem ja "
                         "preencheu aborta): " + ", ".join(mudados))


if __name__ == "__main__":
    try:
        test_arquivos_do_aluno_nao_mudam()
    except AssertionError as e:
        print("❌ %s" % e)
        raise SystemExit(1)
    print("✅ os arquivos que o aluno preenche continuam como ele os tem")
