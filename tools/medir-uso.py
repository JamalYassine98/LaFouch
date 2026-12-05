#!/usr/bin/env python3
"""Mede o uso diário da nuvem da loja (Firestore e funções) nos últimos 7 dias — SÓ LÊ (NUVEM, 02/12/2026).

Pedido do dono (02/12 11:43): saber quanto o app e o site JÁ usam do grátis por dia, antes da central da Stella.
Lê as métricas do Google (Cloud Monitoring) com o login que já estiver ativo (gcloud). Nada muda na nuvem.
Uso:  python3 tools/medir-uso.py [projeto]     (padrão: lafouch-2f6bd)
"""
import json, subprocess, sys, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

PROJ = sys.argv[1] if len(sys.argv) > 1 else 'lafouch-2f6bd'
METRICAS = [
    ('leituras', 'firestore.googleapis.com/document/read_count'),
    ('gravações', 'firestore.googleapis.com/document/write_count'),
    ('exclusões', 'firestore.googleapis.com/document/delete_count'),
    ('chamadas às funções', 'run.googleapis.com/request_count'),
]
tok = subprocess.run(['gcloud', 'auth', 'print-access-token'], capture_output=True, text=True, check=True).stdout.strip()
fim = datetime.now(timezone.utc).replace(hour=3, minute=0, second=0, microsecond=0)  # meia-noite do Paraguai (UTC-3)
ini = fim - timedelta(days=7)
dias = {}
for nome, tipo in METRICAS:
    q = urllib.parse.urlencode({
        'filter': 'metric.type="%s"' % tipo,
        'interval.startTime': ini.isoformat().replace('+00:00', 'Z'),
        'interval.endTime': fim.isoformat().replace('+00:00', 'Z'),
        'aggregation.alignmentPeriod': '86400s',
        'aggregation.perSeriesAligner': 'ALIGN_SUM',
        'aggregation.crossSeriesReducer': 'REDUCE_SUM',
    })
    url = 'https://monitoring.googleapis.com/v3/projects/%s/timeSeries?%s' % (PROJ, q)
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'Authorization': 'Bearer ' + tok}), timeout=60))
    except urllib.error.HTTPError as e:
        print('%s: sem acesso (%s)' % (nome, e.code)); continue
    for s in r.get('timeSeries', []):
        for p in s.get('points', []):
            d = (datetime.fromisoformat(p['interval']['endTime'].replace('Z', '+00:00')) - timedelta(hours=3, seconds=1)).strftime('%d/%m')
            v = p['value']
            dias.setdefault(d, {})[nome] = int(v.get('int64Value', v.get('doubleValue', 0)))
print('uso por dia em %s (dia do Paraguai):' % PROJ)
for d in sorted(dias, key=lambda x: (x[3:], x[:2])):
    print('  %s  %s' % (d, ' · '.join('%s %d' % (n, dias[d].get(n, 0)) for n, _ in METRICAS)))
if dias:
    for n, _ in METRICAS:
        vs = [dias[d].get(n, 0) for d in dias]
        print('  máximo de %s num dia: %d · média: %d' % (n, max(vs), sum(vs) // len(vs)))
