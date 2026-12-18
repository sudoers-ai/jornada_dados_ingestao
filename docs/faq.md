# Quando dá errado

> ⬅️ [README principal](../README.md)

| O que apareceu | O que fazer |
|---|---|
| `make subir` falha com "porta ocupada" | abra o `.env` e troque `PORTA_LOJA` por outra (ex.: 9361). Rode `make verificar` |
| `make status` não mostra **2 de 2 prontos** | espere alguns segundos e rode de novo; se um serviço estiver vermelho, `make subir` ou `make logs s=loja` |
| `ModuleNotFoundError: No module named 'liga'` | rode pelos comandos `make` (eles rodam dentro do container, com o caminho certo) |
| `Connection refused` ao coletar | a loja caiu ou está subindo. `make status`; se precisar, `make consertar` |
| `make conferir e=N` diz "ainda não há coleta" | você ainda não rodou o seu coletor: `make coletar e=N` |
| a conferência diz que um número não bate | releia o roteiro da etapa; `make gabarito e=N` roda a referência para comparar |
| quero recomeçar do zero | `make recomecar` apaga a sua coleta (`dados/`) |
| nada disso resolveu | `make diagnostico` e mande a saída para o instrutor |

Mais termos: [glossário](glossario.md).
