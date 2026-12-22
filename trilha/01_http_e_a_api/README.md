# 1️⃣ HTTP e a API

> ⬅️ [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Arquivo** | `coleta/etapa1_api.py` |
| **Você constrói** | a coleta paginada do catálogo pela API |
| **A prova** | todos os produtos, sem repetição |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

A Liga quer acompanhar o preço dos concorrentes. O começo de toda coleta é
entender a fonte. A loja da Liga tem uma **API**: o endereço
`http://localhost:9360/api/produtos` devolve o catálogo em **JSON**, mas não de
uma vez: vem **paginado**. Cada resposta traz uma fatia (`itens`) e diz em qual
página você está (`pagina`) e quantas existem (`paginas`).

Coletar bem é passar por **todas** as páginas, juntar os itens **sem repetir** e
**sem deixar nenhuma de fora** — o erro mais comum é parar uma página antes do
fim.

## ▶️ Passo a passo

### 1. Confira que o ambiente está no ar

```bash
make status
```

A primeira linha tem que dizer **2 de 2 prontos**. Se não disser: `make subir`.

### 2. Veja a API no navegador

Abra **http://localhost:9360/api/produtos?pagina=1**. Olhe o campo `paginas`
(quantas existem) e `total` (quantos produtos no catálogo).

### 3. Sua vez

Abra `coleta/etapa1_api.py` no seu editor. Complete a função `coletar()`: peça
`/api/produtos` página a página (passe `pagina` e `tamanho` como parâmetros),
junte todos os `itens` e, no fim, grave com `salvar("api_produtos", itens)`.

Rode o seu coletor:

```bash
make coletar e=1
```

## ✔️ Confira a etapa 1

```bash
make conferir e=1
```

A conferência confere que `api_produtos` tem **todos** os produtos da loja, sem
repetição, com os campos certos (nome, categoria, preço).

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Quando dá errado» do curso, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Vi a API paginada no navegador
* [ ] Completei `coleta/etapa1_api.py` e rodei `make coletar e=1`
* [ ] `make conferir e=1` terminou com **Etapa 1 concluída**

---

# ➡️ Continue em [trilha/02_o_crawler/README.md](../02_o_crawler/README.md)
