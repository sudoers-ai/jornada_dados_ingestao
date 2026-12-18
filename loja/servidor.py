# -*- coding: utf-8 -*-
"""
A loja falsa da Liga, servida com a biblioteca padrao do Python (sem instalar
nada). Tudo aqui dentro do Docker; nada vai para a internet.

O que ela oferece:

  HTML
    GET /                         a vitrine (links)
    GET /catalogo/pagina/{n}      uma pagina do catalogo, com links para os produtos
    GET /produto/{id}            a pagina de um produto (preco em <span class="preco">)
    GET /v2/produto/{id}         a MESMA pagina, depois do "redesign": em alguns
                                 produtos o preco mudou de lugar (<span class="valor">)
    GET /robots.txt
    GET /parceiro/robots.txt     tem Crawl-delay: o parceiro pede calma

  API (JSON)
    GET /api/produtos?pagina=N&tamanho=T     catalogo paginado
    GET /api/produtos/{id}                   um produto
    GET /api/catalogo-de-ontem               os 200 produtos com o preco de ONTEM (bulk)
    GET /api/alteracoes?desde=AAAA-MM-DD     so o que mudou depois da data
    GET /parceiro/api/produtos?pagina=N      o catalogo do parceiro (com LIMITE DE RITMO)
    GET /admin/estatisticas                  contadores (pedidos e recusas)
    POST /admin/reiniciar                    zera os contadores
"""
import json
import math
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from loja import catalogo as cat

INTERVALO_MIN = 0.4   # o parceiro recusa (429) pedidos a menos de 0,4 s de distancia
VERSAO = "loja-1.0"

ESTADO = {"requisicoes_total": 0, "requisicoes_parceiro": 0,
          "recusas_parceiro": 0, "ultimo_parceiro": 0.0}


def reiniciar():
    ESTADO.update(requisicoes_total=0, requisicoes_parceiro=0,
                  recusas_parceiro=0, ultimo_parceiro=0.0)


def _pagina(itens, qs, tamanho_padrao):
    try:
        pagina = int(qs.get("pagina", ["1"])[0])
        tamanho = int(qs.get("tamanho", [str(tamanho_padrao)])[0])
    except ValueError:
        return None
    if pagina < 1 or tamanho < 1:
        return None
    total = len(itens)
    paginas = max(1, math.ceil(total / tamanho))
    inicio = (pagina - 1) * tamanho
    fatia = itens[inicio:inicio + tamanho]
    return {"pagina": pagina, "tamanho": tamanho, "paginas": paginas,
            "total": total, "itens": [cat.publico(p) for p in fatia]}


def _produto_html(p, redesenhada):
    etiqueta = "valor" if redesenhada else "preco"
    return (
        "<!doctype html><html lang='pt-br'><head><meta charset='utf-8'>"
        "<title>%s</title></head><body>"
        "<h1 class='nome'>%s</h1>"
        "<p class='categoria'>%s</p>"
        "<span class='%s'>R$ %.2f</span>"
        "<span class='sku'>SKU-%04d</span>"
        "<a class='voltar' href='/catalogo/pagina/1'>voltar</a>"
        "</body></html>" % (p["nome"], p["nome"], p["categoria"], etiqueta, p["preco"], p["id"])
    )


def _listagem_html(dados):
    linhas = "".join(
        "<li><a class='produto' href='/produto/%d'>%s</a> "
        "<span class='categoria'>%s</span></li>" % (p["id"], p["nome"], p["categoria"])
        for p in dados["itens"])
    nav = ""
    if dados["pagina"] < dados["paginas"]:
        nav = "<a class='proxima' href='/catalogo/pagina/%d'>proxima</a>" % (dados["pagina"] + 1)
    return (
        "<!doctype html><html lang='pt-br'><head><meta charset='utf-8'>"
        "<title>Catalogo - pagina %d de %d</title></head><body>"
        "<h1>Catalogo da Liga</h1><ul class='catalogo'>%s</ul>%s"
        "</body></html>" % (dados["pagina"], dados["paginas"], linhas, nav)
    )


