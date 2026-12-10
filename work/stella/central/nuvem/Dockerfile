# STELLA · a imagem LEVE da MESA — de QUALQUER robô (o molde, dono 06/12 11:28; B8 aprovada 05/12 23:54: "da para diminuir?" a chegada). Só o que a mesa usa: a conversa,
# o cérebro (escada: Groq; Claude só com o sim do dono), as mãos e a câmera. Sem os retratos, os projetos e as provas (são da conferência,
# que fica na imagem grande do stella-argus) e com UM navegador só (o Chromium sem janela), não os três da imagem do Playwright.
# Montada no Google (Cloud Build), nunca aqui. Mesmas letras da imagem grande (o app desenha igual na câmera).
FROM python:3.12-slim-bookworm
RUN pip install --no-cache-dir playwright==1.63.0 pillow websocket-client \
    && playwright install --with-deps --only-shell chromium \
    && apt-get update -qq && apt-get install -y -qq --no-install-recommends git ca-certificates fonts-inter fonts-roboto fonts-liberation fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/* /root/.cache/pip
COPY work/stella /argus-hoje/work/stella
COPY work/kit /argus-hoje/work/kit
ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python3", "/argus-hoje/work/stella/central/nuvem/mesa.py"]
