#!/bin/bash
# STELLA · monta a imagem LEVE da mesa NO GOOGLE (Cloud Build) e põe/atualiza o trabalho "stella-mesa" — a mesa de QUALQUER robô
# na nuvem (o molde, dono 06/12 11:28; B8 aprovada 05/12 23:54). Args do trabalho: <robô> <código> <vence>.
# Mesmo repositório "stella" da colmeia; conta PRINCIPAL, projeto lafouch-teste, só o grátis. Precisa de: gcloud logado (o dono faz o
# login; nenhuma senha passa por aqui) e ARGUS_RTDB = o endereço do Realtime Database do teste (a NUVEM passa, B2).
set -e
P=${ARGUS_PROJETO:-lafouch-teste}; REG=${ARGUS_REGIAO:-us-central1}; IMG="$REG-docker.pkg.dev/$P/stella/stella-mesa:$(git rev-parse --short HEAD)"
RTDB=${STELLA_RTDB:-$ARGUS_RTDB}
: "${RTDB:?falta STELLA_RTDB (o endereço do Realtime Database do teste, B2)}"
R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); CTX=$(mktemp -d)   # a raiz do projeto
# só o que a mesa usa (a conferência fica na imagem grande): sem retratos, projetos, provas, relatórios, ferramentas e esboços
tar -C "$R" --exclude=__pycache__ --exclude=work/esbocos --exclude=saida --exclude='work/stella/robos/argus/retratos' \
    --exclude='work/stella/robos/argus/projetos' --exclude='work/stella/robos/argus/provas' --exclude='work/stella/robos/argus/relatorios' \
    --exclude='work/stella/provas' --exclude='work/stella/ferramentas' -cf - work/stella work/kit | tar -C "$CTX" -xf -
cp "$R/work/stella/central/nuvem/Dockerfile" "$CTX/Dockerfile"
gcloud builds submit "$CTX" --tag "$IMG" --project "$P"
# 1 vCPU / 2 GiB (conversa é leve; 60 min = 1,5% do grátis do mês), até 70 min (a mesa dura menos de 1 h), sem repetir sozinho
gcloud run jobs deploy stella-mesa --image "$IMG" --region "$REG" --project "$P" --cpu 1 --memory 2Gi --task-timeout 70m \
    --max-retries 0 --set-env-vars "STELLA_RTDB=$RTDB" \
    --service-account "stella-nuvem@$P.iam.gserviceaccount.com"   # o crachá da nuvem (stellaPasse onde:nuvem), sem chave
# só a imagem nova fica guardada (o grátis do Artifact Registry é 0,5 GB)
T=${IMG##*:}
gcloud artifacts docker images list "$REG-docker.pkg.dev/$P/stella/stella-mesa" --project "$P" --include-tags --format='value(version,tags)' | \
  while read -r d tags; do case ",$tags," in *",$T,"*) ;; *) gcloud artifacts docker images delete -q "$REG-docker.pkg.dev/$P/stella/stella-mesa@$d" --project "$P" --delete-tags >/dev/null 2>&1 || true;; esac; done
rm -rf "$CTX"; echo "PRONTO: $IMG"
