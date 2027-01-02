"""O ÍNDICE DO SENTIDO: de cada ficha da memória, o sentido dela e a estante onde mora; de cada aula, o sentido de cada página e de cada linha. Mora ao lado do leitor, no cérebro do PC.
    ficha_a_ficha (a memória) → gavetas (lidas pelo leitor) → grava          refaz: só lê de novo o que mudou (cerebro/ciclo)
    aulas (a explicação de cada aula, em páginas) → refaz_aulas                      notas: a nota de cada ficha para uma frase"""
import glob, json, os, re, zlib
import casa
import leitor


# ---------- a memória, ficha a ficha
def ficha_a_ficha(lingua=None):
    """cada ficha como a escola a lê → [{ficha (a chave), oficio, para, lingua, categoria, grupo, situacao, assunto (em palavras), dito (o nome em palavras), jeitos, respostas (as que valem), da_escola}].
    lingua = só as desta língua e as sem língua (as que o dono ensinou); None = todas"""
    import cadernos, fichas, intelecto
    R = {}
    for l in cadernos.le('licoes.jsonl'):
        if l.get('resposta') and l.get('assunto') and l.get('estado') in ('aprovada', 'provada', 'colhida'): R.setdefault(intelecto.chave(l['assunto']), []).append(l['resposta'])
    S = []
    for f in fichas.todas():
        if lingua and f.get('lingua') not in (None, lingua): continue
        dito = str(f.get('situacao') or f['assunto']).replace('-', ' ')
        S.append({'ficha': f['assunto'], 'oficio': f.get('oficio') or casa.TODOS, 'para': f.get('para') or '', 'lingua': f.get('lingua'), 'categoria': f.get('categoria'), 'grupo': f.get('grupo'),
                  'situacao': f.get('situacao'), 'assunto': f.get('em_palavras') or dito, 'dito': dito, 'jeitos': [n for n in f.get('nomes') or [] if n.strip()],
                  'respostas': R.get(intelecto.chave(f['assunto']), []), 'da_escola': fichas.na_escola(f)})
    return S


def _da_lingua(lingua):
    """as fichas de uma língua como o leitor as lê → {o assunto (a chave da memória): (o registro, os jeitos de dizer)}"""
    return {x['ficha']: ({'oficio': x['oficio'], 'para': x['para'], 'situacao': x['dito'], 'respostas': x['respostas'][:2], 'categoria': x.get('categoria') or '', 'grupo': x.get('grupo') or ''}, x['jeitos'] or [x['dito']]) for x in ficha_a_ficha(lingua)}


# ---------- o sentido de cada uma
PESO_CENTRO = 0.7   # a nota de uma ficha = 0,7 · o centro das frases dela + 0,3 · o contexto dela


def contexto(x): return leitor.frase('%s. %s' % (x.get('assunto') or x['situacao'].replace('-', ' '), ' '.join(x['respostas'][:2])))   # o que explica a ficha: a descrição e as respostas


def notas(V, q, robo, quem):
    """a nota de cada ficha para uma frase lida (q): só as DE QUEM vai responder (as dele e as de todos) e PARA QUEM fala (casa.ve: cada um só recebe o que foi escrito para ele ou para todos; '' = do dono)"""
    import numpy as np
    s = PESO_CENTRO * (V['centro'] @ q) + (1 - PESO_CENTRO) * (V['contexto'] @ q)
    if robo != casa.TODOS: s = np.where(np.isin(V['oficio'], casa.donos(robo)), s, -9)
    return np.where(np.isin(V['para'], [p for p in casa.ve(quem) if p is not None]), s, -9)


def gavetas(modelo, tr):
    """tr {a ficha: (o registro, os jeitos)} → {'nomes', 'oficio', 'para', 'centro' (o meio das frases dela), 'contexto'}"""
    import numpy as np
    nomes = list(tr); ix = {g: i for i, g in enumerate(nomes)}; F, dono = [], []
    for g in nomes:
        for j in tr[g][1]: F.append(leitor.frase(j)); dono.append(ix[g])
    eF = leitor.sentido(modelo, F); cen = np.zeros((len(nomes), eF.shape[1]), dtype=np.float32); np.add.at(cen, np.array(dono), eF)
    cen /= np.linalg.norm(cen, axis=1, keepdims=True) + 1e-9
    return {'nomes': np.array(nomes), 'oficio': np.array([tr[g][0]['oficio'] for g in nomes]), 'para': np.array([tr[g][0].get('para') or '' for g in nomes]),
            'centro': cen, 'contexto': leitor.sentido(modelo, [contexto(tr[g][0]) for g in nomes])}


