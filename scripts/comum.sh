#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh. Tudo aqui so LE o ambiente: nenhum
# container e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

[ -f .env ] && set -a && . ./.env && set +a
PORTA_LOJA="${PORTA_LOJA:-9360}"

SERVICOS="loja coletor"
container() { echo "jornada_dados_ingestao_$1"; }

saude() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{if eq .State.Status "running"}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}{{else}}{{.State.Status}}{{end}}' "$(container "$1")" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

no_coletor() { docker compose exec -T coletor "$@"; }
