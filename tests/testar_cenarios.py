# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem roda PASTA/j1.py como chamados/j1.py e confere que passa;
                                    PASTA/j1.erradaN.py deve REPROVAR

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json, chamados/ e dados/chamados.db) e guardado e devolvido no fim.
"""
import contextlib
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                          # noqa: E402
from liga.comum import C, F, R, V                  # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def aplicar(caminho, c):
    destino = os.path.join(cenarios.TRABALHO, c + ".py")
    os.makedirs(cenarios.TRABALHO, exist_ok=True)
    shutil.copyfile(caminho, destino)
    p = subprocess.run([sys.executable, "-c",
                        "import runpy; runpy.run_path(%r, run_name='__main__')" % destino],
                       cwd=RAIZ, capture_output=True, text=True)
    return p.returncode, (p.stderr.strip().splitlines() or [""])[-1]


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados", os.path.join("dados", "chamados.db")):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, os.path.basename(nome)))
        elif os.path.isfile(origem):
            shutil.copy2(origem, os.path.join(guarda, os.path.basename(nome)))

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    tem = []
    try:
        rodar("abrir", "0")
        cenarios.apagar_tabelas("")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            if rodar("conferir", c)[0] == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima)
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                else:
                    cod, erro = aplicar(sol, c)
                    if cod != 0:
                        falhou(c, "a solucao deu erro: " + erro)
                    elif rodar("conferir", c)[0] != 0:
                        falhou(c, "a solucao nao passou")
                    else:
                        print("  %s✅%s %s aprova a solucao" % (V, F, c))
                for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                    cod, erro = aplicar(errada, c)
                    if cod == 0 and rodar("conferir", c)[0] == 0:
                        falhou(c, "a solucao errada %s passou" % os.path.basename(errada))
                    else:
                        print("  %s✅%s %s reprova %s" % (V, F, c, os.path.basename(errada)))
            rodar("abrir", "0")
        sobra = cenarios.tabelas_chamados()
        if sobra:
            falhou("c=0", "o desfazer deixou tabelas: " + ", ".join(sobra))
    finally:
        rodar("abrir", "0")
        cenarios.apagar_tabelas("")
        for nome in (".cenarios.json", "chamados", os.path.join("dados", "chamados.db")):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, os.path.basename(nome))
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
