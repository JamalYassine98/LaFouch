# A VOZ E O OUVIDO SÃO MATÉRIAS DA ESCOLA (dono 24/12/2026 21:42: "é só colocar ele como parte da escola"). A escola da voz já se aperfeiçoava sozinha —
# estuda gente de verdade, escolhe os professores, faz a prova em quem nunca ouviu —, mas só quando alguém pedia, e a nota não ia ao boletim. Aqui
# não há ouvido, prova nem professor novo: este programa chama os que existem, na ordem, e guarda o que ela aprendeu. Quem o liga é o ciclo
# (cerebro/ciclo._estuda_voz: um dia novo ou material novo), pelo pedido 'estuda' de sempre, com a placa, a pausa e a Central de sempre.
#   ENTONAÇÃO (pt e es): ouve um pedaço de fala e diz se soou afirmação, pergunta ou exclamação.
#     1 · os DOIS ouvidos (08/12: a melodia + o Whisper) no gabarito de gente (estudos/estuda_gabarito);
#     2 · os PROFESSORES DE FORA (10/12: só os áudios que ela mesma reconhece como o tipo pedido);
#     3 · os PROFESSORES DO LIVRO, de LEVA em LEVA (bons_professores: os que o professor aprovaria): a leva fica só se a nota sobe numa parte da prova
#         e não cai noutra. Muitos de uma vez pioravam (10/12); de poucos em poucos, ela escolhe. Cada leva é ouvida uma vez só: parar e voltar segue dali;
#     4 · A PROVA INTEIRA, ao vivo no caderno → o boletim. A TRAVA: só troca o que ela sabia se a nota não cair, e a parte da prova que não
#         escolheu ninguém (RESERVA) também não.
#     5 · O PONTO DE DÚVIDA: a certeza a partir da qual ela acerta 99% (a trava T1). Só com ele a entonação vale no estúdio (intelecto/voz/aprendido.soou).
#   OUVIR GENTE: pessoas que ela nunca ouviu, das duas línguas, sem ninguém dizer a língua: o Ouvido de verdade (cerebro/ouvido/sons) diz a língua e as
#     palavras. O que ela ouviu × o que a pessoa disse vira a aula "ouvido" do Intelecto (escola/treina.materiais), agora com gente e não só com robô.
#   python3 estuda_voz.py [--marca <a do ciclo>] [entonacao] [ouvir]        (sem nome: as duas)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, time, zlib, random, re, contextlib

ESTUDOS = casa.escola('voz', 'estudos'); LINGUAS = {'pt': 'português', 'es': 'espanhol'}
SOOU = ('uma afirmação', 'uma pergunta', 'uma exclamação')   # os três do gabarito (TIPOS), em palavras
LEVA, PARTES = 8, 3   # pessoas do livro por leva · a prova em três partes: 0 escolhe, 1 confirma, 2 é a RESERVA
CERTEZA, RESPONDE = 0.99, 0.2   # T1: acerta 99% do que responde, e responde pelo menos 1 em cada 5
GENTE = 30   # pessoas por língua, em cada prova de ouvir


def _daqui(*p): d = casa.pc_escola('materia', materia='voz'); os.makedirs(d, exist_ok=True); return os.path.join(d, *p)


def _le(nome, padrao):
    try: return json.load(open(_daqui(nome), encoding='utf-8'))
    except (OSError, ValueError): return padrao


