#!/bin/bash
# STELLA · monta a imagem LEVE da mesa NO GOOGLE (Cloud Build) e põe/atualiza o trabalho "stella-mesa" — a mesa de QUALQUER robô
# na nuvem (o molde, dono 06/12 11:28; B8 aprovada 05/12 23:54). Args do trabalho: <robô> <código> (sem prazo: sai quando a sala acaba).
# Mora na CASA DA STELLA (08/12: o projeto só dela, casa.CASA_NUVEM), repositório "stella", só o grátis. Precisa de: gcloud logado (o
# dono faz o login; nenhuma senha passa por aqui). A presença (Realtime Database) é a do ESCRITÓRIO (casa.ESCRITORIO) até o passo 5.
set -e
R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); CTX=$(mktemp -d)   # a raiz do projeto
casa() { python3 -c "import sys; sys.path.insert(0, sys.argv[1]); import casa; print(getattr(casa, sys.argv[2]))" "$R/work/stella" "$1"; }   # o endereço vem da casa.py (um lugar só)
P=${ARGUS_PROJETO:-$(casa CASA_NUVEM)}; REG=${ARGUS_REGIAO:-us-central1}; IMG="$REG-docker.pkg.dev/$P/stella/stella-mesa:$(git rev-parse --short HEAD)"
RTDB=${STELLA_RTDB:-${ARGUS_RTDB:-https://$(casa ESCRITORIO)-default-rtdb.firebaseio.com}}
CONTA="$(python3 -c "import sys; sys.path.insert(0, sys.argv[1]); import casa; print(casa.conta('nuvem'))" "$R/work/stella")"   # o crachá do corpo (stella-casa), sem chave
# só o que a mesa usa (a conferência fica na imagem grande): sem retratos, projetos, provas, relatórios, ferramentas e esboços
tar -C "$R" --exclude=__pycache__ --exclude=work/esbocos --exclude=saida --exclude='work/stella/robos/argus/retratos' \
    --exclude='work/stella/robos/argus/projetos' --exclude='work/stella/robos/argus/provas' --exclude='work/stella/robos/argus/relatorios' \
    --exclude='work/stella/provas' --exclude='work/stella/ferramentas' -cf - work/stella work/kit | tar -C "$CTX" -xf -
# o SABER DO PROJETO (UMA Stella, dono 07/12 05:07): o mesmo que o Argus do PC lê — o que o time faz (docs/STATUS.md), o mapa aprovado
# (docs/APP-MAPA.md), o andamento de cada sessão (docs/status/sessoes, 08/12) e os caminhos das telas (só os .json dos retratos do app, ~1 MB; as fotos ficam fora). É o retrato da hora da montagem.
tar -C "$R" -cf - docs/STATUS.md docs/APP-MAPA.md docs/status/sessoes $(cd "$R" && ls work/stella/robos/argus/retratos/app/*.json) | tar -C "$CTX" -xf -
git -C "$R" rev-parse --short HEAD > "$CTX/work/stella/VERSAO"   # o corpo diz quem é (saude.quem_sou): a imagem não leva o git
cp "$R/work/stella/central/nuvem/Dockerfile" "$CTX/Dockerfile"
gcloud builds submit "$CTX" --tag "$IMG" --project "$P"
# as chaves dos cérebros (dono 07/12 05:04: "eu dei as chaves para a Stella da nuvem"): o trabalho lê do COFRE da casa (Secret Manager),
# nunca do projeto nem da imagem. Liga só as que existem no cofre (sem ela, a escada pula aquele degrau); a conta do corpo ganha a
# leitura só daquele segredo. Os pagos (Anthropic) continuam só com o sim do dono: quem decide é a escada, pelas cotas (cerebro/cotas.py).
SEGREDOS=""
# no cofre as chaves têm o nome da Stella (dono 07/12 10:15); para o código continuam GROQ_API_KEY e ANTHROPIC_API_KEY (o plano, conta pessoal) + ANTHROPIC_RESERVA_API_KEY (a reserva, conta da loja — dono 08/12)
# + o PLANO dos olhos (12/12, juntar a casa nuvem): CLAUDE_CODE_OAUTH_TOKEN = o `claude setup-token` do dono (stella-claude-plano) — os olhos
# desta máquina usam o plano primeiro e os créditos só com o plano cheio (caminho_da_cabeca.comeca), a mesma hierarquia do PC
for PAR in GROQ_API_KEY=stella-groq ANTHROPIC_API_KEY=stella-anthropic ANTHROPIC_RESERVA_API_KEY=stella-anthropic-reserva CLAUDE_CODE_OAUTH_TOKEN=stella-claude-plano; do K=${PAR%%=*}; S=${PAR#*=}
  if gcloud secrets describe "$S" --project "$P" >/dev/null 2>&1; then
    gcloud secrets add-iam-policy-binding "$S" --project "$P" --member "serviceAccount:$CONTA" \
      --role roles/secretmanager.secretAccessor --condition=None -q >/dev/null
    SEGREDOS="$SEGREDOS,$K=$S:latest"
  else echo "AVISO: o cofre da casa não tem $S — a Stella da nuvem pensa sem ele (o dono cria o segredo $S no Secret Manager de $P)"; fi
done
# 1 vCPU / 2 GiB; a mesa não tem prazo (06/12 23:40): o trabalho sai quando a sala acaba; 8 h é só o teto de segurança (o grátis do mês: ~66 h de 1 vCPU), sem repetir sozinho
gcloud run jobs deploy stella-mesa --image "$IMG" --region "$REG" --project "$P" --cpu 1 --memory 2Gi --task-timeout 8h \
    --max-retries 0 --set-env-vars "STELLA_RTDB=$RTDB" ${SEGREDOS:+--set-secrets "${SEGREDOS#,}"} \
    --service-account "$CONTA"   # o crachá da nuvem (stellaPasse onde:nuvem, na casa e no escritório), sem chave
# só a imagem nova fica guardada (o grátis do Artifact Registry é 0,5 GB). No Windows o gcloud termina cada linha com \r: sem tirar, a
# etiqueta nunca batia e a imagem NOVA também era apagada (08/12: o trabalho da casa ficou sem imagem)
T=${IMG##*:}
gcloud artifacts docker images list "$REG-docker.pkg.dev/$P/stella/stella-mesa" --project "$P" --include-tags --format='value(version,tags)' | tr -d '\r' | \
  while read -r d tags; do case ",$tags," in *",$T,"*) ;; *) gcloud artifacts docker images delete -q "$REG-docker.pkg.dev/$P/stella/stella-mesa@$d" --project "$P" --delete-tags >/dev/null 2>&1 || true;; esac; done
rm -rf "$CTX"; echo "PRONTO: $IMG"
