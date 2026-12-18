# -*- coding: utf-8 -*-
"""
Introspeccao do MOMENTO que a loja carregou:

    python -m loja.momento qual        imprime o nome do momento e onde ele esta
    python -m loja.momento conferir     confere que o momento bate com o esperado

O momento vem imutavel da familia de imagens (liga-base). A loja so le; nunca
altera uma linha dele.
"""
import hashlib
import json
import os
import sys

from gerador import extensao_ingestao as ext

MOMENTO = os.getenv("MOMENTO", "v1-padrao-2026-09")


def _dir():
    return ext.diretorio_momento(MOMENTO)


def qual():
    # imprime SO o nome do momento (o liga.mk usa esta saida em
    # liga-momento-instalado / conferir-momento).
    print(MOMENTO)
    return 0


def conferir():
    d = _dir()
    if not d:
        print("❌ momento '%s' nao encontrado: make instalar" % MOMENTO)
        return 1
    produtos = ext.ler_produtos_momento(MOMENTO)
    if len(produtos) != 200:
        print("❌ o momento tem %d produtos; o esperado sao 200" % len(produtos))
        return 1
    # se houver MOMENTO.json com o sha256 de produtos.csv, confere
    mj = os.path.join(d, "MOMENTO.json")
    caminho = os.path.join(d, "produtos.csv")
    if os.path.isfile(mj):
        try:
            meta = json.load(open(mj, encoding="utf-8"))
        except ValueError:
            meta = {}
        esperado = _sha_esperado(meta, "produtos")
        if esperado:
            got = _sha256(caminho)
            if got != esperado:
                print("❌ o produtos.csv nao bate com o MOMENTO.json (banco de outro momento?)")
                print("   rode: make restaurar-momento")
                return 1
    print("✅ momento %s: 200 produtos, integro" % MOMENTO)
    return 0


def _sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def _sha_esperado(meta, tabela):
    # tolerante ao formato do MOMENTO.json: procura o sha256 de produtos
    for chave in ("sha256", "arquivos", "tabelas", "files"):
        v = meta.get(chave)
        if isinstance(v, dict):
            for nome, info in v.items():
                if tabela in nome:
                    return info if isinstance(info, str) else info.get("sha256")
    return None


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "qual"
    raise SystemExit({"qual": qual, "conferir": conferir}.get(cmd, qual)())
