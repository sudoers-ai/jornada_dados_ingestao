# 6️⃣ Incremental

> ⬅️ [README principal](../../README.md) · Etapa 6 de 6

| | |
|---|---|
| **Arquivo** | `coleta/etapa6_incremental.py` |
| **Você constrói** | só o que mudou desde ontem |
| **A prova** | menos pedidos, mesmo resultado |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Baixar os 200 produtos todo dia é desperdício: a maioria não mudou. A coleta
**incremental** parte do que já temos (o catálogo de **ontem**) e aplica só o que
**mudou** desde então. Resultado igual, muito menos trabalho — e menos peso para a
fonte.

A loja ajuda: `/api/catalogo-de-ontem` devolve o catálogo de ontem de uma vez, e
`/api/alteracoes?desde=AAAA-MM-DD` devolve só os produtos que mudaram depois da
data.

## ▶️ Passo a passo

### 1. Veja as alterações

Abra **http://localhost:9360/api/alteracoes?desde=2026-08-31**. Quantos produtos
mudaram?

### 2. Sua vez

Em `coleta/etapa6_incremental.py`, complete `coletar()`: parta de
`/api/catalogo-de-ontem` e aplique só o que vem de `/api/alteracoes?desde=2026-08-31`.
Grave o catálogo final em `catalogo` e registre em `execucoes` a etapa 6 com
`atualizados=<quantos mudaram>`.

```bash
make coletar e=6
```

## ✔️ Confira a etapa 6

```bash
make conferir e=6
```

Confere que o catálogo final é o de hoje (igual ao de uma coleta completa) e que
você atualizou **só** o que mudou.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Quando dá errado» do curso, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Vi quantos produtos mudaram desde ontem
* [ ] Completei `coleta/etapa6_incremental.py` e rodei `make coletar e=6`
* [ ] `make conferir e=6`: **Etapa 6 concluída**
* [ ] `make status` mostra **6 de 6**

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk) — corte rápido
<!-- videos:fim -->

---

# 🏁 Trilha completa!

Você construiu uma coleta de ponta a ponta: API, crawler, ritmo, detecção de
mudança, proveniência e carga incremental. Agora vêm os **chamados do dia a dia**:

```bash
make cenarios
```
