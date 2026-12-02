#!/bin/bash
# ARGUS · monta a imagem do Argus da nuvem NO GOOGLE (Cloud Build) e põe/atualiza o Cloud Run Job "argus".
# Só o Argus de hoje entra na imagem (work/argus sem esboços + work/kit). Conta PRINCIPAL, projeto lafouch-teste, só o grátis
# (dono 02/12 07:16). Precisa de: gcloud logado na conta principal (o dono faz o login; nenhuma senha passa por aqui).
set -e
P=${ARGUS_PROJETO:-lafouch-teste}; REG=${ARGUS_REGIAO:-us-central1}; IMG="$REG-docker.pkg.dev/$P/argus/argus:$(git rev-parse --short HEAD)"
R=$(cd "$(dirname "$0")/../../.." && pwd); CTX=$(mktemp -d)
mkdir -p "$CTX/work"; rsync -a --exclude __pycache__ --exclude esbocos --exclude saida "$R/work/argus" "$CTX/work/"; rsync -a --exclude __pycache__ "$R/work/kit" "$CTX/work/"
cp "$R/work/argus/nuvem/Dockerfile" "$CTX/"
gcloud artifacts repositories describe argus --location "$REG" --project "$P" >/dev/null 2>&1 || \
  gcloud artifacts repositories create argus --repository-format docker --location "$REG" --project "$P"
gcloud builds submit "$CTX" --tag "$IMG" --project "$P"
# o trabalho: 2 vCPU, 4 GiB, até 3 h, sem repetir sozinho (cada rodada conta no grátis)
gcloud run jobs deploy argus --image "$IMG" --region "$REG" --project "$P" --cpu 2 --memory 4Gi --task-timeout 3h --max-retries 0
rm -rf "$CTX"; echo "PRONTO: $IMG"
