#!/bin/bash
# SOBE A MÁQUINA DA CONVERSA: monta no Google a imagem leve e põe no ar o trabalho "stella-mesa", que atende o dono quando o PC está desligado (central/nuvem/mesa.py). Mora na
# casa dela (casa.CASA_NUVEM), só no grátis. Só roda com a ordem do dono, no computador em que o gcloud tem o login dele: nenhuma senha passa por aqui.
set -e
R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); CTX=$(mktemp -d); trap 'rm -rf "$CTX"' EXIT   # a raiz do projeto · o que vai na imagem (sai no fim, dê no que der)
casa() { python3 -c "import sys; sys.path.insert(0, sys.argv[1]); import casa; v = getattr(casa, sys.argv[2]); print(v(*sys.argv[3:]) if callable(v) else v)" "$R/work/stella" "$@"; }   # os endereços vêm da casa
P=${ARGUS_PROJETO:-$(casa CASA_NUVEM)}; REG=${ARGUS_REGIAO:-us-central1}; VERSAO=$(git -C "$R" rev-parse --short HEAD); IMG="$REG-docker.pkg.dev/$P/stella/stella-mesa:$VERSAO"
CONTA=$(casa conta nuvem)   # o crachá desta máquina: uma conta sem chave
livro() { python3 "$R/work/stella/base/cotas.py" "$@"; }                                          # o livro das contas do mês
anota() { livro "$@" || echo "AVISO: o livro das contas não anotou ($*): a subida segue"; }        # anotar nunca para uma subida que já começou

# O QUE VAI: só o que a conversa usa (sem os retratos, os projetos, as provas, os relatórios e as ferramentas), e o que ela sabe do projeto, como está agora: o status, o mapa aprovado e os caminhos das telas
tar -C "$R" --exclude=__pycache__ --exclude=work/esbocos --exclude=saida --exclude='work/stella/robos/argus/retratos' \
    --exclude='work/stella/robos/argus/projetos' --exclude='work/stella/robos/argus/provas' --exclude='work/stella/robos/argus/relatorios' \
    --exclude='work/stella/provas' --exclude='work/stella/ferramentas' -cf - work/stella work/kit | tar -C "$CTX" -xf -
tar -C "$R" -cf - docs/STATUS.md docs/APP-MAPA.md docs/status/sessoes $(cd "$R" && ls work/stella/robos/argus/retratos/app/*.json) | tar -C "$CTX" -xf -
echo "$VERSAO" > "$CTX/work/stella/VERSAO"   # a imagem não leva o git: é daqui que ela sabe a versão que roda (saude.quem_sou)
cp "$R/work/stella/central/nuvem/Dockerfile" "$CTX/Dockerfile"
# ◇ CABE NO GRÁTIS DO MÊS? Não, ou não deu para saber: para aqui, antes de mexer em qualquer coisa. O que a montagem gastou conta também quando ela falha
livro pode cloudbuild_min 10 || { echo "NÃO SUBI: o livro das contas não disse que cabem mais 10 minutos de montagem. Nada mudou na nuvem"; exit 1; }
I=$SECONDS; MONTOU=0; gcloud builds submit "$CTX" --tag "$IMG" --project "$P" || MONTOU=$?
anota gastou cloudbuild_min $(( (SECONDS - I + 59) / 60 ))
[ "$MONTOU" = 0 ] || { echo "NÃO SUBI: a montagem falhou. A máquina que está no ar é a de antes"; exit "$MONTOU"; }

# AS CHAVES: lidas do cofre da casa na hora, nunca postas na imagem. O plano da semana é o do CLAUDE_CODE_OAUTH_TOKEN; as outras são os créditos, que só se usam com as cotas deixando (base/cotas.py)
SEGREDOS=""
for PAR in GROQ_API_KEY=stella-groq ANTHROPIC_API_KEY=stella-anthropic ANTHROPIC_RESERVA_API_KEY=stella-anthropic-reserva CLAUDE_CODE_OAUTH_TOKEN=stella-claude-plano; do K=${PAR%%=*}; S=${PAR#*=}
  if gcloud secrets describe "$S" --project "$P" >/dev/null 2>&1; then
    gcloud secrets add-iam-policy-binding "$S" --project "$P" --member "serviceAccount:$CONTA" \
      --role roles/secretmanager.secretAccessor --condition=None -q >/dev/null
    SEGREDOS="$SEGREDOS,$K=$S:latest"
  else echo "AVISO: o cofre da casa não tem $S: a Stella da nuvem pensa sem ele (o dono cria o segredo $S no Secret Manager de $P)"; fi
done

# NO AR: 1 processador e 2 GB. Ela sai sozinha quando o PC volta, ou a sala acaba; as 8 h são só o teto de segurança (o grátis do mês: ~66 h). Caiu no meio? O Google a liga de novo, uma vez, e ela retoma quem espera
gcloud run jobs deploy stella-mesa --image "$IMG" --region "$REG" --project "$P" --cpu 1 --memory 2Gi --task-timeout 8h \
    --max-retries 1 ${SEGREDOS:+--set-secrets "${SEGREDOS#,}"} --service-account "$CONTA"

# Só a imagem nova fica guardada (o grátis é 0,5 GB). No Windows o gcloud termina cada linha com \r: sem tirar, a etiqueta nunca batia, e a nova também era apagada
gcloud artifacts docker images list "$REG-docker.pkg.dev/$P/stella/stella-mesa" --project "$P" --include-tags --format='value(version,tags)' | tr -d '\r' | \
  while read -r d tags; do case ",$tags," in *",$VERSAO,"*) ;; *) gcloud artifacts docker images delete -q "$REG-docker.pkg.dev/$P/stella/stella-mesa@$d" --project "$P" --delete-tags >/dev/null 2>&1 || true;; esac; done
GB=$(gcloud artifacts repositories describe stella --location "$REG" --project "$P" --format='value(sizeBytes)' | tr -d '\r' | LC_ALL=C awk '$1 > 0 {print $1 / 1e9}') || GB=""
if [ -n "$GB" ]; then anota tem imagens_gb "$GB"; else echo "AVISO: não li o tamanho do depósito das imagens: o livro fica com o número de antes"; fi
echo "PRONTO: $IMG"
