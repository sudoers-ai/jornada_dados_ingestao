# Caixa de ferramentas da disciplina: Python, requests e BeautifulSoup.
# UMA imagem so, usada pela loja falsa e pelo coletor. Imagem pequena: a loja
# so usa a biblioteca padrao; o coletor usa requests e BeautifulSoup.
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    TZ=America/Sao_Paulo \
    HOME=/tmp

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

WORKDIR /app
