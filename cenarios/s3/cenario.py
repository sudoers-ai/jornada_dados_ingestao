# -*- coding: utf-8 -*-
"""s3: paginas do layout novo movem o preco; o coletor grava 0 e nao avisa, em vez de separar."""
from liga.cenarios import Recusa, apagar_tabelas, ler_chamado, salvar_chamado, tabelas_chamados
from liga.conferir import HOJE, IDS, REDESENHADAS


def abrir():
    salvar_chamado("chamado_s3_aberto", [{"c": "s3"}])


def desfazer():
    apagar_tabelas("chamado_s3")


def conferir(aberto_em):
    if "chamado_s3_aberto" not in tabelas_chamados():
        raise Recusa("o chamado s3 nao esta montado: abra de novo com make cenario c=s3")
    bons = ler_chamado("chamado_s3")
    mudou = ler_chamado("chamado_s3_mudou")
    if bons is None or mudou is None:
        raise Recusa("ainda nao rodou o coletor: make rodar f=chamados/s3.py")
    r = []
    red = set(REDESENHADAS)
    esperados = IDS - red
    zerados = 0
    for l in bons:
        try:
            if float(l.get("preco")) <= 0:
                zerados += 1
        except (TypeError, ValueError):
            zerados += 1
    if zerados:
        r.append((False, "%d produto(s) foram gravados com preco zerado: o dado ruim nao pode entrar" % zerados))
    else:
        r.append((True, "nenhum produto foi gravado com preco invalido"))
    ids_bons = {l.get("id") for l in bons}
    if ids_bons != esperados or len(bons) != len(esperados):
        r.append((False, "o que foi entregue nao sao so os %d produtos de pagina normal (sao %d)"
                  % (len(esperados), len(bons))))
    else:
        ruins = sum(1 for l in bons if abs(float(l["preco"]) - HOJE[l["id"]]["preco"]) > 0.005)
        r.append((ruins == 0, "os %d produtos de pagina normal vieram certos" % len(esperados) if ruins == 0
                  else "%d produto(s) entregue(s) com preco diferente da loja" % ruins))
    ids_mudou = {l.get("id") for l in mudou}
    if ids_mudou != red:
        r.append((False, "o aviso de paginas que mudaram tem %d; o esperado sao %d "
                  "(as que trocaram o preco de lugar)" % (len(ids_mudou), len(red))))
    else:
        r.append((True, "as %d paginas que mudaram foram separadas e avisadas, nao gravadas vazias" % len(red)))
    return r
