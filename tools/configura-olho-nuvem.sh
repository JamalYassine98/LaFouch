#!/bin/bash
# OS OLHOS NA NUVEM (dono 09/12: "Sim use o github actions"; "eu criei uma chave versão nuvem") — a chave da API já mora no COFRE DA
# CASA (Secret Manager do lafouch-stella); ninguém a copia: o robô do GitHub (.github/workflows/olho-nuvem.yml) a LÊ do cofre na hora,
# por uma ponte só dele (só este repositório, só o main, só esse robô) e uma conta só dele (olho-nuvem), que lê SÓ essa chave.
# O dono roda UMA vez no Cloud Shell do projeto lafouch-stella:
#   bash tools/configura-olho-nuvem.sh                 → mostra as chaves do cofre que têm "anthropic" no nome
#   bash tools/configura-olho-nuvem.sh <nome-da-chave> → liga (ex.: stella-anthropic)
# UMA hierarquia só (dono 12/12 12:13): o olho na nuvem usa o PLANO primeiro e os créditos depois, igual ao PC. O login do plano é o
# código de 1 ano do `claude setup-token` (rodado pelo dono numa máquina com o Claude Code), guardado no cofre com o nome stella-claude-plano:
#   printf %s 'O-CÓDIGO' | gcloud secrets create stella-claude-plano --data-file=- --project=lafouch-stella
#   bash tools/configura-olho-nuvem.sh stella-anthropic stella-claude-plano   → a conta olho-nuvem lê as DUAS (e só elas)
set -u
P=lafouch-stella; REPO=JamalYassine98/LaFouch; SA=olho-nuvem
gcloud config set project $P -q >/dev/null 2>&1
N=$(gcloud projects describe $P --format='value(projectNumber)') || { echo "ERRO: não achei o projeto $P (está no Cloud Shell da conta certa?)"; exit 1; }
if [ $# -lt 1 ]; then
  echo "As chaves do cofre da casa ($P) com 'anthropic' ou 'plano' no nome:"; gcloud secrets list --format='value(name)' | grep -iE 'anthropic|plano' || echo "(nenhuma)"
  echo; echo "Rode de novo com o nome da chave dos créditos:  bash tools/configura-olho-nuvem.sh <nome>"; exit 0
fi
for CHAVE in "$@"; do gcloud secrets describe "$CHAVE" >/dev/null 2>&1 || { echo "ERRO: a chave '$CHAVE' não existe no cofre de $P"; exit 1; }; done
for A in iam.googleapis.com iamcredentials.googleapis.com sts.googleapis.com secretmanager.googleapis.com; do gcloud services enable $A -q >/dev/null 2>&1; done
gcloud iam service-accounts describe $SA@$P.iam.gserviceaccount.com >/dev/null 2>&1 \
  || gcloud iam service-accounts create $SA --display-name="Olho na nuvem (GitHub Actions)" >/dev/null || { echo "ERRO ao criar a conta $SA"; exit 1; }
echo "ok  conta $SA"
for CHAVE in "$@"; do
  gcloud secrets add-iam-policy-binding "$CHAVE" --member="serviceAccount:$SA@$P.iam.gserviceaccount.com" --role=roles/secretmanager.secretAccessor -q >/dev/null \
    && echo "ok  a conta $SA lê a chave $CHAVE" || { echo "ERRO ao dar a leitura da chave $CHAVE"; exit 1; }
done
gcloud iam workload-identity-pools describe github --location=global >/dev/null 2>&1 \
  || gcloud iam workload-identity-pools create github --location=global --display-name="GitHub" >/dev/null || { echo "ERRO ao criar a ponte"; exit 1; }
COND="assertion.repository=='$REPO' && assertion.ref=='refs/heads/main' && assertion.workflow=='Olho na nuvem (o PC desligado)'"
if gcloud iam workload-identity-pools providers describe olho --location=global --workload-identity-pool=github >/dev/null 2>&1; then
  gcloud iam workload-identity-pools providers update-oidc olho --location=global --workload-identity-pool=github --attribute-condition="$COND" >/dev/null
else
  gcloud iam workload-identity-pools providers create-oidc olho --location=global --workload-identity-pool=github \
    --issuer-uri="https://token.actions.githubusercontent.com" \
    --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository,attribute.ref=assertion.ref,attribute.workflow=assertion.workflow" \
    --attribute-condition="$COND" >/dev/null || { echo "ERRO ao criar a ponte do olho"; exit 1; }
fi
echo "ok  ponte 'olho': só $REPO, só o main, só o robô 'Olho na nuvem'"
gcloud iam service-accounts add-iam-policy-binding $SA@$P.iam.gserviceaccount.com --role=roles/iam.workloadIdentityUser \
  --member="principalSet://iam.googleapis.com/projects/$N/locations/global/workloadIdentityPools/github/attribute.repository/$REPO" -q >/dev/null \
  && echo "ok  o robô pode usar a conta $SA" || { echo "ERRO ao ligar o robô à conta"; exit 1; }
echo; echo "PRONTO. Diga à ESBOCO: 'olho na nuvem ligado, chaves $*, número $N'."
