# -*- coding: utf-8 -*-
"""
O que a disciplina poe na sua mao. Nos seus coletores (coleta/*.py):

    from liga import LOJA, sessao, salvar, ler, reiniciar_loja, estatisticas_loja

    sessao()             -> uma requests.Session (reaproveita a conexao)
    salvar(tab, linhas)  -> grava uma lista de dicionarios na tabela tab (SQLite, em dados/)
    ler(tab)             -> le a tabela tab de volta, como lista de dicionarios
    reiniciar_loja()     -> zera os contadores de pedidos da loja
    estatisticas_loja()  -> requisicoes e recusas da loja, num dicionario

A coleta fica em dados/coleta.db (fora do git): e o ESTADO que a conferencia
olha. O endereco da loja vem do Docker (LOJA_URL); nada sai para a internet.
"""
import json
import os
import sqlite3

V, R, A, C, N, F = "\033[92m", "\033[91m", "\033[93m", "\033[96m", "\033[1m", "\033[0m"

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOJA = os.getenv("LOJA_URL", "http://loja:8000")
COLETOR_VERSAO = "coletor-1.0"
DADOS = os.path.join(RAIZ, "dados")
DB = os.path.join(DADOS, "coleta.db")

_SESSAO = None


def sessao():
    global _SESSAO
    if _SESSAO is None:
        import requests
        _SESSAO = requests.Session()
        _SESSAO.headers["User-Agent"] = "coletor-liga/1.0 (+aula de ingestao)"
    return _SESSAO


def conexao():
    os.makedirs(DADOS, exist_ok=True)
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def salvar(tabela, linhas):
    """Grava do zero: apaga a tabela e insere as linhas (uma lista de dicionarios)."""
    linhas = list(linhas)
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("DROP TABLE IF EXISTS %s" % tabela)
        if not linhas:
            con.commit()
            return 0
        colunas = list(linhas[0].keys())
        cur.execute("CREATE TABLE %s (%s)" % (tabela, ", ".join('"%s"' % c for c in colunas)))
        cur.executemany(
            "INSERT INTO %s (%s) VALUES (%s)" % (tabela, ", ".join('"%s"' % c for c in colunas),
                                                 ", ".join(["?"] * len(colunas))),
            [[_simples(l.get(c)) for c in colunas] for l in linhas])
        con.commit()
    finally:
        con.close()
    if tabela == "parceiro_produtos":
        _guardar_ritmo()
    return len(linhas)


def _guardar_ritmo():
    """Os contadores da loja zeram quando o ambiente para (make derruba). O ritmo da
    coleta do parceiro fica guardado junto dela, para a etapa 3 valer ao voltar."""
    try:
        contadores = [estatisticas_loja()]
    except Exception:           # noqa: BLE001  sem resposta da loja, a conferencia pergunta a ela
        contadores = []
    salvar("parceiro_ritmo", contadores)


def _simples(v):
    return json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v


def tem_tabela(con, nome):
    return con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (nome,)).fetchone() is not None


def ler(tabela):
    con = conexao()
    try:
        if not tem_tabela(con, tabela):
            return []
        return [dict(r) for r in con.execute("SELECT * FROM %s" % tabela).fetchall()]
    finally:
        con.close()


def reiniciar_loja():
    sessao().post(LOJA + "/admin/reiniciar", timeout=10)


def estatisticas_loja():
    return sessao().get(LOJA + "/admin/estatisticas", timeout=10).json()
