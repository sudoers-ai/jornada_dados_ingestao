# -*- coding: utf-8 -*-
"""
A prova de cada etapa:  make conferir e=1   (ou  make conferir  para todas).

A conferencia olha o ESTADO que voce coletou (dados/coleta.db) e compara com
a loja, por NUMEROS EXATOS. Como a loja e deterministica (semente fixa), o
repositorio sabe quantos produtos existem, quantos mudaram e quais paginas
foram redesenhadas. Se o seu numero for diferente, o coletor fez algo que o
roteiro nao pede -- e a conferencia da a pista.

Sem coletar nada, toda etapa REPROVA: subir o ambiente nao basta.
"""
import datetime
import sys

from liga.comum import A, C, COLETOR_VERSAO, F, LOJA, N, R, V, ler, estatisticas_loja, sessao
from liga.etapas import ETAPAS, arquivo_aluno, pasta
from loja import catalogo as cat

TOTAL = cat.N_PRODUTOS            # 200
N_PARCEIRO = cat.N_PARCEIRO       # 30
N_ALTERADOS = len(cat.ALTERADOS_HOJE)   # 25
REDESENHADAS = set(cat.REDESENHADAS)    # 12 ids
IDS = set(range(1, TOTAL + 1))

HOJE = {p["id"]: cat.publico(p) for p in cat.PRODUTOS}
PARCEIRO = {p["id"]: cat.publico(p) for p in cat.PARCEIRO}


class _Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _ids(linhas):
    return [l.get("id") for l in linhas]


def _precisa_coletar(rel, etapa, linhas):
    if not linhas:
        rel.erro("ainda nao ha coleta para a etapa %d" % etapa,
                 "rode o seu coletor: make coletar e=%d  (o arquivo e %s)" % (etapa, arquivo_aluno(etapa)))
        return True
    return False


def _confere_ids(rel, linhas, esperados, nome):
    ids = _ids(linhas)
    unicos = set(ids)
    if len(ids) != len(esperados) or len(unicos) != len(esperados):
        rel.erro("%s: %d linhas (%d ids distintos); o esperado sao %d, sem repeticao"
                 % (nome, len(ids), len(unicos), len(esperados)))
        return False
    if unicos != esperados:
        faltam = sorted(esperados - unicos)[:5]
        sobram = sorted(unicos - esperados)[:5]
        rel.erro("%s: os ids nao batem" % nome,
                 "faltam: %s ..." % faltam if faltam else "sobram: %s ..." % sobram)
        return False
    rel.ok("%s: %d produtos, sem repeticao, todos os ids" % (nome, len(esperados)))
    return True


def _confere_campos(rel, linhas, verdade, nome, campos=("nome", "categoria", "preco")):
    ruins = 0
    for l in linhas:
        v = verdade.get(l.get("id"))
        if v is None:
            ruins += 1
            continue
        for c in campos:
            if c == "preco":
                p = _num(l.get("preco"))
                if p is None or abs(p - v["preco"]) > 0.005:
                    ruins += 1
                    break
            elif str(l.get(c)) != str(v.get(c)):
                ruins += 1
                break
    if ruins:
        rel.erro("%s: %d produto(s) com campo diferente da loja" % (nome, ruins),
                 "confira: nome, categoria e preco de cada produto, como vem da fonte")
    else:
        rel.ok("%s: os campos batem com os da loja (nome, categoria, preco)" % nome)
    return not ruins


def _etapa1(rel):
    linhas = ler("api_produtos")
    if _precisa_coletar(rel, 1, linhas):
        return
    if _confere_ids(rel, linhas, IDS, "api_produtos"):
        _confere_campos(rel, linhas, HOJE, "api_produtos")


def _etapa2(rel):
    linhas = ler("html_produtos")
    if _precisa_coletar(rel, 2, linhas):
        return
    if _confere_ids(rel, linhas, IDS, "html_produtos"):
        _confere_campos(rel, linhas, HOJE, "html_produtos")


