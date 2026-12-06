#!/bin/bash
# ARGUS · monta a imagem do Argus da nuvem NO GOOGLE (Cloud Build) e põe/atualiza o Cloud Run Job "stella-argus".
# A casa da colmeia S.T.E.L.L.A no Google (dono 02/12 08:38: "não é apenas o Argus, mas toda a STELLA"): um repositório de imagens "stella"
# para todos os robôs; cada robô é um trabalho "stella-<nome>". O Argus é o primeiro.
# Só o Argus de hoje entra na imagem (work/stella/robos/argus sem esboços + work/kit). Conta PRINCIPAL, projeto lafouch-teste, só o grátis
# (dono 02/12 07:16). Precisa de: gcloud logado na conta principal (o dono faz o login; nenhuma senha passa por aqui).
set -e
P=${ARGUS_PROJETO:-lafouch-teste}; REG=${ARGUS_REGIAO:-us-central1}; IMG="$REG-docker.pkg.dev/$P/stella/argus:$(git rev-parse --short HEAD)"
R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); CTX=$(mktemp -d)   # a raiz do projeto (o caminho fixo quebrou quando o Argus mudou para work/stella)
# só tar (vem em todo Linux; o Cloud Shell não tem rsync — 02/12): o Argus de hoje sem esboços, saídas e __pycache__
tar -C "$R" --exclude=__pycache__ --exclude=work/esbocos --exclude=saida -cf - work/stella work/kit | tar -C "$CTX" -xf -
cp "$R/work/stella/robos/argus/nuvem/Dockerfile" "$CTX/"
gcloud artifacts repositories describe stella --location "$REG" --project "$P" >/dev/null 2>&1 || \
  gcloud artifacts repositories create stella --repository-format docker --location "$REG" --project "$P"
gcloud builds submit "$CTX" --tag "$IMG" --project "$P"
# o trabalho: 4 vCPU (3 olhos; o grátis conta vCPU × tempo, então 4 rápidos gastam quase o mesmo que 2 lentos), 4 GiB, até 3 h, sem repetir sozinho (cada rodada conta no grátis)
gcloud run jobs deploy stella-argus --image "$IMG" --region "$REG" --project "$P" --cpu 4 --memory 4Gi --task-timeout 3h --max-retries 0

# só a imagem nova fica guardada (o grátis do Artifact Registry é 0,5 GB; cada imagem tem ~2 GB)
T=${IMG##*:}
gcloud artifacts docker images list "$REG-docker.pkg.dev/$P/stella/argus" --project "$P" --include-tags --format='value(version,tags)' | \
  while read -r d tags; do case ",$tags," in *",$T,"*) ;; *) gcloud artifacts docker images delete -q "$REG-docker.pkg.dev/$P/stella/argus@$d" --project "$P" --delete-tags >/dev/null 2>&1 || true;; esac; done
rm -rf "$CTX"; echo "PRONTO: $IMG"
