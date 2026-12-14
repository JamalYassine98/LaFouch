# ESCOLA DA VOZ · ENTONAÇÃO NO LUGAR CERTO (07/12 noite): a prova pela cartilha deu 3 de 9 porque a melodia foi dada esticada na frase
# inteira. A metodologia que acertou o "sh" mede NO LUGAR CERTO — aqui, da ÚLTIMA SÍLABA FORTE até o fim da fala (o par "¿Eres Javier?" /
# "Eres Javier." só difere ali). O que ela recebe continua sem regra: o tom em semitons em relação ao tom da própria sílaba forte
# (20 pontos da sílaba forte ao fim + 10 pontos antes dela) e a força nos mesmos pedaços. Quem separa os tipos é o aprendizado.
# Livros: a cartilha (aulas 1–20) + o Common Voice LIMPO pelo professor (cartilha_escola.py); PROVA: as aulas 21–27 e, às cegas, o Argus.
# Retomável: guarda a melodia de cada fala em <escola>/melodia_lugar.jsonl.   python3 entonacao_lugar.py [falas do CV=3000]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, sys, json, csv, pickle, random, collections
import numpy as np, librosa
import entonacao as en, entonacao_escola as ee, cartilha_escola_base as cb
csv.field_size_limit(10 ** 8)
NCV = int(sys.argv[1]) if __name__ == '__main__' and len(sys.argv) > 1 else 3000   # importado: o padrão
GUARDA = casa.pc_escola('melodia_lugar.jsonl')


def _pts(x, n): return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x) if len(x) >= 2 else np.zeros(n)


def melodia_lugar(frase, a, sr=16000, lingua='es'):
    t0, acaba = en.nucleo(frase, a, sr, lingua)
    if t0 is None: return None
    tp, fp = en.tom(a, sr); v = fp > 0
    nuc = fp[v & (tp >= t0) & (tp < t0 + 0.08)]
    if len(nuc) < 3: return None
    ref = np.median(nuc); st = np.full(len(fp), np.nan); st[v] = 12 * np.log2(fp[v] / ref)
    idx = np.where(v)[0]
    if len(idx) < 10: return None
    st = np.interp(np.arange(len(fp)), idx, st[idx])
    depois = st[(tp >= t0) & (tp <= acaba)]; antes = st[(tp < t0) & (tp >= tp[idx[0]])]
    E = librosa.feature.rms(y=a, frame_length=400, hop_length=160)[0]; E = 20 * np.log10(E + 1e-6); te = np.arange(len(E)) * 0.01
    Ed = E[(te >= t0) & (te <= acaba)]; Ea = E[te < t0]
    if len(depois) < 5: return None
    return np.concatenate([_pts(depois, 20), _pts(antes, 10), _pts(Ed - E.max(), 10), _pts(Ea - E.max(), 5), [acaba - t0]])


if __name__ == '__main__':
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    feitos = {}
    if os.path.exists(GUARDA):
        for l in open(GUARDA, encoding='utf-8'): x = json.loads(l); feitos[x['id']] = x
    o = open(GUARDA, 'a', encoding='utf-8')
    def guarda(i, tipo, m, extra):
        x = dict(id=i, tipo=tipo, m=None if m is None else [round(float(z), 4) for z in m], **extra); o.write(json.dumps(x, ensure_ascii=False) + '\n'); o.flush(); feitos[i] = x
    for z in cb.aulas():   # a cartilha cortada (frase, tipo, pedaço, aula)
        i = 'cart-%d-%s' % (z['n'], z['frase'])
        if i not in feitos: guarda(i, z['tipo'], melodia_lugar(z['frase'], z['a']), {'prova': z['n'] >= 21, 'cv': False})
    R = [r for r in csv.reader(open(casa.pc_escola('entonacao/es.tsv'), encoding='utf-8'), delimiter='\t') if ee.tipo(r[2])]
    random.seed(8); random.shuffle(R)
    por = collections.Counter(); alvo = {0: NCV // 2, 1: NCV // 4, 2: NCV // 4}
    for r in R:
        k = ee.TIPOS.index(ee.tipo(r[2]))
        if por[k] >= alvo[k]: continue
        i = 'cv-' + r[1]; por[k] += 1
        if i in feitos: continue
        try:
            a, _ = librosa.load(os.path.join(casa.pc_escola('entonacao/es/clips'), r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
            guarda(i, k, melodia_lugar(r[2], a), {'prova': False, 'cv': True, 'cid': r[0]})
        except Exception as e: print('erro', r[1], e, flush=True)
        if sum(por.values()) % 300 == 0: print('cv', dict(por), flush=True)
    D = [x for x in feitos.values() if x['m'] is not None]
    Xp = np.array([x['m'] for x in D if not x['cv'] and not x['prova']]); Yp = np.array([x['tipo'] for x in D if not x['cv'] and not x['prova']])
    prof = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=4000, class_weight='balanced')).fit(Xp, Yp)
    cv = [x for x in D if x['cv']]; Xc = np.array([x['m'] for x in cv]); Yc = np.array([x['tipo'] for x in cv])
    P = prof.predict_proba(Xc); limpo = P[np.arange(len(Yc)), Yc] >= 0.5
    print('livro limpo: %d de %d do Common Voice (%s)' % (limpo.sum(), len(Yc), ', '.join('%s %d' % (ee.TIPOS[k], (limpo & (Yc == k)).sum()) for k in range(3))))
    reg = make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=4000, class_weight='balanced')).fit(
        np.concatenate([Xc[limpo], Xp]), np.concatenate([Yc[limpo], Yp]))
    pickle.dump(reg, open(casa.pc_escola('entonacao-lugar-es.pkl'), 'wb'))
    ok = n = 0
    for x in D:
        if not x['prova']: continue
        p = reg.predict_proba([x['m']])[0]; k = int(p.argmax()); ok += k == x['tipo']; n += 1
        print('   %-32s certo: %-8s · ela: %-8s (%.2f)' % (x['id'][5:37], ee.TIPOS[x['tipo']], ee.TIPOS[k], p.max()))
    print('PROVA no lugar certo: %d de %d' % (ok, n), flush=True)
    F = json.load(open(os.path.join(cb.PROVA_ARGUS, 'frases.json'), encoding='utf-8'))
    for k in ('9', '9b', '10', '10b', '11', '12'):
        a, _ = librosa.load(os.path.join(cb.PROVA_ARGUS, k + '.wav'), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
        m = melodia_lugar(F[k], a)
        print('   ARGUS %-4s %-24s %s' % (k, F[k], 'sem sílaba forte' if m is None else 'afirma %.2f · pergunta %.2f · exclama %.2f' % tuple(reg.predict_proba([m])[0])))
