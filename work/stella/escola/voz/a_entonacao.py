"""APRENDE A ENTONAÇÃO: ouve um pedaço de fala e diz se soou afirmação, pergunta ou exclamação. Cada língua à parte.

    ouve gente de verdade (os pedaços com a resposta certa), com os dois ouvidos: a melodia e as palavras → aceita os professores de fora que ela mesma reconhece
    → escolhe os professores do livro, de poucos em poucos → a prova, com o que nunca estudou → a certeza que basta
    → ◇ a nota caiu? fica como estava · não: guarda o que aprendeu, e o estúdio usa (intelecto/voz/o_tom)

Quem mede a melodia, quem conhece os professores e a prova de sempre são os estudos da voz (estudos/)."""
import casa
import json, os, pickle, re, sys, types, zlib
from voz import prova_de_ouvido
from voz.prova_de_ouvido import LINGUAS

ESTUDOS = casa.escola('voz', 'estudos')
SOOU = ('uma afirmação', 'uma pergunta', 'uma exclamação')        # os três tipos, na ordem do gabarito
LEVA, PARTES = 8, 3                                               # pessoas do livro de cada vez · a prova em três partes: uma escolhe, outra confirma, e a terceira não escolhe ninguém
CERTEZA, RESPONDE = 0.99, 0.2                                     # acerta 99 de 100 do que responde, e responde ao menos 1 em cada 5


def aula(lg):
    """A AULA INTEIRA, nesta língua. est = o que fica anotado: os professores que ficaram, os que já foram ouvidos, e a nota"""
    G = gente(lg); FX, FY = de_fora(G); est, BX, BY = professores(G, FX, FY); EX, EY = _pilha(G, FX + BX, FY + BY); certas, de, corte, responde = prova(G, EX, EY)
    vale = responde >= RESPONDE * de; print('%s: com certeza ≥ %.2f ela responde %d de %d e acerta 99%% → %s' % (lg, corte or 1, responde, de, 'vale no estúdio' if vale else 'ainda não vale no estúdio'), flush=True)
    if caiu(est, certas): print('%s: a nota cairia (%d → %d): fica o que ela já sabia' % (lg, est['nota'], certas), flush=True)
    else: guarda(G, EX, EY, corte, vale); est.update(nota=int(certas), de=int(de), ativo=bool(vale), responde=responde)
    prova_de_ouvido.guarda('entonacao-%s.json' % lg, est)


def gente(lg):
    """OS PEDAÇOS COM A RESPOSTA CERTA, como ela os ouve → G: {lg, eg: o gabarito, pe: a prova de sempre, ouvido, s: quais são desta língua, n: quantos, X: a melodia e o que as palavras deixam no ouvido}"""
    import numpy as np
    sys.path.insert(0, ESTUDOS); import estuda_gabarito as eg, prova_extra as pe
    G = types.SimpleNamespace(lg=lg, eg=eg, pe=pe, ouvido=Ouvido(), s=eg.LG == lg, X=np.zeros((len(eg.X), eg.X.shape[1] + 1536))); ix = np.where(G.s)[0]; G.n = len(ix)
    for i in ix: G.X[i] = np.concatenate([eg.X[i], G.ouvido('g:%s:%s' % (eg.D[i], zlib.crc32(eg.A[i].tobytes())), eg.A[i], lg)])
    G.ouvido.salva(); print('%s: os dois ouvidos em %d pedaços do gabarito' % (lg, G.n), flush=True); return G


class Ouvido:
    """o ouvido das palavras (Whisper) em cada pedaço; o que ele já ouviu fica guardado: ninguém é ouvido duas vezes"""
    def __init__(s):
        import numpy as np
        s.arq, s.g = prova_de_ouvido.daqui('whisper.npz'), {}
        if os.path.exists(s.arq): z = np.load(s.arq); s.g = dict(zip(z['k'].tolist(), z['v']))

    def __call__(s, chave, audio, lg):
        import estudo_ouvidos_base
        if chave not in s.g: s.g[chave] = estudo_ouvidos_base.whisper(audio() if callable(audio) else audio, lg)[0].astype('float16')
        return s.g[chave].astype('float32')

    def salva(s): import numpy as np; novo = s.arq[:-4] + '-novo.npz'; np.savez(novo, k=np.array(list(s.g)), v=np.array(list(s.g.values()))); os.replace(novo, s.arq)


