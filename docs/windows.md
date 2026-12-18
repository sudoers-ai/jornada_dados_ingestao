# Preparando o Windows (WSL2)

> ⬅️ [README principal](../README.md)

Esta disciplina roda em containers Linux. No Windows, o caminho é o **WSL2** (o
Linux dentro do Windows). Uma vez só.

## 1. Instale o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Isso instala o Ubuntu.

## 2. Instale o Docker Desktop

Baixe em https://docs.docker.com/get-docker/ e, nas configurações do Docker
Desktop, deixe ligado **Use the WSL 2 based engine** (Settings → General) e marque
o seu Ubuntu em **Resources → WSL Integration**.

## 3. Trabalhe DENTRO do Ubuntu

Abra o **Ubuntu** (menu Iniciar). Todos os comandos (`make subir`, `make status`…)
rodam **no terminal do Ubuntu**, não no PowerShell.

> ⚠️ Guarde o repositório **dentro** do Linux (por exemplo em `~/jornada`), e não
> em `/mnt/c/...`. Na pasta do Windows, tudo fica lento e alguns scripts falham.

Clone ou copie o repositório para dentro do Ubuntu e siga o README normalmente.

## 4. Confira

```bash
docker --version
docker compose version
make --version
```

Os três têm que responder. Se faltar o `make`: `sudo apt update && sudo apt install make`.

Depois: `make verificar`.