class Loja(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _enviar(self, codigo, corpo, tipo="application/json; charset=utf-8", extra=None):
        dados = corpo.encode("utf-8") if isinstance(corpo, str) else corpo
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.send_header("X-Coletor-Versao", VERSAO)
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(dados)

    def _json(self, codigo, obj, extra=None):
        self._enviar(codigo, json.dumps(obj, ensure_ascii=False), extra=extra)

    def do_POST(self):
        caminho = urlparse(self.path).path
        if caminho == "/admin/reiniciar":
            reiniciar()
            return self._json(200, {"ok": True})
        return self._json(404, {"erro": "nao encontrado"})

    def do_GET(self):
        url = urlparse(self.path)
        caminho = url.path.rstrip("/") or "/"
        qs = parse_qs(url.query)
        ESTADO["requisicoes_total"] += 1

        if caminho == "/":
            return self._enviar(200, "<!doctype html><html lang='pt-br'><head><meta charset='utf-8'>"
                                "<title>Loja da Liga</title></head><body><h1>Loja da Liga Sudoers</h1>"
                                "<p>Veja o <a href='/catalogo/pagina/1'>catalogo</a> ou a "
                                "<a href='/api/produtos'>API</a>.</p></body></html>",
                                tipo="text/html; charset=utf-8")

        if caminho == "/robots.txt":
            return self._enviar(200, "User-agent: *\nDisallow: /interno/\n", tipo="text/plain; charset=utf-8")

        if caminho == "/parceiro/robots.txt":
            return self._enviar(200, "User-agent: *\nCrawl-delay: 1\nDisallow: /parceiro/interno/\n",
                                tipo="text/plain; charset=utf-8")

        if caminho == "/admin/estatisticas":
            return self._json(200, {k: ESTADO[k] for k in
                                    ("requisicoes_total", "requisicoes_parceiro", "recusas_parceiro")})

        # --- API principal (sem limite de ritmo) ---
        if caminho == "/api/produtos":
            dados = _pagina(cat.PRODUTOS, qs, 20)
            if dados is None:
                return self._json(400, {"erro": "pagina/tamanho invalidos"})
            return self._json(200, dados)

        if caminho.startswith("/api/produtos/"):
            try:
                pid = int(caminho.rsplit("/", 1)[1])
            except ValueError:
                return self._json(400, {"erro": "id invalido"})
            p = cat.POR_ID.get(pid)
            return self._json(200, cat.publico(p)) if p else self._json(404, {"erro": "produto nao encontrado"})

        if caminho == "/api/catalogo-de-ontem":
            return self._json(200, {"data": cat.ONTEM, "total": len(cat.PRODUTOS),
                                    "itens": [{"id": p["id"], "nome": p["nome"], "categoria": p["categoria"],
                                               "id_categoria": p["id_categoria"], "preco": p["preco_ontem"]}
                                              for p in cat.PRODUTOS]})

        if caminho == "/api/alteracoes":
            desde = qs.get("desde", [cat.ONTEM])[0]
            mudados = [p for p in cat.PRODUTOS if p["atualizado_em"] > desde]
            return self._json(200, {"desde": desde, "total": len(mudados),
                                    "itens": [{"id": p["id"], "preco": p["preco"],
                                               "atualizado_em": p["atualizado_em"]} for p in mudados]})

        # --- API do parceiro (COM limite de ritmo) ---
        if caminho == "/parceiro/api/produtos":
            ESTADO["requisicoes_parceiro"] += 1
            agora = time.monotonic()
            if agora - ESTADO["ultimo_parceiro"] < INTERVALO_MIN:
                ESTADO["recusas_parceiro"] += 1
                ESTADO["ultimo_parceiro"] = agora
                return self._json(429, {"erro": "pedidos demais; respeite o Crawl-delay"},
                                  extra={"Retry-After": "1"})
            ESTADO["ultimo_parceiro"] = agora
            dados = _pagina(cat.PARCEIRO, qs, 10)
            if dados is None:
                return self._json(400, {"erro": "pagina/tamanho invalidos"})
            return self._json(200, dados)

        # --- HTML ---
        if caminho.startswith("/catalogo/pagina/"):
            try:
                n = int(caminho.rsplit("/", 1)[1])
            except ValueError:
                return self._enviar(404, "pagina invalida", tipo="text/plain; charset=utf-8")
            dados = _pagina(cat.PRODUTOS, {"pagina": [str(n)], "tamanho": ["20"]}, 20)
            if dados is None or n > dados["paginas"]:
                return self._enviar(404, "pagina inexistente", tipo="text/plain; charset=utf-8")
            return self._enviar(200, _listagem_html(dados), tipo="text/html; charset=utf-8")

        for prefixo, redes in (("/v2/produto/", True), ("/produto/", False)):
            if caminho.startswith(prefixo):
                try:
                    pid = int(caminho.rsplit("/", 1)[1])
                except ValueError:
                    return self._enviar(404, "id invalido", tipo="text/plain; charset=utf-8")
                p = cat.POR_ID.get(pid)
                if not p:
                    return self._enviar(404, "produto nao encontrado", tipo="text/plain; charset=utf-8")
                redesenhada = redes and cat.pagina_redesenhada(pid)
                return self._enviar(200, _produto_html(p, redesenhada), tipo="text/html; charset=utf-8")

        return self._json(404, {"erro": "nao encontrado"})


def main():
    import os
    porta = int(os.getenv("PORTA", "8000"))
    servidor = ThreadingHTTPServer(("0.0.0.0", porta), Loja)
    print("loja no ar em http://0.0.0.0:%d (%d produtos, %d do parceiro)"
          % (porta, len(cat.PRODUTOS), len(cat.PARCEIRO)), flush=True)
    servidor.serve_forever()


if __name__ == "__main__":
    main()
