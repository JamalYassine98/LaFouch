# ARGUS · a imagem do Argus da nuvem (Fase B3). Montada no Google (Cloud Build, grátis até 120 min/dia), nunca aqui.
# Base: a imagem oficial do Playwright para Python (o navegador de teste e as bibliotecas dele já vêm dentro).
FROM mcr.microsoft.com/playwright/python:v1.63.0-noble
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends git nodejs fonts-inter fonts-roboto fonts-liberation fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/* && pip install --no-cache-dir playwright==1.63.0 pillow websocket-client
# o Argus de HOJE (o contexto da montagem é a raiz do projeto; o .dockerignore deixa entrar só work/stella/robos/argus e work/kit)
COPY work/stella /argus-hoje/work/stella
COPY work/kit /argus-hoje/work/kit
ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python3", "/argus-hoje/work/stella/robos/argus/nuvem/entrada.py"]