def _etapa3(rel):
    linhas = ler("parceiro_produtos")
    if _precisa_coletar(rel, 3, linhas):
        return
    try:
        # o ritmo guardado com a coleta; sem ele (coleta antiga), os contadores da loja
        est = (ler("parceiro_ritmo") or [estatisticas_loja()])[0]
    except Exception as e:      # noqa: BLE001
        rel.erro("nao consegui ler as estatisticas da loja: %s" % str(e).splitlines()[0][:100],
                 "a loja esta no ar? make status")
        return
    if _confere_ids(rel, linhas, set(range(1, N_PARCEIRO + 1)), "parceiro_produtos"):
        _confere_campos(rel, linhas, PARCEIRO, "parceiro_produtos")
    if est.get("requisicoes_parceiro", 0) <= 0:
        rel.erro("a loja do parceiro nao recebeu nenhum pedido seu",
                 "o coletor precisa comecar com reiniciar_loja() e buscar no /parceiro/api/produtos")
    elif est.get("recusas_parceiro", 0) != 0:
        rel.erro("o parceiro recusou %d pedido(s) por excesso (429)" % est["recusas_parceiro"],
                 "respeite o Crawl-delay do /parceiro/robots.txt: espere entre os pedidos e tente de novo no 429")
    else:
        rel.ok("o parceiro atendeu os %d pedido(s) e nao recusou nenhum por excesso"
               % est["requisicoes_parceiro"])


def _etapa4(rel):
    extraidos = ler("v2_produtos")
    quebrados = ler("quebrados")
    if not extraidos and not quebrados:
        return _precisa_coletar(rel, 4, [])
    ids_quebrados = set(_ids(quebrados))
    if ids_quebrados != REDESENHADAS:
        rel.erro("as paginas que quebraram nao foram detectadas direito: %d marcada(s), esperado %d"
                 % (len(ids_quebrados), len(REDESENHADAS)),
                 "sao as paginas em que o preco mudou de lugar; o extrator deve avisar, nao gravar vazio")
    else:
        rel.ok("as %d paginas redesenhadas foram detectadas (tabela quebrados)" % len(REDESENHADAS))
    esperados_ok = IDS - REDESENHADAS
    if _confere_ids(rel, extraidos, esperados_ok, "v2_produtos"):
        _confere_campos(rel, extraidos, HOJE, "v2_produtos")
    vazios = [l.get("id") for l in extraidos if _num(l.get("preco")) is None]
    intrusos = [l.get("id") for l in extraidos if l.get("id") in REDESENHADAS]
    if vazios:
        rel.erro("%d produto(s) gravado(s) com preco vazio em v2_produtos: isso e o que nao pode acontecer"
                 % len(vazios))
    elif intrusos:
        rel.erro("%d pagina(s) redesenhada(s) entraram em v2_produtos como se tivessem sido lidas"
                 % len(intrusos))


