# 2️⃣ O crawler

> ⬅️ [README principal](../../README.md) · Etapa 2 de 6

| | |
|---|---|
| **Arquivo** | `coleta/etapa2_crawler.py` |
| **Você constrói** | a extração das páginas, sem API |
| **A prova** | os campos batem com os da loja |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Nem toda loja tem API. Às vezes, só existe o **site**: páginas HTML feitas para
gente ler, não para máquina. Coletar daí é **crawling**: seguir os links do
catálogo, abrir cada página de produto e **extrair** os campos do HTML.

A loja tem um catálogo em páginas: `/catalogo/pagina/1`, `/catalogo/pagina/2`…
Cada uma lista produtos com links (`<a class="produto">`) e um link para a
**próxima** (`<a class="proxima">`). A página de cada produto traz o nome
(`<h1 class="nome">`), a categoria (`<p class="categoria">`) e o preço
(`<span class="preco">R$ ...</span>`).

Para ler o HTML, usamos o **BeautifulSoup**: `sopa.select_one(".nome")` acha o
elemento, `.get_text(strip=True)` pega o texto.

## ▶️ Passo a passo

### 1. Veja uma página no navegador

Abra **http://localhost:9360/produto/1** e, no navegador, veja o código-fonte:
repare em que elemento está cada campo.

### 2. Sua vez

Em `coleta/etapa2_crawler.py`, complete `coletar()`: percorra as páginas do
catálogo, siga cada `a.produto`, abra a página do produto e extraia nome,
categoria e preço (sem o `R$ `, como número). Pare quando não houver `a.proxima`.
Grave em `html_produtos`.

```bash
make coletar e=2
```

## ✔️ Confira a etapa 2

```bash
make conferir e=2
```

Confere que `html_produtos` tem os 200 produtos e que os campos **batem** com a
loja.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Quando dá errado» do curso, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Entendi em que elemento HTML está cada campo
* [ ] Completei `coleta/etapa2_crawler.py` e rodei `make coletar e=2`
* [ ] `make conferir e=2`: **Etapa 2 concluída**

---

# ➡️ Continue em [trilha/03_com_educacao/README.md](../03_com_educacao/README.md)
