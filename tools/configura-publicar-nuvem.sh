#!/usr/bin/env bash
# Deixa o GitHub falar com o Google SEM guardar chave nenhuma (item 22, aprovado 20/11/2026; projeto de teste: Fase 3, liberada 28/11).
# Rodar UMA vez por projeto, pelo dono, no Cloud Shell (conta dona do projeto):
#   bash tools/configura-publicar-nuvem.sh          → loja real (lafouch-2f6bd) — já feito em 20/11
#   bash tools/configura-publicar-nuvem.sh teste    → projeto de teste (lafouch-teste)
# Pode rodar de novo sem estragar nada (o que já existe é pulado). Nunca apaga dados.
# O que faz:
#  1) cria a conta "github-publica" (só publica funções e regras) e dá a ela só os papéis da publicação
#  2) cria a "ponte" GitHub → Google que só aceita ESTE repositório no ramo main (no teste, também o app/atualiza-ao-vivo)
#  só no teste: 3) conta "github-le" (só LÊ Firestore e Storage, para tools/relatorios.py)
#               4) segredos de mentira (RESEND_KEY, GH_APP_ID, GH_APP_KEY, PIX_ROBO) — no teste nada sai para fora (functions/ambiente.js)
#               5) liga os serviços que as funções usam e o que o primeiro build precisa
set -u
ONDE=${1:-loja}
case "$ONDE" in
  loja)  P=lafouch-2f6bd ;;
  teste) P=lafouch-teste ;;
  *) echo "uso: bash tools/configura-publicar-nuvem.sh [loja|teste]"; exit 1 ;;
esac
REPO=JamalYassine98/LaFouch
SA=github-publica@$P.iam.gserviceaccount.com
gcloud config set project "$P" >/dev/null
N=$(gcloud projects describe "$P" --format='value(projectNumber)') || { echo "ERRO: não achei o projeto $P"; exit 1; }
echo "Projeto $P (número $N)"
FALHOU=0
# conta recém-criada leva 1–2 min para existir em todo o Google: todo passo que usa uma conta tenta de novo (um lugar só)
tenta() { for T in 1 2 3 4 5 6; do "$@" >/dev/null 2>&1 && return 0; [ "$T" = 6 ] || { echo "…  esperando o Google ficar pronto (tentativa $T de 6)"; sleep 20; }; done; return 1; }
papel() { tenta gcloud projects add-iam-policy-binding "$P" --member="serviceAccount:$1" --role="$2" --condition=None -q && echo "ok  papel $2 → ${1%%@*}" || { echo "ERRO no papel $2"; FALHOU=1; }; }
conta() { gcloud iam service-accounts describe "$1@$P.iam.gserviceaccount.com" >/dev/null 2>&1 \
  || gcloud iam service-accounts create "$1" --display-name="$2" >/dev/null; echo "ok  conta $1"; }

APIS="iamcredentials.googleapis.com sts.googleapis.com"
[ "$ONDE" = teste ] && APIS="$APIS cloudfunctions.googleapis.com run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com \
  eventarc.googleapis.com pubsub.googleapis.com cloudscheduler.googleapis.com secretmanager.googleapis.com firebaserules.googleapis.com \
  firestore.googleapis.com firebasestorage.googleapis.com"
gcloud services enable $APIS >/dev/null && echo "ok  serviços ligados" || { echo "ERRO ao ligar os serviços"; exit 1; }

conta github-publica "GitHub publica a nuvem (LaFouch)"
for R in roles/cloudfunctions.admin roles/run.admin roles/iam.serviceAccountUser roles/artifactregistry.admin \
         roles/cloudbuild.builds.editor roles/secretmanager.viewer roles/secretmanager.secretAccessor \
         roles/cloudscheduler.admin roles/eventarc.admin roles/firebaserules.admin roles/firebase.developAdmin \
         roles/serviceusage.serviceUsageConsumer; do papel "$SA" "$R"; done
