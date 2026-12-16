#!/usr/bin/env python3
# Diagnóstico da MESA no lafouch-teste (COFRE, 06/12): SÓ LÊ. Mostra os pedidos sala_entra que ainda valem, a sala de cada um,
# os marcos da stellaMesa e a presença ao vivo. O código da sala aparece mascarado (só os 2 últimos números).
import json, os, sys, time, urllib.request
T = os.environ['GOOGLE_TOKEN']; P = 'lafouch-teste'
BASE = 'https://firestore.googleapis.com/v1/projects/%s/databases/(default)/documents' % P
def pede(url, corpo=None):
    r = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo else None,
                               headers={'Authorization': 'Bearer ' + T, 'Content-Type': 'application/json'})
    try: return json.load(urllib.request.urlopen(r, timeout=20))
    except urllib.error.HTTPError as e: return {'erro': e.code, 'msg': e.read().decode()[:200]}
def val(v):
    if not isinstance(v, dict): return v
    for k, x in v.items():
        if k == 'mapValue': return {a: val(b) for a, b in x.get('fields', {}).items()}
        if k == 'arrayValue': return [val(b) for b in x.get('values', [])]
        return x
mask = lambda c: '****' + str(c)[-2:]
print('agora (UTC):', time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()))
def pedidos(acao):   # os pedidos de uma ação, do mais velho ao mais novo
    q = {'structuredQuery': {'from': [{'collectionId': 'stellaPedidos'}], 'where': {'fieldFilter': {'field': {'fieldPath': 'acao'}, 'op': 'EQUAL', 'value': {'stringValue': acao}}}}}
    return sorted((d['document'] for d in pede(BASE + ':runQuery', q) if 'document' in d), key=lambda d: d.get('createTime') or d.get('updateTime') or '')
# as conversas com o robô (o escritório): quem pegou, o estado e a resposta — o erro do corpo da nuvem aparece aqui (o texto do dono NÃO:
# o registro do GitHub é público)
conv = pedidos('conversa')
print('== pedidos conversa (%d no total; os 8 mais novos):' % len(conv))
for d in conv[-8:]:
    f = {k: val(v) for k, v in d.get('fields', {}).items()}
    try: dg = json.loads(f.get('resposta') or '{}').get('degrau')   # QUEM respondeu (dono 12/12 17:57: "ele usa ou não a memória?")
    except (ValueError, AttributeError): dg = None
    print('  ', d['name'].split('/')[-1], 'criado', d.get('createTime'), '| para', f.get('para'), '| estado', f.get('estado'), '| degrau', dg, '| resposta', str(f.get('resposta', ''))[:300])
docs = pedidos('sala_entra')
print('== pedidos sala_entra (%d no total; os 6 mais novos):' % len(docs))
codigos = []
for d in docs[-6:]:
    f = {k: val(v) for k, v in d.get('fields', {}).items()}; dd = f.get('dados') or {}
    print('  ', d['name'].split('/')[-1], 'criado', d.get('createTime'), '| para', f.get('para'), '| de', f.get('de'), '| estado', f.get('estado'),
          '| código', mask(dd.get('codigo', '')), '| vence', dd.get('vence'), '| chama', dd.get('chama'), '| resposta', str(f.get('resposta', ''))[:120])
    if dd.get('codigo'): codigos.append(dd['codigo'])
for c in dict.fromkeys(reversed(codigos)):
    s = pede(BASE + '/salas/' + c)
    if 'fields' in s:
        f = {k: val(v) for k, v in s['fields'].items()}
        print('== sala', mask(c), '| estado', f.get('estado'), '| criada', f.get('criada'), '| vence', f.get('vence'), '| sessoes', f.get('sessoes'), '| uid', str(f.get('uid'))[:6] + '…')
    else: print('== sala', mask(c), '| NÃO existe', s.get('erro', ''))
    for col in ('mensagens',):
        m = pede(BASE + '/salas/' + c + '/' + col + '?pageSize=20')
        print('   mensagens:', [(x['name'].split('/')[-1], val(x['fields'].get('de')), val(x['fields'].get('sessao')), val(x['fields'].get('pensando'))) for x in m.get('documents', [])])
mn = pede(BASE + '/stellaMesaNuvem?pageSize=20')
print('== stellaMesaNuvem (marcos):', [(mask(x['name'].split('/')[-1].split('-')[0]) + '-' + x['name'].split('-')[-1], x.get('createTime')) for x in mn.get('documents', [])] or mn)
# o CÉREBRO da Stella (07/12): só o tamanho e a hora de cada documento — nunca o conteúdo
for col in ('stellaAprendizado', 'stellaMemoria'):
    r = pede(BASE + '/' + col + '?pageSize=20')
    print('== cérebro %s:' % col, [(x['name'].split('/')[-1], x.get('fields', {}).get('robo', {}).get('stringValue'),
        len([l for l in x.get('fields', {}).get('linhas', {}).get('stringValue', '').splitlines() if l.strip()]), x.get('updateTime'))
        for x in r.get('documents', [])] or r)
pr = pede('https://%s-default-rtdb.firebaseio.com/presenca.json?access_token=%s' % (P, T))
print('== presença ao vivo:', pr)
