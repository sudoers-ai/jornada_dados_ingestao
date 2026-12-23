# ==========================================================================
# Liga Sudoers - Ingestao e coleta de dados - atalhos
#
#   make ajuda      lista tudo
#
# Todo `make` corresponde a comandos `docker` (veja docs/comandos.md).
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
PY    := $(DC) exec -T coletor python

# as pecas comuns da familia (imagens + momento): instalar, atualizar,
# restaurar-momento, conferir-momento, liga-momento-instalado.
# Esta disciplina NAO tem banco: o momento (os 200 produtos) vem imutavel
# na imagem liga-base e a loja so le. Por isso o "banco" do liga.mk aponta
# para o servico loja, e o momento e lido/conferido por loja.momento.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
LIGA_CMD_MOMENTO   := $(DC) exec -T loja python -m loja.momento qual
LIGA_CMD_CONFERIR  := $(DC) exec -T loja python -m loja.momento conferir
include liga.mk

# os containers rodam com o seu usuario (os arquivos que voce salvar ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_LOJA

.PHONY: ajuda verificar instalar subir status derruba limpar logs consertar diagnostico \
        enderecos conferir progresso coletar rodar recomecar \
        cenario dica cenarios testar-trilha testar-cenarios testar-docs \
        testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Ingestao e coleta de dados"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe a loja falsa e o coletor
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(MAKE) --no-print-directory enderecos
	@echo "  Continue em trilha/01_http_e_a_api/README.md"
	@echo ""

status:      ## onde eu parei? os servicos e o seu placar
	@bash scripts/status.sh

enderecos:   ## mostra o endereco da loja para abrir no navegador
	@echo ""
	@echo "  Loja falsa   http://localhost:$${PORTA_LOJA:-9360}"
	@echo "  API da loja  http://localhost:$${PORTA_LOJA:-9360}/api/produtos"
	@echo ""

derruba:     ## para os containers (MANTEM a sua coleta e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e apaga os containers (a sua coleta em dados/ continua)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=loja)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga nada)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# ---------------------------------------------------------------- coleta e provas
coletar:     ## roda o SEU coletor de uma etapa (make coletar e=1)
	@test -n "$(e)" || (echo "uso: make coletar e=<numero da etapa>" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.rodar_etapa $(e)

conferir:    ## confere uma etapa (make conferir e=1), todas (make conferir) ou um chamado (make conferir c=j1)
	@bash scripts/esperar.sh
	@if [ -n "$(c)" ]; then $(PY) -m liga.cenarios conferir "$(c)"; else $(PY) -m liga.conferir $(e); fi

progresso:   ## o seu placar na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

recomecar:   ## apaga a SUA coleta (dados/) para refazer a trilha do zero
	@rm -f dados/coleta.db dados/chamados.db
	@echo "coleta apagada. Comece de novo pela etapa 1."

rodar:       ## roda um arquivo .py no coletor (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -c "import runpy; runpy.run_path('$(f)', run_name='__main__')"

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos)" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

# -------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) confere a trilha inteira (completa so via testar-com-solucao)
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(PY) tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

testar-docs: ## (manutencao) sentinela da familia + videos + links, comandos make e etapas da documentacao
	@python3 checar_familia.py
	@python3 tests/conferir_docs.py
	@python3 tests/test_travou_antes.py
	@python3 tests/test_arquivos_do_aluno.py
	@python3 tests/test_aviso_gabarito.py
	@python3 tests/test_voltar.py
	@python3 tests/test_recusa.py
	@$(MAKE) --no-print-directory conferir-videos

# -------------------------------------------------------- provas (publico/privado)
testar-sem-solucao: ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga a sua coleta (dados/coleta.db)."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@bash scripts/esperar.sh
	@$(PY) tests/testar_trilha.py --so-reprova
	@$(PY) tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica as solucoes: aprovam, e as erradas reprovam (SOLUCOES=<pasta>)
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta das solucoes>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@bash scripts/esperar.sh
	@bash scripts/trilha_privada.sh "$(SOLUCOES)" $(PY) tests/testar_trilha.py
	@rm -rf saida/solucoes; mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(PY) tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# atalho antigo, ainda citado em arquivos que o aluno ja tem: so avisa. Fica por ultimo.
.PHONY: gabarito
gabarito:
	@echo "O gabarito não vem com o curso. Travou? Leia a «Ajuda» do README."
