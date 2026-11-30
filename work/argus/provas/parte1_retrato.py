# ARGUS · prova da Parte 1 (o retrato):
#  1 grava o retrato de 3 telas do app de hoje (escuro e claro + ligações) · 2 grava de novo e sai IGUAL (peças e ligações)
#  3 esboço numa cópia do app (demo-iva): o retrato registra a proposta ("IVA" e "10%" à direita) e o app de hoje continua igual
#  4 proteção: sem aprovação = pendente; aprovação que não está na lista viva = inválida · 5 ajuste: o retrato anterior vai para obsoletos
import os, sys, json, copy
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato, esboco
import shutil
retrato.P_APP = '/tmp/argus_retratos_teste'; retrato.OBS = '/tmp/argus_obsoletos_teste'   # a prova não suja os retratos de verdade
shutil.rmtree(retrato.P_APP, ignore_errors=True); shutil.rmtree(retrato.OBS, ignore_errors=True)
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
REG = __import__('retrato').precos('regras')
TELAS = {'precos-regras': {'nome': 'Preços › Regras', 'passos': REG, 'cenario': 'normal'},
         'fornecedores': {'nome': 'Fornecedores', 'passos': ["()=>__LF.inicioGo('lotes')"], 'cenario': 'normal'},
         'inicio': {'nome': 'Início', 'passos': [], 'cenario': 'normal'}}
def sem_fotos(pl): x = copy.deepcopy(pl); return x
with sync_playwright() as pw:
    G = {}
    for id_, t in TELAS.items():
        a = retrato.grava(pw, 'hoje-' + id_, t); b = retrato.grava(pw, 'hoje-' + id_, t)
        G[id_] = a
        npc = {k: len(v['pecas']) for k, v in a['temas'].items()}
        ok('retrato gravado · ' + t['nome'], all(npc.values()) and a['titulo'], 'peças %s · título "%s" · %d ligações' % (npc, a['titulo'], len(a['ligacoes'])))
        tira = lambda pl: {k: {kk: vv for kk, vv in v.items() if kk != '_foto'} for k, v in pl['temas'].items()}
        ok('gravada 2× sai igual · ' + t['nome'], tira(a) == tira(b) and a['ligacoes'] == b['ligacoes'],
           '' if tira(a) == tira(b) else 'peças diferentes' if a['ligacoes'] == b['ligacoes'] else 'ligações diferentes')
        retrato.salva(a)
    # 3 esboço numa cópia do app
    www = esboco.prepara('demo-iva'); porta = esboco.serve(www, 8831)
    e = retrato.grava(pw, 'demo-iva', TELAS['precos-regras'], porta=porta, com_ligacoes=False)
    P = e['temas']['escuro']['pecas']
    iva = [p for p in P if p['texto'] == 'IVA']; dez = [p for p in P if p['texto'] == '10%']
    ok('esboço na cópia: "IVA" vira título sozinho', bool(iva), '%d peça(s)' % len(iva))
    ok('esboço na cópia: "10%" fica à direita, na mesma linha', bool(iva and dez) and dez[0]['caixa'][0] > 300 and abs((dez[0]['caixa'][1] + dez[0]['caixa'][3] / 2) - (iva[0]['caixa'][1] + iva[0]['caixa'][3] / 2)) < 12,
       'x=%s' % (dez[0]['caixa'][0] if dez else '—'))
    h = G['precos-regras']['temas']['escuro']['pecas']
    ok('o app de hoje continua com "IVA · 10%" (o src/ real não mudou)', any(p['texto'] == 'IVA · 10%' for p in h))
    # 4 proteção
    ok('retrato sem aprovação = pendente', retrato.valida(G['inicio']) == 'pendente')
    x = dict(G['inicio'], aprovacao='APROVADO esboço que não existe 99zz'); ok('aprovação fora da lista viva = inválida', retrato.valida(x).startswith('INVÁLIDA'))
    y = dict(G['inicio'], aprovacao='APROVADOS: **89b**'); ok('aprovação achada na lista viva = aprovada', retrato.valida(y) == 'aprovada')
    # 5 ajuste: a anterior vai para obsoletos
    retrato.salva(G['inicio']); obs = retrato.OBS
    ok('ajuste: o retrato anterior vai para obsoletos', any(n.startswith('hoje-inicio_') for n in os.listdir(obs)) and os.path.exists(retrato.caminho({'id': 'hoje-inicio'})))
    fotos = [f for f in os.listdir(retrato.P_APP) if f.startswith('hoje-inicio_') and f.endswith('.jpg')]
    ok('depois do ajuste, o retrato novo tem as duas fotos no lugar', sorted(fotos) == ['hoje-inicio_claro.jpg', 'hoje-inicio_escuro.jpg'], str(fotos))
    retrato.salva(e); ok('retrato do esboço guardado com as fotos', all(os.path.exists(os.path.join(retrato.P_APP, 'demo-iva_%s.jpg' % t)) for t in ('claro', 'escuro')))
json.dump(R, open('/tmp/argus_p1.json', 'w'), ensure_ascii=False, indent=1)
print('\n%d de %d ok' % (sum(1 for x in R if x[1]), len(R)))
