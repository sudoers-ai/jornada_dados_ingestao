# 3️⃣ Com educação

> ⬅️ [README principal](../../README.md) · Etapa 3 de 6

| | |
|---|---|
| **Arquivo** | `coleta/etapa3_ritmo.py` |
| **Você constrói** | robots.txt, ritmo e novas tentativas |
| **A prova** | o servidor não recusa nenhum pedido por excesso |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

A história da disciplina: *o primeiro robô da Liga derrubou o site de um
parceiro*. Coletar rápido demais é falta de educação — e pode tirar o site do ar.

Um servidor bem-educado é avisado pelo **robots.txt**, que pode pedir um
**Crawl-delay** (um tempo mínimo entre pedidos). O parceiro da Liga faz isso: em
`http://localhost:9360/parceiro/robots.txt` há um `Crawl-delay: 1`. E, se você
pedir rápido demais, ele **recusa** com o código **429** ("pedidos demais") e um
cabeçalho **Retry-After**.

Coletar com educação é: ler o robots.txt, **esperar** entre os pedidos e, se
levar um 429, **esperar o Retry-After e tentar de novo**. No fim, o parceiro não
recusou nenhum pedido.

## ▶️ Passo a passo

### 1. Leia o robots.txt do parceiro

Abra **http://localhost:9360/parceiro/robots.txt**. Veja o `Crawl-delay`.

### 2. Sua vez

Em `coleta/etapa3_ritmo.py`, complete `coletar()`: comece com
`reiniciar_loja()` (zera os contadores), colete `/parceiro/api/produtos` página a
página **esperando** entre os pedidos e, no 429, espere o `Retry-After` e tente
de novo. Grave em `parceiro_produtos`.

```bash
make coletar e=3
```

## ✔️ Confira a etapa 3

```bash
make conferir e=3
```

Confere que o parceiro atendeu os seus pedidos e **não recusou nenhum** por
excesso, e que `parceiro_produtos` tem o catálogo dele inteiro.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Quando dá errado» do curso, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o `robots.txt` do parceiro e entendi o Crawl-delay
* [ ] Completei `coleta/etapa3_ritmo.py` com espera e nova tentativa no 429
* [ ] `make conferir e=3`: **Etapa 3 concluída**, sem recusas

---

# ➡️ Continue em [trilha/04_a_pagina_mudou/README.md](../04_a_pagina_mudou/README.md)
