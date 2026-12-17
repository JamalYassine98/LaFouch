"""AS PALAVRAS QUE O INTELECTO LEVA AO CÉREBRO (cerebro/intelecto/lingua.json, que o porta.py lê), feitas do material da escola:
  pt · es    as palavras que só existem em português ou só em espanhol (dono 16/12 07:18: o detector serve também ao Intelecto maior), tiradas
             da COLHEITA (≥8 vezes de um lado e ≤3% do outro) + as escritas do dicionário que só uma língua tem;
  palavras   O DICIONÁRIO DE GÍRIAS E ABREVIAÇÕES (dono 17/12 18:53–18:55, aprovado: "é só fazer um dicionario de girias e abreviações"): UM lugar
             só — escola/intelecto/palavras.jsonl, uma linha por escrita do cliente {escrita, tipo (abreviação · gíria · escrita), pt, es} —, nas
             duas línguas. Antes eram duas listas escritas no programa (porta._ABREV, só português; ABREV_PT/ES aqui).
  OS MOLDES — A BIBLIOTECA DE PALAVRAS, PARTE 1 (dono 17/12 19:32–19:41: "Não faz SENTIDO as fichas se repetirem… Hoy quiero comer algo rico /
             Hoy quiero tomar algo refrescante" · "uma biblioteca de palavras… com os conhecimentos necessários para formular uma frase
             correta" · "Perfeito pode fazer"; esboço: work/esbocos/intelecto-maior-no-cerebro/ESTUDO-MEMORIA-ESTUDA-SABE.md): a parte IGUAL
             das frases da colheita, uma vez só, com o que cabe na lacuna e a que situação cada coisa leva (moldes(), abaixo). Ainda não vai
             ao cérebro: a parte que liga o catálogo a eles vem depois, com o dono (as palavras por família também).
Uso: python3 work/stella/escola/lingua_vocab.py           (rodar de novo quando o dicionário ou a colheita mudar)
     python3 work/stella/escola/lingua_vocab.py moldes [es|pt] ["o começo ou o molde, com _ na lacuna"]   (ver os moldes; só lê)"""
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


def moldes(comeco=(5, 3), lacuna=3):
    """A PARTE IGUAL DAS FRASES, UMA VEZ → {'jeitos': n, 'cobertos': n, 'moldes': {(língua, o molde): {o que cabe: as situações}}}. Dois moldes:
    o COMEÇO igual ("voy a _": as 2 ou 3 primeiras palavras, em comeco[0]+ jeitos de comeco[1]+ situações; cabe o resto da frase) e a
    LACUNA de uma palavra ("gracias por la _": a mesma frase com `lacuna`+ palavras diferentes num lugar; cabe a palavra). O {robo} sai."""
    J = []
    for f in glob.glob(os.path.join(COLHEITA, '*', '*.jsonl')):
        if os.path.basename(os.path.dirname(f)) == 'estudo': continue   # o estudo de frases não é situação colhida
        for l in open(f, encoding='utf-8'):
            try: r = json.loads(l)
            except Exception: continue
            for j in r.get('jeitos') or []:
                w = tuple(re.findall(r'[^\W\d_]+', j.replace('{robo}', ' ').lower()))
                if len(w) >= 3: J.append((r.get('lingua'), r.get('situacao'), w))
    M = collections.defaultdict(lambda: collections.defaultdict(set))
    for lg, s, w in J:
        for n in (2, 3):
            if len(w) > n: M[(lg, ' '.join(w[:n]) + ' _')][' '.join(w[n:])].add(s)
        for i in range(len(w)): M[(lg, ' '.join(w[:i] + ('_',) + w[i + 1:]))][w[i]].add(s)
    vale = lambda k, v: (len(v) >= comeco[0] and len(set().union(*v.values())) >= comeco[1]) if k[1].endswith(' _') and len(k[1].split()) <= 4 else len(v) >= lacuna
    M = {k: {c: sorted(s) for c, s in v.items()} for k, v in M.items() if vale(k, v)}
    tem = lambda lg, w: any((lg, ' '.join(w[:n]) + ' _') in M for n in (2, 3) if len(w) > n) or any((lg, ' '.join(w[:i] + ('_',) + w[i + 1:])) in M for i in range(len(w)))
    return {'jeitos': len(J), 'cobertos': sum(tem(lg, w) for lg, _s, w in J), 'moldes': M}


if __name__ == '__main__':
    import sys
    if sys.argv[1:2] == ['moldes']:
        B = moldes(); lg = (sys.argv[2:3] or [''])[0]; qual = ' '.join(sys.argv[3:]).lower().strip()
        print('frases de 3+ palavras: %d · encaixam num molde: %d (%.0f%%) · moldes: %d' % (B['jeitos'], B['cobertos'], 100.0 * B['cobertos'] / B['jeitos'], len(B['moldes'])))
        V = [(l, m, v) for (l, m), v in sorted(B['moldes'].items(), key=lambda kv: -len(kv[1])) if (not lg or l == lg) and (not qual or m == qual)]
        for l, m, v in V[:1 if qual else 15]:   # um molde pedido: tudo o que cabe nele; sem pedir: os 15 maiores, com 4 exemplos
            print('%s · %s ← %d: %s' % (l, m, len(v), ' | '.join('%s → %s' % (c, ', '.join(s)) for c, s in sorted(v.items())[:len(v) if qual else 4])))
        sys.exit()
    d = monta(); json.dump(d, open(SAIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('pt %d · es %d · dicionário %d → %s' % (len(d['pt']), len(d['es']), len(d['palavras']), os.path.normpath(SAIDA)))