def _etapa5(rel):
    linhas = ler("proveniencia")
    if _precisa_coletar(rel, 5, linhas):
        return
    if not _confere_ids(rel, linhas, IDS, "proveniencia"):
        return
    _confere_campos(rel, linhas, HOJE, "proveniencia")
    faltam_meta = [l.get("id") for l in linhas
                   if not l.get("url") or not l.get("coletado_em") or not l.get("coletor_versao")]
    if faltam_meta:
        rel.erro("%d linha(s) sem proveniencia (url, coletado_em ou coletor_versao)" % len(faltam_meta))
        return
    rel.ok("toda linha tem url, hora da coleta e versao do coletor")
    versoes = {str(l.get("coletor_versao")) for l in linhas}
    if versoes != {COLETOR_VERSAO}:
        rel.erro("a versao do coletor nao e a mesma em todas as linhas: %s" % sorted(versoes),
                 "use liga.COLETOR_VERSAO ('%s')" % COLETOR_VERSAO)
    else:
        rel.ok("a versao do coletor e '%s' em todas as linhas" % COLETOR_VERSAO)
    datas_ruins = []
    for l in linhas:
        try:
            datetime.datetime.fromisoformat(str(l.get("coletado_em")))
        except ValueError:
            datas_ruins.append(l.get("id"))
    if datas_ruins:
        rel.erro("%d linha(s) com coletado_em que nao e uma data/hora ISO" % len(datas_ruins))
    urls_ruins = [l.get("id") for l in linhas if str(l.get("url")).rstrip("/").rsplit("/", 1)[-1] != str(l.get("id"))
                  or "/produto/" not in str(l.get("url"))]
    if urls_ruins:
        rel.erro("%d url(s) nao apontam para /produto/{id} do produto da linha" % len(urls_ruins))
        return
    rel.ok("cada url aponta para a pagina /produto/{id} do proprio produto")
    # volta a origem: tira 3 amostras e confere que a loja devolve aquele produto
    amostra = sorted(linhas, key=lambda l: l.get("id"))[:: max(1, len(linhas) // 3)][:3]
    try:
        for l in amostra:
            html = sessao().get(str(l.get("url")), timeout=10).text
            if str(l.get("nome")) not in html:
                rel.erro("a url do produto %s nao devolve a pagina dele" % l.get("id"))
                return
        rel.ok("abrindo 3 urls coletadas, a loja devolve a pagina original (volta-se a origem)")
    except Exception as e:      # noqa: BLE001
        rel.erro("nao consegui reabrir as urls coletadas: %s" % str(e).splitlines()[0][:100],
                 "a loja esta no ar? make status")


def _etapa6(rel):
    catalogo = ler("catalogo")
    execucoes = ler("execucoes")
    if _precisa_coletar(rel, 6, catalogo):
        return
    if _confere_ids(rel, catalogo, IDS, "catalogo"):
        _confere_campos(rel, catalogo, HOJE, "catalogo")
    linha6 = [e for e in execucoes if str(e.get("etapa")) == "6"]
    if not linha6:
        rel.erro("falta registrar a execucao da etapa 6 (tabela execucoes, com atualizados)",
                 "use registrar_execucao(6, atualizados=...) ao fim do coletor")
        return
    atualizados = _num(linha6[-1].get("atualizados"))
    if atualizados is None or int(atualizados) != N_ALTERADOS:
        rel.erro("a carga incremental atualizou %s produto(s); o esperado sao %d (so o que mudou desde ontem)"
                 % ("?" if atualizados is None else int(atualizados), N_ALTERADOS),
                 "parta do catalogo de ontem e aplique so /api/alteracoes; nao recarregue os %d" % TOTAL)
    else:
        rel.ok("a carga incremental atualizou so os %d produtos que mudaram, e o resultado e o de hoje"
               % N_ALTERADOS)


_CONFERE = {1: _etapa1, 2: _etapa2, 3: _etapa3, 4: _etapa4, 5: _etapa5, 6: _etapa6}


def conferiu(etapa=None, silencioso=True):
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, *_ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    rel = _Relatorio()
    try:
        _CONFERE[etapa](rel)
    except Exception as e:      # noqa: BLE001
        rel.erro("a conferencia parou: %s" % (str(e).splitlines() or [repr(e)])[0][:140],
                 "a loja esta no ar? make status")
    if not silencioso:
        nome = ETAPAS[etapa - 1][1]
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, nome, F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s   🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.\n"
                  "   Leia o «Quando dá errado» do curso, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia\n"
                  "   no privado ao entrar na Liga): cole essa saída e marque o Oráculo.\n"
                  "   Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.%s"
                  % (C, etapa, F))
            print()
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), etapa, F))
        else:
            print("%s✅ Etapa %d concluida!%s" % (V, etapa, F))
        print()
    return not rel.pend


def conferir(etapa=None):
    conferiu(etapa, silencioso=False)


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
