# 4️⃣ A página mudou

> ⬅️ [README principal](../../README.md) · Etapa 4 de 6

| | |
|---|---|
| **Arquivo** | `coleta/etapa4_mudou.py` |
| **Você constrói** | a extração que avisa quando quebra |
| **A prova** | a mudança plantada é detectada, e não gravada vazia |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Sites mudam sem avisar. Quando o HTML muda, o crawler da etapa 2 não dá erro: ele
só passa a gravar **vazio**, e o dado ruim entra no lake sem ninguém perceber.

O parceiro **redesenhou** o site. Em `/v2/produto/{id}`, na maioria das páginas o
preço continua em `<span class="preco">`, mas em **algumas** ele mudou de lugar
(para `<span class="valor">`). Um extrator ingênuo acharia `None` no preço e
gravaria vazio.

Coletar com cuidado é **avisar quando quebra**: quando o campo esperado não está
lá, não grave lixo — registre a página como quebrada, para alguém olhar.

## ▶️ Passo a passo

### 1. Compare as duas páginas

Abra **http://localhost:9360/v2/produto/1** e **.../v2/produto/16**. Veja a
diferença no elemento do preço.

### 2. Sua vez

Em `coleta/etapa4_mudou.py`, complete `coletar()`: abra `/v2/produto/{id}` de
cada produto. Quando o preço **não** estiver em `.preco`, registre em
`quebrados` (id e motivo), em vez de gravar vazio. Os que derem certo vão para
`v2_produtos`.

```bash
make coletar e=4
```

## ✔️ Confira a etapa 4

```bash
make conferir e=4
```

Confere que as páginas que mudaram foram **detectadas** (tabela `quebrados`) e que
**nenhuma** entrou em `v2_produtos` como se tivesse sido lida.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Quando dá errado» do curso, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Vi onde o preço mudou de lugar no HTML
* [ ] Completei `coleta/etapa4_mudou.py` para avisar em vez de gravar vazio
* [ ] `make conferir e=4`: **Etapa 4 concluída**

---

# ➡️ Continue em [trilha/05_proveniencia/README.md](../05_proveniencia/README.md)