[ "$ONDE" = teste ] && papel "$SA" roles/firebasestorage.admin   # no teste o GitHub publica também as regras do Storage
# só no TESTE (dono 28/11 18:25: "como faço para não precisar rodar no Cloud Shell?"): a conta de publicação ajusta as permissões do
# próprio projeto de teste, então a NUVEM roda este script pelo GitHub (configurar-teste.yml). Na loja real, nunca.
if [ "$ONDE" = teste ]; then
  for R in roles/resourcemanager.projectIamAdmin roles/iam.serviceAccountAdmin roles/serviceusage.serviceUsageAdmin roles/secretmanager.admin \
           roles/iam.workloadIdentityPoolAdmin roles/datastore.owner roles/firebaseauth.admin roles/firebase.admin roles/firebasehosting.admin; do papel "$SA" "$R"; done
fi
# só no TESTE (Fila 123, dono 03/12 19:45): a SALA do teste ao vivo some sozinha pelo campo 'vence' (TTL do Firestore)
if [ "$ONDE" = teste ]; then
  tenta gcloud firestore fields ttls update vence --collection-group=salas --enable-ttl --async -q \
    && echo "ok  TTL: salas/ apagam sozinhas pelo campo vence" || { echo "ERRO no TTL das salas"; FALHOU=1; }
fi
# só no TESTE (Fila 125, 04/12): as regras do Storage da sala consultam o Firestore (firestore.get: de quem é a sala); para isso o
# serviço do Storage precisa do papel de leitor de regras do Firestore — sem ele, a foto da sala volta "Permission denied".
[ "$ONDE" = teste ] && papel "service-$N@gcp-sa-firebasestorage.iam.gserviceaccount.com" roles/firebaserules.firestoreServiceAgent
# só no TESTE (Fila 124, 04/12 02:09): o app baixa do Storage com o login (fetch + 'Authorization: Firebase <idToken>' → blob), e o
# navegador só deixa se o depósito responder CORS. Só leitura (GET/HEAD); quem pode ler continua decidido pelas regras do Storage.
if [ "$ONDE" = teste ]; then
  B=$(gcloud storage buckets list --project "$P" --format='value(name)' 2>/dev/null | grep -E "^$P[.](firebasestorage[.]app|appspot[.]com)$" | head -1)
  echo '[{"origin":["*"],"method":["GET","HEAD"],"responseHeader":["Content-Type","Authorization","Content-Length"],"maxAgeSeconds":3600}]' > /tmp/cors.json
  [ -n "$B" ] && tenta gcloud storage buckets update "gs://$B" --cors-file=/tmp/cors.json \
    && echo "ok  CORS de leitura no depósito $B (só teste)" || { echo "ERRO no CORS do depósito (${B:-não achei})"; FALHOU=1; }
fi
# só no TESTE (B8, aprovada 05/12 23:54; o molde da Stella 06/12): a função stellaMesa (conta padrão das funções) LIGA o trabalho
# stella-mesa com o robô, o código e o prazo da sala (executar com argumentos próprios).
[ "$ONDE" = teste ] && papel "$N-compute@developer.gserviceaccount.com" roles/run.jobsExecutorWithOverrides
# só no TESTE (B8, 06/12 09:18): a github-publica sobe o trabalho stella-mesa RODANDO COMO stella-nuvem (o crachá dos robôs na nuvem,
# sem chave). Para isso ela precisa "usar" aquela conta — o papel vale SÓ na conta stella-nuvem, não no projeto.
if [ "$ONDE" = teste ]; then
  # a github-publica não pode mudar a permissão de outra conta (de propósito); quem dá é o dono, UMA vez, no Cloud Shell. Aqui só confere.
  if gcloud iam service-accounts get-iam-policy "stella-nuvem@$P.iam.gserviceaccount.com" --project "$P" --format=json 2>/dev/null \
       | grep -A3 '"roles/iam.serviceAccountUser"' | grep -q "serviceAccount:$SA"; then
    echo "ok  github-publica pode usar a conta stella-nuvem (só nela)"
  else
    echo "FALTA (o dono, uma vez, no Cloud Shell do lafouch-teste):"
    echo "  gcloud iam service-accounts add-iam-policy-binding stella-nuvem@$P.iam.gserviceaccount.com --project $P --member serviceAccount:$SA --role roles/iam.serviceAccountUser"
    FALHOU=1
  fi
