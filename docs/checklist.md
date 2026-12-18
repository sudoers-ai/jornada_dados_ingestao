# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item **só depois de ver a evidência**. `make status` mostra onde você
parou; `make conferir e=N` confere uma etapa, item por item.

### 0) Ambiente

* [ ] **Windows:** segui o [guia do Windows](windows.md) e estou no terminal do Ubuntu (WSL)
* [ ] Docker e Docker Compose v2 instalados
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` subiu a loja e o coletor
* [ ] `make status` mostra **2 de 2 prontos**
* [ ] http://localhost:9360 abre a loja

### 1) HTTP e a API

* [ ] Vi a API paginada no navegador
* [ ] Completei `coleta/etapa1_api.py` e rodei `make coletar e=1`
* [ ] `make conferir e=1`: **Etapa 1 concluída**

### 2) O crawler

* [ ] Vi onde está cada campo no HTML da página de produto
* [ ] Completei `coleta/etapa2_crawler.py` e rodei `make coletar e=2`
* [ ] `make conferir e=2`: **Etapa 2 concluída**

### 3) Com educação

* [ ] Li o `robots.txt` do parceiro
* [ ] Completei `coleta/etapa3_ritmo.py` com espera e nova tentativa no 429
* [ ] `make conferir e=3`: **Etapa 3 concluída**, sem recusas

### 4) A página mudou

* [ ] Vi onde o preço mudou de lugar no HTML
* [ ] Completei `coleta/etapa4_mudou.py` para avisar em vez de gravar vazio
* [ ] `make conferir e=4`: **Etapa 4 concluída**

### 5) Proveniência

* [ ] Completei `coleta/etapa5_proveniencia.py` com url, coletado_em e coletor_versao
* [ ] `make conferir e=5`: **Etapa 5 concluída**

### 6) Incremental

* [ ] Completei `coleta/etapa6_incremental.py`
* [ ] `make conferir e=6`: **Etapa 6 concluída**
* [ ] `make status` mostra **6 de 6**

### 7) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados do Júnior
* [ ] `make conferir c=j1`, `c=j2`, `c=j3`: resolvidos