def todas(modelo, antes=None):
    """{língua: as gavetas}, com a estante de cada ficha e a 'marca' do que foi lido. antes = o índice que já existe, do MESMO leitor: só a ficha nova ou mudada é lida de novo"""
    import numpy as np
    import fichas
    G = {}
    for lg in sorted(fichas.LINGUAS):
        tr = _da_lingua(lg); nomes = list(tr); mk = np.array([zlib.crc32(json.dumps([tr[g][1], contexto(tr[g][0])], ensure_ascii=False).encode()) for g in nomes], dtype=np.int64)
        V = (antes or {}).get(lg); V = V if V is not None and 'marca' in V else None
        pos = {str(n): i for i, n in enumerate(V['nomes'])} if V else {}
        muda = [g for g, k in zip(nomes, mk) if g not in pos or int(V['marca'][pos[g]]) != int(k)]
        N = gavetas(modelo, {g: tr[g] for g in muda}) if muda else None; novo = {g: i for i, g in enumerate(muda)}
        lin = lambda campo: np.stack([np.asarray(N[campo][novo[g]] if g in novo else V[campo][pos[g]], dtype=np.float32) for g in nomes]) if nomes else np.zeros((0, 1), dtype=np.float32)
        G[lg] = {'nomes': np.array(nomes), **{c: np.array([tr[g][0][c] for g in nomes]) for c in ('oficio', 'para', 'categoria', 'grupo')},
                 'centro': lin('centro'), 'contexto': lin('contexto'), 'marca': mk, 'mudaram': len(muda)}
    return G


def grava(onde, G):
    """gavetas-<língua>.npz (em meia precisão); cada arquivo troca o anterior de uma vez: quem lê nunca pega um pela metade"""
    import numpy as np
    for lg, V in G.items():
        f = os.path.join(onde, 'gavetas-%s.npz' % lg); t = f + '.novo.npz'
        np.savez(t, nomes=V['nomes'], oficio=V['oficio'], para=V['para'], categoria=V['categoria'], grupo=V['grupo'], marca=V['marca'],
                 centro=V['centro'].astype(np.float16), contexto=np.asarray(V['contexto']).astype(np.float16))
        os.replace(t, f)


def refaz(onde=None, log=print, ligado=None):
    """A MEMÓRIA MUDOU, e o leitor é o mesmo: só o que mudou é lido de novo; nada mudou, nada grava. ligado = a bibliotecária já ligada (usa o leitor dela) → {língua: (quantas fichas, quantas lidas de novo)}"""
    import numpy as np
    onde = onde or leitor.pasta(); antes = {}
    for f in glob.glob(os.path.join(onde, 'gavetas-*.npz')):
        with np.load(f) as z: antes[os.path.basename(f)[len('gavetas-'):-len('.npz')]] = {k: z[k] for k in z.files}   # fechado: o arquivo aberto não deixa trocar (Windows)
    m = ligado['m'] if ligado else leitor.carrega(onde)[1]
    G = todas(m, antes); R = {lg: (len(V['nomes']), V['mudaram']) for lg, V in G.items()}
    if any(V['mudaram'] or len(V['nomes']) != len((antes.get(lg) or {}).get('nomes', ())) or list(V['grupo']) != [str(g) for g in (antes.get(lg) or {}).get('grupo', ())] for lg, V in G.items()): grava(onde, G)
    log('o índice da bibliotecária em %s (fichas, lidas de novo): %s' % (onde, R)); refaz_aulas(m, onde, log); return R


