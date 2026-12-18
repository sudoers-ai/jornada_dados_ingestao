#!/usr/bin/env bash
# make status - "onde eu parei?" Mostra os servicos e o placar da trilha.
# Nao mexe no seu trabalho.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; exit 1
fi

echo
prontos=0; criados=0; linha=""
for s in $SERVICOS; do
  case "$(saude "$s")" in
    healthy)  prontos=$((prontos + 1)); criados=$((criados + 1)); bola="${V}●${F}" ;;
    starting) criados=$((criados + 1)); bola="${A}●${F}" ;;
    ausente)  bola="${C}○${F}" ;;
    *)        criados=$((criados + 1)); bola="${R}●${F}" ;;
  esac
  linha="$linha${linha:+   }$bola $s"
done

if [ "$criados" = 0 ]; then
  echo -e "  ${N}servicos${F}  ${C}nenhum no ar${F}"
  echo; echo -e "  Suba o ambiente com ${N}make subir${F}."; echo; exit 0
fi

echo -e "  ${N}servicos${F}  $prontos de 2 prontos"
echo -e "   $linha"
if [ "$prontos" -lt 2 ]; then
  echo -e "   ${C}● verde: pronto   ● amarelo: iniciando   ● vermelho: parado   ○ nao criado${F}"
  echo -e "   ${C}Parado ou nao criado? Rode make subir. O motivo: make logs s=NOME${F}"
fi
echo

if [ "$(saude loja)" != healthy ] || [ "$(saude coletor)" != healthy ]; then
  echo -e "  ${A}Os dois servicos precisam estar prontos para mostrar o placar.${F}"; echo; exit 0
fi

no_coletor python -m liga.progresso
echo -e "  ${C}O detalhe de uma etapa: make conferir e=N (de 1 a 6). Os chamados: make cenarios${F}"
echo
