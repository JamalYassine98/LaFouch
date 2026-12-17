"""AS PALAVRAS QUE O INTELECTO LEVA AO CÉREBRO (cerebro/intelecto/lingua.json, que o porta.py lê), feitas do material da escola:
  pt · es    as palavras que só existem em português ou só em espanhol (dono 16/12 07:18: o detector serve também ao Intelecto maior), tiradas
             da COLHEITA (≥8 vezes de um lado e ≤3% do outro) + as escritas do dicionário que só uma língua tem;
  palavras   O DICIONÁRIO DE GÍRIAS E ABREVIAÇÕES (dono 17/12 18:53–18:55, aprovado: "é só fazer um dicionario de girias e abreviações"): UM lugar
             só — escola/intelecto/palavras.jsonl, uma linha por escrita do cliente {escrita, tipo (abreviação · gíria · escrita), pt, es} —, nas
             duas línguas. Antes eram duas listas escritas no programa (porta._ABREV, só português; ABREV_PT/ES aqui).
Uso: python3 work/stella/escola/lingua_vocab.py   (rodar de novo quando o dicionário ou a colheita mudar)"""
import glob, json, os, re, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); COLHEITA = os.path.join(AQUI, 'intelecto', 'colheita'); DICIONARIO = os.path.join(AQUI, 'intelecto', 'palavras.jsonl')
SAIDA = os.path.join(AQUI, '..', 'cerebro', 'intelecto', 'lingua.json')


def dicionario():
    """{a escrita do cliente (sem acento, minúscula): {'pt': a palavra inteira, 'es': …}} — só as línguas em que a escrita existe"""
    D = {}
    for l in open(DICIONARIO, encoding='utf-8'):
        if l.strip(): x = json.loads(l); D[x['escrita']] = {k: x[k] for k in ('pt', 'es') if x.get(k)}
    return D


def monta():
    c = {'pt': collections.Counter(), 'es': collections.Counter()}; tok = lambda s: set(re.findall(r"[a-záéíóúñãõçêâô]+", s.lower()))
    for f in glob.glob(os.path.join(COLHEITA, '*', '*.jsonl')):
        for l in open(f, encoding='utf-8'):
            try: r = json.loads(l)
            except Exception: continue
            if r.get('lingua') in c:
                for j in r.get('jeitos') or []: c[r['lingua']].update(tok(j))
    ou = lambda a, b: sorted(w for w, n in c[a].items() if n >= 8 and c[b][w] <= n * .03 and len(w) >= 2)
    pt, es = ou('pt', 'es'), ou('es', 'pt')
    D = dicionario(); so = lambda a, b: {w for w, p in D.items() if a in p and b not in p and len(w) >= 2 and c[b][w] <= c[a][w] * .03}   # a escrita que só uma língua tem é marca dela, pela mesma conta das outras palavras (quase nunca do outro lado)
    return {'pt': sorted(set(pt) | so('pt', 'es')), 'es': sorted(set(es) | so('es', 'pt')), 'palavras': D}


if __name__ == '__main__':
    d = monta(); json.dump(d, open(SAIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('pt %d · es %d · dicionário %d → %s' % (len(d['pt']), len(d['es']), len(d['palavras']), os.path.normpath(SAIDA)))
