# Liga Sudoers — Ingestão e coleta de dados
> 🗺️ **Na Jornada, este curso é «O robô que derrubou o parceiro».** Você coleta dados da web com cuidado: respeita o ritmo do servidor, guarda a origem de cada dado e traz só o que mudou.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ingestao) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Web crawling & data ingestion · parte da **Jornada de Dados** · disciplina
> autocontida, 100% Docker. Você não instala nada na máquina além do Docker.

A Liga quer acompanhar o preço dos concorrentes. O primeiro robô derrubou o site
de um parceiro. Nesta disciplina você aprende a coletar dados da web **com
cuidado**: por API e por crawler, respeitando o ritmo do servidor, avisando quando
a página muda, guardando a origem de cada dado e trazendo só o que mudou.

**Tudo acontece dentro do Docker, contra uma loja falsa e local.** Nada raspa site
de verdade nem acessa a internet durante a trilha.

## O que você vai usar

| Serviço | O que é |
|---|---|
| **loja** | uma loja falsa (páginas HTML e uma API), determinística e local |
| **coletor** | onde você roda os seus coletores em Python (requests + BeautifulSoup) |

A loja é **determinística**: os 200 produtos vêm do **momento** congelado da Liga
(o universo da Liga Sudoers, o mesmo de todas as disciplinas) e os preços e as
mudanças são os mesmos em qualquer máquina. É isso que faz a conferência ser por
números exatos. A loja só lê o momento; nunca o altera.

## Instalar

> **No Windows?** Primeiro o guia [docs/windows.md](docs/windows.md) (WSL2). O
> resto é igual.

Você não instala nada na máquina além do **Docker**. As ferramentas (Python,
requests, BeautifulSoup) e o catálogo da loja vêm prontos nas imagens da Jornada,
travadas em `liga.versao`.

```bash
make verificar     # confere Docker, porta e memória
make instalar      # baixa as imagens da Jornada (uma vez)
make subir         # sobe a loja e o coletor
make status        # onde eu parei?
```

A loja abre em **http://localhost:9360**. Depois, siga a trilha, etapa por etapa.

**Requisitos:** Docker; cerca de **2 GB de disco** (imagens + catálogo) e **1 GB
de memória** livre. A coleta é leve: dois contêineres pequenos.

## A trilha

Cada etapa tem um roteiro, uma seção **Sua vez** (onde você escreve o coletor) e a
prova `make conferir e=N`.

| Etapa | Você constrói | A prova |
|---|---|---|
| [1 · HTTP e a API](trilha/01_http_e_a_api/README.md) | a coleta paginada pela API | todos os produtos, sem repetição |
| [2 · O crawler](trilha/02_o_crawler/README.md) | a extração das páginas, sem API | os campos batem com os da loja |
| [3 · Com educação](trilha/03_com_educacao/README.md) | robots.txt, ritmo e novas tentativas | o servidor não recusa nenhum pedido por excesso |
| [4 · A página mudou](trilha/04_a_pagina_mudou/README.md) | a extração que avisa quando quebra | a mudança plantada é detectada, não gravada vazia |
| [5 · Proveniência](trilha/05_proveniencia/README.md) | cada linha com URL, hora e versão | de qualquer preço se volta à página original |
| [6 · Incremental](trilha/06_incremental/README.md) | só o que mudou desde ontem | menos pedidos, mesmo resultado |

## Os comandos

| Comando | O que faz |
|---|---|
| `make subir` | sobe a loja e o coletor |
| `make status` | os serviços e o seu placar |
| `make coletar e=N` | roda o **seu** coletor da etapa N |
| `make conferir e=N` | confere a etapa N (ou `make conferir` para todas) |
| `make gabarito e=N` | roda o coletor de referência (quando travar) |
| `make progresso` | o seu placar na trilha |
| `make cenarios` | os chamados do dia a dia |
| `make derruba` | para os containers (mantém a sua coleta) |

A lista completa: `make ajuda` e [docs/comandos.md](docs/comandos.md).

## Os chamados do dia a dia

Terminada a trilha, vêm os **chamados**: alguém da Liga relata um problema de
coleta, sem dizer a causa.

```bash
make cenarios            # lista os chamados
make cenario c=j1        # abre o primeiro
make conferir c=j1       # resolveu?
```

## 📺 Recursos complementares

Esta disciplina é toda em Python. Se você está começando, o canal tem o
[Curso Python para Engenheiro de Dados](https://www.youtube.com/playlist?list=PLD3-a_5KsN3kGMyVbxtoaioFqmJd4mgHP) (opcional). A coleta em si —
HTTP, APIs, crawling — você aprende aqui, pela trilha.

<!-- videos:inicio apoio -->
## 📚 Material de apoio

Cortes rápidos que ajudam no dia a dia da coleta.

**O que faz um engenheiro de dados**

- [O que REALMENTE fazem os Engenheiros de Dados](https://www.youtube.com/shorts/YoMq30qhiK8)
- [Não confunda Data Science com Data Engineering](https://www.youtube.com/shorts/Vi6kzSpgGiU)

**Coleta e pipelines**

- [Streaming de Dados](https://www.youtube.com/shorts/4Sd3pMO16Ak)
- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**Ingestão na indústria**

- [Databricks Ingestion - MLOps](https://www.youtube.com/watch?v=3pznlvdPDis)

**Onde os dados coletados vão parar**

- [Curso Data Lake para engenheiro de Dados](https://www.youtube.com/watch?v=mqGvqTOYmkI)

**Protocolos da conexão**

- [Capítulo 2: As Rotas do Comércio e os Protocolos da Conexão](https://medium.com/@aquino.vale/cap%C3%ADtulo-2-as-rotas-do-com%C3%A9rcio-e-os-protocolos-da-conex%C3%A3o-5638d79707ac) — artigo

**A cadeia produtiva dos dados**

- [Capítulo 3: O Grão, o Dado e a Máquina — A Nova Cadeia Produtiva Digital](https://medium.com/@aquino.vale/cap%C3%ADtulo-3-o-gr%C3%A3o-o-dado-e-a-m%C3%A1quina-a-nova-cadeia-produtiva-digital-8bac3aab6705) — artigo
<!-- videos:fim aprofundar -->

## Ajuda

* [docs/checklist.md](docs/checklist.md) — a lista para não se perder
* [docs/faq.md](docs/faq.md) — o que fazer quando dá errado
* [docs/glossario.md](docs/glossario.md) — HTTP, API, crawler, 429, proveniência…
* `make diagnostico` — junta tudo que o instrutor precisa para te ajudar
