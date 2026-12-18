# -*- coding: utf-8 -*-
"""
Extensao da disciplina de Ingestao sobre o MOMENTO da Liga.

O catalogo da loja falsa passa a vir do MOMENTO congelado da Liga (os 200
produtos do universo canonico, semente 42), entregue pela imagem so-de-dados
liga-dados num volume montado em /momento. Esta extensao NAO altera nenhuma
linha do momento: ela so LE os 200 produtos e ACRESCENTA o que e proprio da
coleta na web e nao existe no momento:

  - o preco de ONTEM e quais produtos tiveram reajuste HOJE (1 a cada 8);
  - quais paginas foram redesenhadas, movendo o preco de lugar (1 a cada 16);
  - os 30 produtos do PARCEIRO (um catalogo externo, fora do momento).

Tudo deterministico e so com a biblioteca padrao: a loja nao instala nada.
A semente das escolhas proprias da disciplina e derivada de 42, para nao se
confundir com a do momento.
"""
import csv
import glob
import os
import random

SEMENTE_EXT = 42          # semente propria da extensao (derivada do universo)
SEMENTE_PARCEIRO = 7      # o catalogo do parceiro: outra loja, fora do momento
N_PARCEIRO = 30
HOJE = "2026-09-01"       # o "hoje" fixo do momento v1-padrao-2026-09
ONTEM = "2026-08-31"

# As 12 categorias do universo da Liga (iguais as do gerador canonico); usadas
# como reserva caso categorias.csv do momento nao esteja presente.
CATEGORIAS = {
    1: "Eletronicos", 2: "Vestuario", 3: "Livros", 4: "Alimentos",
    5: "Moveis", 6: "Informatica", 7: "Beleza", 8: "Esportes",
    9: "Brinquedos", 10: "Ferramentas", 11: "Automotivo", 12: "Pet",
}
CATEGORIA_SINGULAR = {
    "Eletronicos": "Eletronico", "Vestuario": "Vestuario", "Livros": "Livro",
    "Alimentos": "Alimento", "Moveis": "Movel", "Informatica": "Item",
    "Beleza": "Cosmetico", "Esportes": "Esportivo", "Brinquedos": "Brinquedo",
    "Ferramentas": "Ferramenta", "Automotivo": "Acessorio", "Pet": "Item",
}
PALAVRAS = (
    "Alfa", "Beta", "Gama", "Delta", "Omega", "Nimbus", "Orion", "Vortex",
    "Lumen", "Terra", "Aqua", "Solaris", "Zephyr", "Titan", "Nova", "Prisma",
    "Atlas", "Corvo", "Lince", "Jade", "Ambar", "Onix", "Quartzo", "Cobre",
)


# --- quem mudou HOJE e quais paginas foram redesenhadas (propriedade da coleta) ---
def mudou_hoje(pid):
    """1 a cada 8 produtos (ids 8,16,...,200) teve reajuste de preco hoje."""
    return pid % 8 == 0


def pagina_redesenhada(pid):
    """1 a cada 16 produtos (ids 16,32,...,192) teve a pagina redesenhada."""
    return pid % 16 == 0


# --- leitura do MOMENTO -----------------------------------------------------
# Os CSV do momento sao SEM CABECALHO e na ordem da chave (o mesmo formato que
# o PostgreSQL produz com COPY). As colunas vem do MOMENTO.json:
#   produtos.csv   : id, id_categoria, descricao, valor_unit
#   categorias.csv : id, descricao


