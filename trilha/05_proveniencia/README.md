# 5️⃣ Proveniência

> ⬅️ [README principal](../../README.md) · Etapa 5 de 6

| | |
|---|---|
| **Arquivo** | `coleta/etapa5_proveniencia.py` |
| **Você constrói** | cada linha com URL, hora e versão do coletor |
| **A prova** | de qualquer preço se volta à página original |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Seis meses depois, alguém pergunta: *de onde veio este preço?* Sem
**proveniência**, não há resposta. Todo dado coletado deveria guardar, além do
valor, de **onde** veio (a URL), **quando** foi coletado (a hora) e **com qual
versão** do coletor (porque o coletor muda com o tempo).

Com isso, de qualquer linha se volta à página original: é a diferença entre um
número solto e um dado em que se confia.

## ▶️ Passo a passo

### 1. Sua vez

Em `coleta/etapa5_proveniencia.py`, complete `coletar()`: colete cada produto de
`/produto/{id}` e guarde, além de nome, categoria e preço, três campos de
proveniência: `url`, `coletado_em` (data/hora em formato ISO) e `coletor_versao`
(use a constante `COLETOR_VERSAO`). Grave em `proveniencia`.

```bash
make coletar e=5
```

## ✔️ Confira a etapa 5

```bash
make conferir e=5
```

Confere que toda linha tem url, hora e versão, que a versão é a mesma em todas, e
que, abrindo as urls coletadas, a loja devolve a página original.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Quando dá errado» do curso, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Entendi para que servem url, coletado_em e coletor_versao
* [ ] Completei `coleta/etapa5_proveniencia.py` e rodei `make coletar e=5`
* [ ] `make conferir e=5`: **Etapa 5 concluída**

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->

---

# ➡️ Continue em [trilha/06_incremental/README.md](../06_incremental/README.md)