def _guarda(nome, v):
    a = _daqui(nome); json.dump(v, open(a + '.novo', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(a + '.novo', a)


def material():
    """a marca do que há para estudar: o gabarito, o lote dos professores de fora e os livros. Só tamanhos: vale igual no Ubuntu e no Windows."""
    t = lambda p: os.path.getsize(p) if os.path.exists(p) else 0
    return '-'.join(str(t(p)) for p in (casa.escola('voz', 'gabarito_entonacao.json'), casa.pc_escola('professores-eleven', 'indice.json'), casa.pc_escola('melodia_lugar_es.jsonl'), casa.pc_escola('melodia_lugar_pt.jsonl')))


@contextlib.contextmanager
def _prova(materia, n, nome, pedido, total):
    """A PROVA, CONTADA NA HORA EM QUE ELA ESCUTA (dono 24/12 23:10: ela reage "a cada resposta" — até ali as respostas só chegavam à tela no fim, todas de uma
    vez): pergunta(a frase) antes de ela ouvir · resposta(a frase, o certo, o que ela disse, {campo: certo?}) depois. A vez é dela do começo ao fim (uma prova
    de cada vez: a folha espera). No fim fica guardada com as outras: o boletim e o caderno leem dali (aula_ao_vivo)."""
    sys.path.insert(0, casa.escola()); import aula_ao_vivo as V
    cartao = next(f for f in sorted(os.listdir(casa.escola('voz', 'base', materia))) if f.startswith('%02d-' % n)); aula = json.load(open(casa.escola('voz', 'base', materia, cartao), encoding='utf-8'))['aula']
    class P:
        L = []
        def pergunta(s, frase): vivo.pergunta({'frase': frase})
        def resposta(s, frase, gabarito, disse, certo, seg=None):
            q = {'frase': frase, 'gabarito': gabarito, 'resposta': disse, 'certo': certo}; s.L.append(q); vivo.resposta(q, disse, all(certo.values()), seg)
    with V.a_vez():
        vivo = V.Aula(materia, aula, total, faz='prova', mais={'nome': nome, 'aula': {'pedido': pedido}}); p = P()
        try: yield p
        finally: vivo.fim()
    d = casa.pc_escola('candidatos', 'estuda_voz', materia='voz'); os.makedirs(d, exist_ok=True); certas = sum(all(q['certo'].values()) for q in p.L)
    json.dump({'materia': materia, 'aula': aula, 'arquivo': cartao, 'nome': nome, 'pedido': pedido, 'perguntas': len(p.L), 'tudo_certo_%': round(100 * certas / max(1, len(p.L)), 1), 'linhas': p.L},
              open(os.path.join(d, 'aula-%s-%02d-%s.json' % (materia, n, time.strftime('%Y%m%d-%H%M%S'))), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%s: %d de %d' % (nome, certas, len(p.L)), flush=True)


class Ouvidos:
    """o que o Whisper ouve de cada pedaço, guardado: ninguém é ouvido duas vezes"""
    def __init__(s):
        import numpy as np, estudo_ouvidos_base as b
        s.np, s.b, s.arq = np, b, _daqui('whisper.npz'); s.g = {}
        if os.path.exists(s.arq): z = np.load(s.arq); s.g = dict(zip(z['k'].tolist(), z['v']))
    def __call__(s, chave, audio, lg):
        if chave not in s.g: s.g[chave] = s.b.whisper(audio() if callable(audio) else audio, lg)[0].astype('float16')
        return s.g[chave].astype('float32')
    def salva(s): s.np.savez(s.arq[:-4] + '-novo.npz', k=s.np.array(list(s.g)), v=s.np.array(list(s.g.values()))); os.replace(s.arq[:-4] + '-novo.npz', s.arq)


def _do_livro(lg):
    """os professores do livro, do melhor ao pior → [{pessoa, falas: [(o áudio, o tipo, a melodia, a frase)]}]: cada um com o tipo dele e a própria afirmação"""
    import runpy, numpy as np; antes = sys.argv; sys.argv = ['bons_professores.py', '0'] + ['--pt'] * (lg == 'pt')
    try: B = runpy.run_path(os.path.join(ESTUDOS, 'bons_professores.py'))
    finally: sys.argv = antes
    M = {x['id'][3:]: x['m'] for x in B['D'] if x['cv'] and x['m'] is not None}; R = []
    for tipo, nota in B['NOTAS'].items():
        for c, n in nota.items():
            if n >= 0.5: R.append((n, {'pessoa': '%d-%s' % (tipo, c[:16]), 'falas': [(B['P'][c][t][0][0], t, np.array(M[B['P'][c][t][0][0]]), B['T'].get(B['P'][c][t][0][0], '')) for t in (tipo, 0)]}))
    prefixo = 'cv:' if lg == 'es' else 'cvpt:'
    return [x for _, x in sorted(R, key=lambda y: -y[0]) if not any(prefixo + f[0] in B['ja'] for f in x['falas'])]   # quem já está no gabarito é da prova, não do estudo


def entonacao(lg):
    import numpy as np, pickle, librosa
    sys.path.insert(0, ESTUDOS); import estuda_gabarito as eg, prova_extra as pe
    ouvido = Ouvidos(); s = eg.LG == lg; ix = np.where(s)[0]
    junta = lambda m, w: np.concatenate([m, w]); X = np.zeros((len(eg.X), eg.X.shape[1] + 1536))
    for i in ix: X[i] = junta(eg.X[i], ouvido('g:%s:%s' % (eg.D[i], zlib.crc32(eg.A[i].tobytes())), eg.A[i], lg))
    ouvido.salva(); print('%s: os dois ouvidos em %d pedaços do gabarito' % (lg, len(ix)), flush=True)
    dela = pe.nova(pe.DOIS).fit(X[s], eg.Y[s])   # só com o gabarito de gente: é este ouvido que escolhe
    # 2 · os professores de fora: a melodia deles já está medida (10/12); ficam os que soam, para ela, como o tipo pedido
    P = casa.pc_escola('professores-eleven'); FX, FY = [], []
    if os.path.exists(os.path.join(P, 'indice.json')):
        I = {x['arquivo']: x for x in json.load(open(os.path.join(P, 'indice.json'), encoding='utf-8')) if x['lingua'] == lg and x['modelo'] == 'eleven_v4'}   # o modelo antigo atrapalhava (10/12)
        for l in open(os.path.join(P, 'melodia_%s.jsonl' % lg), encoding='utf-8'):
            z = json.loads(l)
            if z['arquivo'] not in I or z['m'] is None: continue
            x = junta(np.array(z['m']), ouvido('f:' + z['arquivo'], lambda: librosa.effects.trim(librosa.load(os.path.join(P, z['arquivo']), sr=16000)[0], top_db=35)[0], lg)); t = eg.TIPOS.index(I[z['arquivo']]['tipo'])
            if dela.predict([x])[0] == t: FX.append(x); FY.append(t)
        ouvido.salva()
    print('%s: %d áudios dos professores de fora ficaram' % (lg, len(FY)), flush=True)
    # 3 · os professores do livro, de poucos em poucos
    parte = np.array([zlib.crc32(str(g).encode()) % PARTES for g in eg.Q]); est = _le('entonacao-%s.json' % lg, {}); gab = '%d-%d' % (len(ix), len(FY))
    if est.get('gabarito') != gab: est = {'gabarito': gab, 'ficam': [], 'ouvidas': []}   # o material de base mudou: a escolha recomeça
    def notas(EX, EY, fatias=10):   # rápida, em fatias de grupos: serve só para comparar uma leva com a de antes
        r = [0] * PARTES; G = sorted(set(eg.Q[s]))
        for k in range(fatias):
            fora = set(G[k::fatias]); te = s & np.isin(eg.Q, list(fora)); tr = s & ~te
            c = pe.nova(pe.DOIS).fit(np.vstack([X[tr]] + ([np.array(EX)] if EX else [])), np.concatenate([eg.Y[tr], np.array(EY, dtype=int)])); ok = c.predict(X[te]) == eg.Y[te]
            for p in range(PARTES): r[p] += int(ok[parte[te] == p].sum())
        return r
    livro = _do_livro(lg); por = {x['pessoa']: x for x in livro}; pasta = casa.pc_escola('entonacao', lg, 'clips')
    def falas(nomes):
        V, T = [], []
        for n in nomes:
            for a, t, m, _ in (por[n]['falas'] if n in por else []):
                try: V.append(junta(m, ouvido('l:' + a, lambda: librosa.effects.trim(librosa.load(os.path.join(pasta, a), sr=16000)[0], top_db=35)[0], lg))); T.append(t)
                except Exception as e: print('   (não ouvi %s: %s)' % (a, str(e)[:80]), flush=True)
        return V, T
    BX, BY = falas(est['ficam']); base = zero = notas(FX, FY)
    if BY: base = notas(FX + BX, FY + BY)
    novas = [x['pessoa'] for x in livro if x['pessoa'] not in set(est['ouvidas'])]; print('%s: %d professores do livro por ouvir (já ouvidos %d, ficaram %d) · hoje %s' % (lg, len(novas), len(est['ouvidas']), len(est['ficam']), base), flush=True)
    for k in range(0, len(novas), LEVA):
        L = novas[k:k + LEVA]; V, T = falas(L); n = notas(FX + BX + V, FY + BY + T) if T else base
        if n[0] > base[0] and n[1] >= base[1]: est['ficam'] += L; BX, BY, base = BX + V, BY + T, n
        est['ouvidas'] += L; ouvido.salva(); _guarda('entonacao-%s.json' % lg, est)
        print('   leva %d: %s %s' % (k // LEVA + 1, n, 'FICA' if L[0] in est['ficam'] else 'não ajudou'), flush=True)
    if BY and base[2] < zero[2]: print('   na reserva os do livro pioraram (%d → %d): nenhum fica' % (zero[2], base[2]), flush=True); est['ficam'], BX, BY = [], [], []
    # 4 · a prova inteira: cada frase sai do estudo e ela responde sem a ter ouvido
    EX, EY = (np.array(FX + BX), np.array(FY + BY, dtype=int)) if FY or BY else (np.zeros((0, X.shape[1])), np.zeros(0, dtype=int))
    texto = lambda i: '“%s”' % re.sub(r'\s+', ' ', eg.D[i].split(' · "')[-1].rstrip('"'))
    with _prova('entonacao', 1 if lg == 'pt' else 2, 'Entonação em ' + LINGUAS[lg], 'Escutei um pedaço de fala, sem ver a pontuação. Soou como o quê?', len(ix)) as na_tela:
        class Cada(list):
            def append(s, x): i, k, _ = x; list.append(s, x); na_tela.pergunta(texto(i)); na_tela.resposta(texto(i), {'soou': SOOU[eg.Y[i]]}, {'soou': SOOU[k]}, {'soou': bool(k == eg.Y[i])})
        cada = Cada(); ok, n, trio, trios = pe.prova(eg, lg, X, EX, EY, C=pe.DOIS, cada=cada); print('%s: %d de %d · a mesma frase de 2 ou 3 jeitos: %d de %d' % (lg, ok, n, trio, trios), flush=True)
        # 5 · o ponto de dúvida
        O = sorted(((float(p.max()), k == eg.Y[i]) for i, k, p in cada), reverse=True); corte, certas, responde = None, 0, 0
        for j, (p, c) in enumerate(O, 1):
            certas += c
            if certas / j >= CERTEZA: corte, responde = p, j
        for q, (_, _, p) in zip(na_tela.L, cada): q['resposta']['duvida'] = '' if p.max() >= (corte or 1.01) else 'não tenho certeza'
    ativo = responde >= RESPONDE * len(O); print('%s: com certeza ≥ %.2f ela responde %d de %d e acerta 99%% → %s' % (lg, corte or 1, responde, len(O), 'vale no estúdio' if ativo else 'ainda não vale no estúdio'), flush=True)
    if est.get('nota') is None or ok >= est['nota']:   # a trava: não cai
        pickle.dump({'ouvido': pe.nova(pe.DOIS).fit(np.vstack([X[s], EX]), np.concatenate([eg.Y[s], EY])), 'corte': corte, 'ativo': bool(ativo), 'tipos': list(eg.TIPOS)}, open(_daqui('entonacao-%s.pkl' % lg), 'wb')); est.update(nota=int(ok), de=int(n), ativo=bool(ativo), responde=responde)
    else: print('%s: a nota cairia (%d → %d): fica o que ela já sabia' % (lg, est['nota'], ok), flush=True)
    _guarda('entonacao-%s.json' % lg, est)


DE_FORA = re.compile(r'"|\b(?:the|and|of|is|are|you|your|my|with|this|that|what|who|how|why|where|love|don.?t|can.?t|i.?m|it.?s)\b', re.I)   # nome de música e de filme: vem entre aspas, ou com palavras que só o inglês tem


def _da_lingua(frase, lg):
    """a frase serve para a prova de ouvir: tem a marca da língua dela (intelecto/porta.lingua; sem marca nenhuma, nem gente saberia dizer qual é) e nada de fora
    (o acervo em espanhol pede até "Will You Be There?"; dono 25/12 00:23)"""
    from intelecto import lingua; return lingua(frase) == lg and not DE_FORA.search(frase)


def ouvir():
    import csv
    sys.path[:0] = [casa.cerebro(), casa.cerebro('voz')]; import lugares, dito, sons
    csv.field_size_limit(10 ** 8); ja = _le('ouvir.json', {'ja': []}); vistos = set(ja['ja']); pares = []; dono = random.Random(len(vistos))
    F = {}   # as pessoas de cada língua, na ordem sorteada
    for lg in LINGUAS:
        P = {}
        for r in csv.reader(open(casa.pc_escola('entonacao', lg + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if len(r) > 3 and 3 <= len(r[2].split()) <= 9 and str(r[3]).isdigit() and int(r[3]) >= 2 and r[1] not in vistos and _da_lingua(r[2], lg): P.setdefault(r[0], []).append(r)   # frase curta, só da língua, que duas pessoas conferiram
        G = sorted(P); dono.shuffle(G); F[lg] = [r for r in (dono.choice(P[g]) for g in G[:GENTE * 3]) if os.path.exists(casa.pc_escola('entonacao', lg, 'clips', r[1]))][:GENTE]
    fila = [(lg, r) for lg in F for r in F[lg]]; dono.shuffle(fila)   # as duas línguas misturadas: ela não sabe qual vem
    with _prova('ouvir', 1, 'Entender gente', 'Escutei uma pessoa que eu nunca tinha ouvido. Que língua é, e o que ela disse?', len(fila)) as na_tela:
        for lg, r in fila:
            wav = casa.pc_escola('entonacao', lg, 'clips', r[1]); frase = 'Uma pessoa falou %d palavras' % len(r[2].split()); na_tela.pergunta(frase); t0 = time.time()
            try: soou = sons.lingua_ouvida(wav); _, disse, _ = sons.ouvir(wav, soou)
            except Exception as e: print('   (não ouvi %s: %s)' % (r[1], str(e)[:80]), flush=True); continue
            nota = dito.texto_ok(r[2], disse); ja['ja'].append(r[1]); pares.append({'lingua': lg, 'escrito': r[2], 'ouvido': disse, 'nota': round(nota, 2), 'de': 'gente'}); certo = {'lingua': soou == lg, 'palavras': nota >= dito.NOTA_TEXTO}
            na_tela.resposta(frase, {'lingua': LINGUAS[lg], 'palavras': r[2]}, {'lingua': LINGUAS[soou], 'palavras': disse}, certo, time.time() - t0)
            print('%s %.2f [%s→%s] %s → %s' % ('CERTO ' if all(certo.values()) else 'ERRADO', nota, lg, soou, r[2][:70], disse[:70]), flush=True)
    with open(casa.pc_escola('ouvido.jsonl', materia='intelecto'), 'a', encoding='utf-8') as o: o.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in pares)
    _guarda('ouvir.json', ja)


def tem_novo():
    """o que há para estudar hoje. A entonação só quando o material mudou ou parou no meio; gente nova para ouvir há todo dia."""
    return (['entonacao'] if _le('feita.json', {}).get('material') != material() else []) + ['ouvir']


if __name__ == '__main__':
    a = sys.argv[1:]; marca = a[a.index('--marca') + 1] if '--marca' in a else None; faz = [x for x in a if x in ('entonacao', 'ouvir')] or ['entonacao', 'ouvir']; f = _le('feita.json', {})
    if 'ouvir' in faz: ouvir()
    if 'entonacao' in faz: m = material(); [entonacao(lg) for lg in LINGUAS]; f['material'] = m
    _guarda('feita.json', dict(f, **({'marca': marca} if marca else {}), em=time.strftime('%Y-%m-%d %H:%M:%S')))