fi
# só no TESTE (B2, aprovada 05/12 23:54): a PRESENÇA AO VIVO dos robôs mora no Realtime Database do teste (a instância padrão,
# grátis). Cria se não existir; as regras dela (database.teste.rules.json) sobem pelo publicar-nuvem.yml.
if [ "$ONDE" = teste ]; then
  RTDB="https://firebasedatabase.googleapis.com/v1beta/projects/$P/locations/us-central1/instances"
  TK=$(gcloud auth print-access-token)
  if curl -sf -H "Authorization: Bearer $TK" -H "x-goog-user-project: $P" "$RTDB/$P-default-rtdb" >/dev/null; then
    echo "ok  Realtime Database do teste já existe ($P-default-rtdb)"
  else
    tenta gcloud services enable firebasedatabase.googleapis.com --project "$P" -q >/dev/null 2>&1 || true
    RESP=$(curl -s -X POST -H "Authorization: Bearer $TK" -H "x-goog-user-project: $P" -H "Content-Type: application/json" \
      "$RTDB?databaseId=$P-default-rtdb" -d '{"type":"DEFAULT_DATABASE"}')
    if echo "$RESP" | grep -q '"state"'; then echo "ok  Realtime Database do teste criado ($P-default-rtdb, us-central1)"
    else echo "ERRO ao criar o Realtime Database do teste: $(echo "$RESP" | tr -d '\n' | head -c 400)"; FALHOU=1; fi
  fi
fi
# só no TESTE (Fila 123, 03/12 21:18): o LaFouch Teste entra ANÔNIMO (relatório de erro e sala do teste ao vivo). Na loja real, nunca.
if [ "$ONDE" = teste ]; then
  anonimo() { curl -sf -X PATCH "https://identitytoolkit.googleapis.com/admin/v2/projects/$P/config?updateMask=signIn.anonymous.enabled" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "x-goog-user-project: $P" -H "Content-Type: application/json" \
    -d '{"signIn":{"anonymous":{"enabled":true}}}'; }
  tenta anonimo && echo "ok  login anônimo ligado (só no teste)" || { echo "ERRO ao ligar o login anônimo"; FALHOU=1; }
fi

if [ "$ONDE" = teste ]; then
  conta github-le "GitHub lê o projeto de teste (relatórios)"
  papel "github-le@$P.iam.gserviceaccount.com" roles/datastore.viewer
  papel "github-le@$P.iam.gserviceaccount.com" roles/storage.objectViewer
  # o primeiro build das funções num projeto novo usa a conta padrão do Compute
  for R in roles/cloudbuild.builds.builder roles/artifactregistry.writer roles/logging.logWriter roles/storage.objectViewer; do
    papel "$N-compute@developer.gserviceaccount.com" "$R"; done
  for S in RESEND_KEY GH_APP_ID GH_APP_KEY PIX_ROBO; do
    gcloud secrets describe "$S" >/dev/null 2>&1 || printf 'teste-sem-envio' | gcloud secrets create "$S" --data-file=- --replication-policy=automatic >/dev/null
    echo "ok  segredo de mentira $S"
    # as funções rodam com a conta padrão do Compute: ela lê o segredo (sem isto o deploy tenta dar o acesso e é barrado)
    tenta gcloud secrets add-iam-policy-binding "$S" --member="serviceAccount:$N-compute@developer.gserviceaccount.com" \
      --role=roles/secretmanager.secretAccessor --condition=None -q && echo "ok  funções leem $S" || { echo "ERRO no acesso a $S"; FALHOU=1; }
  done
  # o que o 1º deploy faria sozinho com poder de dono (no projeto real foi o dono quem publicou a 1ª vez): gatilhos e agenda
  tenta gcloud beta services identity create --service=pubsub.googleapis.com -q
  tenta gcloud beta services identity create --service=eventarc.googleapis.com -q
  papel "service-$N@gcp-sa-pubsub.iam.gserviceaccount.com" roles/iam.serviceAccountTokenCreator
  papel "service-$N@gcp-sa-eventarc.iam.gserviceaccount.com" roles/eventarc.serviceAgent
  for R in roles/run.invoker roles/eventarc.eventReceiver; do papel "$N-compute@developer.gserviceaccount.com" "$R"; done
  # provas na nuvem do teste (tools/teste-cupom): a conta de publicação assina o login de mentira do dono DO TESTE — só neste projeto
  tenta gcloud iam service-accounts add-iam-policy-binding "$SA" --member="serviceAccount:$SA" --role=roles/iam.serviceAccountTokenCreator -q \
    && echo "ok  github-publica assina logins de prova (só no teste)" || { echo "ERRO na assinatura de prova"; FALHOU=1; }
