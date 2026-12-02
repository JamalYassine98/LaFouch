#!/bin/bash
# ARGUS · acompanha uma rodada do Argus da nuvem: o estado e as linhas novas do registro ("[argus app rapida · 12.3 min] …"),
# até ela terminar. "uma" = mostra uma vez e sai. Usado pelo .github/workflows/stella-argus.yml (sem o dono colar comando).
E=$1; UMA=$2; P=${P:-lafouch-teste}; REG=${REG:-us-central1}; DESDE=2000-01-01T00:00:00Z
[ -n "$E" ] || { echo "qual rodada?"; exit 1; }
estado() { gcloud run jobs executions describe "$E" --region "$REG" --project "$P" --format='value(status.startTime,status.completionTime,status.succeededCount,status.failedCount)'; }
linhas() {
  gcloud logging read "labels.\"run.googleapis.com/execution_name\"=\"$E\" AND timestamp>\"$DESDE\"" --project "$P" --order asc \
    --limit 500 --format='value(timestamp,textPayload)' 2>/tmp/acomp.err | while IFS=$'\t' read -r ts txt; do echo "$txt"; echo "$ts" > /tmp/acomp.ts; done
  [ -s /tmp/acomp.err ] && { echo "(sem permissão para ler o registro: $(head -c 200 /tmp/acomp.err))"; : > /tmp/acomp.err; }
  [ -f /tmp/acomp.ts ] && DESDE=$(cat /tmp/acomp.ts)
}
while true; do
  S=$(estado); linhas
  set -- $S
  if [ -n "$UMA" ]; then echo "ESTADO $E: começou $1 · fim ${2:--} · certo ${3:-0} · falhou ${4:-0}"; exit 0; fi
  case "$S" in *T*Z*T*Z*) echo "TERMINOU $E: $S"; exit 0;; esac
  sleep 60
done