def diretorio_momento(momento, raiz_env="LIGA_MOMENTO_DIR"):
    """Onde estao os arquivos do momento, na ordem de preferencia.

    O momento vem da imagem so-de-dados liga-dados, que o docker-compose
    monta como volume em /momento. LIGA_MOMENTO_DIR aponta a raiz (default
    /momento).
    """
    candidatos = []
    env = os.getenv(raiz_env)
    if env:
        candidatos += [os.path.join(env, momento), env]
    candidatos += [
        os.path.join("/momento", momento),
        os.path.join("/opt/liga/momentos", momento),
    ]
    for d in candidatos:
        if os.path.isdir(d) and os.path.isfile(os.path.join(d, "produtos.csv")):
            return d
    # ultimo recurso: um unico momento presente, mesmo com outro nome de pasta
    for base in ("/momento", "/opt/liga/momentos", env):
        if base and os.path.isdir(base):
            subs = [p for p in glob.glob(os.path.join(base, "*")) if os.path.isdir(p)]
            if len(subs) == 1 and os.path.isfile(os.path.join(subs[0], "produtos.csv")):
                return subs[0]
    return None


def _categorias_momento(d):
    """Mapa id_categoria -> nome, lido de categorias.csv (id, descricao).
    Cai no mapa fixo da Liga se o arquivo nao existir."""
    caminho = os.path.join(d, "categorias.csv")
    mapa = {}
    if os.path.isfile(caminho):
        with open(caminho, encoding="utf-8") as f:
            for campos in csv.reader(f):
                if len(campos) >= 2:
                    mapa[int(campos[0])] = campos[1]
    return mapa or dict(CATEGORIAS)


def ler_produtos_momento(momento):
    """Le os 200 produtos do momento e devolve so o que a loja usa:
    id, id_categoria, categoria, nome, preco. Nao altera o momento."""
    d = diretorio_momento(momento)
    if not d:
        raise FileNotFoundError(
            "nao encontrei o momento '%s'. Rode: make instalar  "
            "(ou aponte LIGA_MOMENTO_DIR para a pasta com produtos.csv)" % momento)
    cats = _categorias_momento(d)
    produtos = []
    with open(os.path.join(d, "produtos.csv"), encoding="utf-8") as f:
        for campos in csv.reader(f):
            if len(campos) < 4:
                continue
            pid, cid, descricao, valor = campos[0], campos[1], campos[2], campos[3]
            cid = int(cid)
            produtos.append({
                "id": int(pid),
                "id_categoria": cid,
                "categoria": cats.get(cid, CATEGORIAS.get(cid, str(cid))),
                "nome": descricao,
                "preco": round(float(valor), 2),
            })
    produtos.sort(key=lambda p: p["id"])
    return produtos


# --- montagem do catalogo da loja (momento + extensao) ----------------------
def _preco_ontem(preco, mudou):
    """Para quem mudou hoje, o preco de ONTEM era menor (o reajuste de hoje
    foi +10% +R$1, como a loja sempre fez). Para os demais, ontem == hoje."""
    if not mudou:
        return preco
    return round((preco - 1.0) / 1.10, 2)


def catalogo_da_loja(momento):
    """Os 200 produtos da loja, a partir do momento, com o preco de ontem e a
    marca de quem mudou hoje. O momento nao e tocado."""
    base = ler_produtos_momento(momento)
    itens = []
    for p in base:
        pid = p["id"]
        mudou = mudou_hoje(pid)
        itens.append({
            "id": pid,
            "id_categoria": p["id_categoria"],
            "categoria": p["categoria"],
            "nome": p["nome"],
            "preco": p["preco"],
            "preco_ontem": _preco_ontem(p["preco"], mudou),
            "atualizado_em": HOJE if mudou else ONTEM,
        })
    return itens


def catalogo_parceiro():
    """Os 30 produtos do parceiro: um catalogo EXTERNO, fora do momento,
    gerado de forma deterministica com semente propria."""
    rnd = random.Random(SEMENTE_PARCEIRO)
    itens = []
    for pid in range(1, N_PARCEIRO + 1):
        cid = rnd.randint(1, len(CATEGORIAS))
        cat = CATEGORIAS[cid]
        preco = round(rnd.uniform(9.9, 4999.0), 2)
        itens.append({
            "id": pid,
            "id_categoria": cid,
            "categoria": cat,
            "nome": "%s %s %d" % (rnd.choice(PALAVRAS), CATEGORIA_SINGULAR[cat], pid),
            "preco": preco,
            "preco_ontem": preco,
            "atualizado_em": ONTEM,
        })
    return itens