fi
# um papel que faltou (ex.: o que só o dono dá no Cloud Shell) não impede o resto — a ponte e a ligação seguem; o erro é dito NO FIM
# (08/12 noite: o papel da stella-nuvem, que já faltava, parava o script antes de a ponte do teste aceitar o ramo do app)

gcloud iam workload-identity-pools describe github --location=global >/dev/null 2>&1 \
  || gcloud iam workload-identity-pools create github --location=global --display-name="GitHub" >/dev/null
echo "ok  ponte (pool) github"
# quais ramos a ponte aceita (um lugar só). Loja real: só o main. Teste: também o ramo do app ao vivo (dono 08/12 noite, por escrito)
RAMOS="main"
[ "$ONDE" = teste ] && RAMOS="main app/atualiza-ao-vivo"
REFS=""
for R in $RAMOS; do REFS="${REFS:+$REFS || }assertion.ref=='refs/heads/$R'"; done
CONDICAO="assertion.repository=='$REPO' && ($REFS)"
if gcloud iam workload-identity-pools providers describe lafouch --location=global --workload-identity-pool=github >/dev/null 2>&1; then
  # no teste a condição da ponte que já existe acompanha a lista acima; a da loja real não é tocada
  if [ "$ONDE" = teste ]; then
    tenta gcloud iam workload-identity-pools providers update-oidc lafouch --location=global --workload-identity-pool=github \
      --attribute-condition="$CONDICAO" || { echo "ERRO ao ajustar a condição da ponte"; exit 1; }
  fi
else
  gcloud iam workload-identity-pools providers create-oidc lafouch --location=global --workload-identity-pool=github \
    --issuer-uri="https://token.actions.githubusercontent.com" \
    --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository,attribute.ref=assertion.ref" \
    --attribute-condition="$CONDICAO" >/dev/null || { echo "ERRO ao criar a ponte"; exit 1; }
fi
echo "ok  ponte só para $REPO, ramos: $RAMOS"

liga() {
  tenta gcloud iam service-accounts add-iam-policy-binding "$1@$P.iam.gserviceaccount.com" --role=roles/iam.workloadIdentityUser \
    --member="principalSet://iam.googleapis.com/projects/$N/locations/global/workloadIdentityPools/github/attribute.repository/$REPO" -q \
    && echo "ok  o GitHub (só esse repositório) pode usar a conta $1" \
    || { echo "ERRO: não deu para ligar o GitHub à conta $1. Mande a foto desta tela para a sessão NUVEM."; exit 1; }
}
liga github-publica
[ "$ONDE" = teste ] && liga github-le
[ "$FALHOU" = 1 ] && { echo; echo "ERRO: algum papel não foi dado (veja o FALTA acima). Mande a foto desta tela para a sessão NUVEM."; exit 1; }
echo
echo "PRONTO. Avise a sessão NUVEM: 'configurei $ONDE, número $N'."
