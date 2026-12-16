"""A LISTA DE PALAVRAS DA LÍNGUA (dono 16/12 07:18: o detector serve também ao Intelecto maior): as palavras que só existem em português ou só em espanhol,
tiradas da COLHEITA (≥8 vezes de um lado e ≤3% do outro) + as abreviações do cliente. Grava cerebro/intelecto/lingua.json, que o porta.py lê.
Uso: python3 work/stella/escola/lingua_vocab.py"""
import glob, json, os, re, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); COLHEITA = os.path.join(AQUI, 'intelecto', 'colheita')
SAIDA = os.path.join(AQUI, '..', 'cerebro', 'intelecto', 'lingua.json')
# abreviações e escritas rápidas do cliente (só de um lado); "ola"/"q"/"ta"/"to" existem nos dois e ficam de fora
ABREV_PT = 'vc vcs pq tb tbm blz obg pfv hj td kd kero kria msm nao qdo qto mto cmg dps'.split()
ABREV_ES = 'xq tmb grax kiero toy oy pa cn mxo tdo bno'.split()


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
    return {'pt': sorted(set(pt) | set(ABREV_PT)), 'es': sorted(set(es) | set(ABREV_ES))}


if __name__ == '__main__':
    d = monta(); json.dump(d, open(SAIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('pt %d · es %d → %s' % (len(d['pt']), len(d['es']), os.path.normpath(SAIDA)))