# ---------- as aulas: a explicação de cada uma, lida da escola na hora, sem cópia
TITULO = re.compile(r'^[=\s]*[A-ZÀ-Ý¿¡"“][^a-zà-ÿ\n]{4,}')
DA_PROVA = re.compile(r'^[=\s]*(?:AINDA MAIS CASOS|MAIS (?:CASOS|UM GRUPO)|M[ÁA]S CASOS|CASOS? (?:RESOLVIDOS?|DIF[ÍI]CEIS)|TREINO|ENTRENAMIENTO|SEM ARTIGO|SIN ART[ÍI]CULO|A ORDEM D[EA]|ORDEM PARA|M[ÉE]TODO|C[OÓ]MO (?:RESPONDER|ESCOLHER|DECIDIR)|REGRAS DE OURO|EXEMPLOS|FONTE)', re.I)
DE_MARCAR = re.compile(r'\b(?:risque|risca|a certa|op[çc](?:ão|ões)|alternativas?|a que sobr(?:a|ou)|não escolha pel|responda (?:só|uma)|escreva em "|nesta aula|nas provas|en esta lección|formulário|fonte da aula)\b', re.I)
PAGINA = 1200   # quanto cabe numa página: ela leva à conversa a que ajuda, e não a aula inteira


def aulas():
    """→ [(o título da aula, uma página)]: o conceito, os exemplos e o que confunde; sem os casos resolvidos e sem como marcar a resposta. Só as de ASSUNTO: o livro de pensar já está aberto na frente dela
    (materias: o cartão de cada matéria diz qual é), e procurado voltava como lembrança, com as aulas velhas junto"""
    import materias; P = []
    for f in sorted(glob.glob(casa.escola('intelecto', 'base', '*', '*.json'))):
        if materias.cartao(os.path.basename(os.path.dirname(f)))['de_pensar']: continue
        a = json.load(open(f, encoding='utf-8')); fora, folha = False, []
        for l in filter(None, map(str.strip, a['livro'].splitlines())):
            if TITULO.match(l): fora = bool(DA_PROVA.match(l))
            if fora or DE_MARCAR.search(l): continue
            if folha and sum(map(len, folha)) + len(l) > PAGINA:
                cab = [folha.pop()] if len(folha) > 1 and len(folha[-1]) < 60 and TITULO.match(folha[-1]) else []   # o título não fica sozinho no pé da página
                P.append((a['aula'], '\n'.join(folha))); folha = cab
            folha.append(l)
        if folha: P.append((a['aula'], '\n'.join(folha)))
    return P


def refaz_aulas(m, onde, log=print):
    """paginas.npz: o sentido de cada página e o de cada LINHA dela (o conceito mora numa linha, e a página inteira o esconde); só a página nova ou mudada é lida de novo; nada mudou, nada grava"""
    import numpy as np
    f = os.path.join(onde, 'paginas.npz'); P = aulas(); mk = [zlib.crc32(json.dumps(x, ensure_ascii=False).encode()) for x in P]; tem = {}
    if os.path.isfile(f):
        with np.load(f) as z: ja, de, S, W = [int(x) for x in z['marca']], z['de'], z['sentido'], z['linha']
        if ja == mk: return 0
        tem = {k: (S[i], W[de == i]) for i, k in enumerate(ja)}
    novas = [i for i, k in enumerate(mk) if k not in tem]; linhas = {i: [l for l in P[i][1].splitlines() if len(l) > 25] or [P[i][1]] for i in novas}
    if novas:
        S, W, n = leitor.le(m, ['%s. %s' % P[i] for i in novas]), leitor.le(m, [l for i in novas for l in linhas[i]]), 0
        for v, i in zip(S, novas): tem[mk[i]] = (v, W[n:n + len(linhas[i])]); n += len(linhas[i])
    np.savez(f + '.novo.npz', marca=np.array(mk, dtype=np.int64), aula=np.array([a for a, _ in P]), texto=np.array([x for _, x in P]), sentido=np.stack([tem[k][0] for k in mk]).astype(np.float16),
             linha=np.concatenate([tem[k][1] for k in mk]).astype(np.float16), de=np.repeat(np.arange(len(mk)), [len(tem[k][1]) for k in mk])); os.replace(f + '.novo.npz', f)
    log('o índice das aulas: %d páginas, %d lidas de novo' % (len(P), len(novas))); return len(novas)