def _audio(f): import librosa; return librosa.effects.trim(librosa.load(f, sr=16000)[0], top_db=35)[0]
def _pilha(G, X, Y): import numpy as np; return (np.array(X), np.array(Y, dtype=int)) if Y else (np.zeros((0, G.X.shape[1])), np.zeros(0, dtype=int))        # os exemplos a mais, um por linha


def de_fora(G):
    """OS PROFESSORES DE FORA: ficam os áudios que ela, só com o gabarito de gente, reconhece como o tipo pedido. O modelo antigo de voz não entra → (os exemplos, os tipos)"""
    import numpy as np
    P, X, Y = casa.pc_escola('professores-eleven'), [], []; indice = os.path.join(P, 'indice.json')
    dela = G.pe.nova(G.pe.DOIS).fit(G.X[G.s], G.eg.Y[G.s])
    if os.path.exists(indice):
        I = {x['arquivo']: x for x in json.load(open(indice, encoding='utf-8')) if x['lingua'] == G.lg and x['modelo'] == 'eleven_v4'}
        for l in open(os.path.join(P, 'melodia_%s.jsonl' % G.lg), encoding='utf-8'):
            z = json.loads(l); a = z['arquivo']
            if a not in I or z['m'] is None: continue
            x = np.concatenate([np.array(z['m']), G.ouvido('f:' + a, lambda: _audio(os.path.join(P, a)), G.lg)]); t = G.eg.TIPOS.index(I[a]['tipo'])
            if dela.predict([x])[0] == t: X.append(x); Y.append(t)
        G.ouvido.salva()
    print('%s: %d áudios dos professores de fora ficaram' % (G.lg, len(Y)), flush=True); return X, Y


def professores(G, FX, FY):
    """OS PROFESSORES DO LIVRO, de poucos em poucos: o grupo fica só se a nota sobe na primeira parte da prova e não cai na segunda. A terceira não escolhe ninguém: se no fim ela piorou, saem todos.
    Cada grupo é ouvido uma vez só: parou no meio, segue dali → (o que fica anotado, os exemplos, os tipos)"""
    lg, nome = G.lg, 'entonacao-%s.json' % G.lg; est = prova_de_ouvido.le(nome, {}); gab = '%d-%d' % (G.n, len(FY))
    if est.get('gabarito') != gab: est = {'gabarito': gab, 'ficam': [], 'ouvidas': []}        # o material mudou: a escolha recomeça
    livro = _do_livro(lg); por = {x['pessoa']: x['falas'] for x in livro}; falas = lambda nomes: _falas(G, [f for n in nomes for f in por.get(n, ())])
    BX, BY = falas(est['ficam']); zero = _notas(G, FX, FY); base = _notas(G, FX + BX, FY + BY) if BY else zero
    novas = [x['pessoa'] for x in livro if x['pessoa'] not in set(est['ouvidas'])]; print('%s: %d professores do livro por ouvir (já ouvidos %d, ficaram %d) · hoje %s' % (lg, len(novas), len(est['ouvidas']), len(est['ficam']), base), flush=True)
    for k in range(0, len(novas), LEVA):
        L = novas[k:k + LEVA]; V, T = falas(L); n = _notas(G, FX + BX + V, FY + BY + T) if T else base
        if n[0] > base[0] and n[1] >= base[1]: est['ficam'] += L; BX, BY, base = BX + V, BY + T, n
        est['ouvidas'] += L; G.ouvido.salva(); prova_de_ouvido.guarda(nome, est); print('   leva %d: %s %s' % (k // LEVA + 1, n, 'FICA' if L[0] in est['ficam'] else 'não ajudou'), flush=True)
    if BY and base[2] < zero[2]: print('   na reserva os do livro pioraram (%d → %d): nenhum fica' % (zero[2], base[2]), flush=True); est['ficam'], BX, BY = [], [], []
    return est, BX, BY


def _do_livro(lg):
    """os professores do livro, do melhor ao pior, e que não estão na prova → [{pessoa, falas: [(o áudio, o tipo, a melodia)]}]: cada um com o tipo dele e a própria afirmação"""
    import numpy as np, runpy; antes = sys.argv; sys.argv = ['bons_professores.py', '0'] + ['--pt'] * (lg == 'pt')
    try: B = runpy.run_path(os.path.join(ESTUDOS, 'bons_professores.py'))
    finally: sys.argv = antes
    M = {x['id'][3:]: x['m'] for x in B['D'] if x['cv'] and x['m'] is not None}; prefixo = 'cv:' if lg == 'es' else 'cvpt:'; a_fala = lambda c, t: B['P'][c][t][0][0]
    R = [(n, {'pessoa': '%d-%s' % (tipo, c[:16]), 'falas': [(a_fala(c, t), t, np.array(M[a_fala(c, t)])) for t in (tipo, 0)]}) for tipo, notas in B['NOTAS'].items() for c, n in notas.items() if n >= 0.5]
    return [x for _, x in sorted(R, key=lambda y: -y[0]) if not any(prefixo + f[0] in B['ja'] for f in x['falas'])]


def _falas(G, F):
    import numpy as np
    X, Y = [], []
    for a, t, m in F:
        try: X.append(np.concatenate([m, G.ouvido('l:' + a, lambda: _audio(casa.pc_escola('entonacao', G.lg, 'clips', a)), G.lg)])); Y.append(t)
        except Exception as e: print('   (não ouvi %s: %s)' % (a, str(e)[:80]), flush=True)
    return X, Y


def _notas(G, X, Y):
    """a prova rápida, em dez fatias: serve só para comparar um grupo com o de antes → os acertos em cada uma das três partes"""
    import numpy as np
    eg, r, grupos = G.eg, [0] * PARTES, sorted(set(G.eg.Q[G.s])); parte = np.array([zlib.crc32(str(g).encode()) % PARTES for g in eg.Q])
    for k in range(10):
        te = G.s & np.isin(eg.Q, list(set(grupos[k::10]))); tr = G.s & ~te; EX, EY = _pilha(G, X, Y)
        ok = G.pe.nova(G.pe.DOIS).fit(np.vstack([G.X[tr], EX]), np.concatenate([eg.Y[tr], EY])).predict(G.X[te]) == eg.Y[te]
        for p in range(PARTES): r[p] += int(ok[parte[te] == p].sum())
    return r


def prova(G, EX, EY):
    """A PROVA INTEIRA: cada frase sai do estudo, com os outros jeitos dela, e ela responde sem a ter ouvido → (quantas acertou, de quantas, a certeza que basta, quantas responde com ela)"""
    eg, lg = G.eg, G.lg; texto = lambda i: '“%s”' % re.sub(r'\s+', ' ', eg.D[i].split(' · "')[-1].rstrip('"'))
    with prova_de_ouvido.prova('entonacao', 1 if lg == 'pt' else 2, 'Entonação em ' + LINGUAS[lg], 'Escutei um pedaço de fala, sem ver a pontuação. Soou como o quê?', G.n) as na_tela:
        class Cada(list):        # cada resposta vai à tela na hora em que ela a dá
            def append(s, x): i, k, _ = x; list.append(s, x); na_tela.pergunta(texto(i)); na_tela.resposta(texto(i), {'soou': SOOU[eg.Y[i]]}, {'soou': SOOU[k]}, {'soou': bool(k == eg.Y[i])})
        cada = Cada(); certas, de, trio, trios = G.pe.prova(eg, lg, G.X, EX, EY, C=G.pe.DOIS, cada=cada); print('%s: %d de %d · a mesma frase de 2 ou 3 jeitos: %d de %d' % (lg, certas, de, trio, trios), flush=True)
        corte, responde = certeza([(float(p.max()), k == eg.Y[i]) for i, k, p in cada])
        for q, (_, _, p) in zip(na_tela.L, cada): q['resposta']['duvida'] = '' if p.max() >= (corte or 1.01) else 'não tenho certeza'
    return certas, de, corte, responde


def certeza(respostas):
    """[(a certeza que ela tinha, acertou?)] → (a menor certeza com que acerta 99 de 100, ou None: nenhuma basta; quantas responde com ela)"""
    corte, certas, responde = None, 0, 0
    for j, (p, c) in enumerate(sorted(respostas, reverse=True), 1):
        certas += c
        if certas / j >= CERTEZA: corte, responde = p, j
    return corte, responde


def caiu(est, certas): return est.get('nota') is not None and certas < est['nota']        # est = o que ficou anotado da última vez que ela aprendeu


def guarda(G, EX, EY, corte, vale):
    """o ouvido da entonação, treinado com tudo: é o que o estúdio abre"""
    import numpy as np
    pickle.dump({'ouvido': G.pe.nova(G.pe.DOIS).fit(np.vstack([G.X[G.s], EX]), np.concatenate([G.eg.Y[G.s], EY])), 'corte': corte, 'ativo': bool(vale), 'tipos': list(G.eg.TIPOS)}, open(prova_de_ouvido.daqui('entonacao-%s.pkl' % G.lg), 'wb'))
