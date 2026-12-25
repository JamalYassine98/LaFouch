# COMO SE DESENHA UM FLUXOGRAMA DA STELLA (25/12): um jeito só para todos, o do circuito. O conteúdo mora em quadros.py; aqui, o lugar de cada peça, as linhas
# (rotas.mjs), os textos e a conferência que não deixa sair ponta solta. Um quadro = {'titulo', 'diz': [linhas], 'pecas', 'ligacoes', 'regioes', 'linhas'}.
#   a peça = id: (coluna, linha, cor, título, o que faz, a caixa que o toque abre, mais) — mais: falta (tracejada) · comeco / fim (não é ponta solta: é a borda de
#   verdade) · ate (vai até esta coluna) · losango (uma decisão) · onde (o lugar no código, que aparece com o cursor em cima)
#   a ligação = (de, para, o que passa, 'feito' | 'afazer') · a região = (nome, da coluna, à coluna, da linha, à linha) · linhas = os nomes, de cima para baixo
import hashlib, html, json, os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
OURO, CIANO, ROXO, ROSA, VERDE, CINZA, VERMELHO = '#d4a843', '#3fd0e6', '#c76bff', '#f0a5c0', '#5fdc7a', '#8fa0b6', '#ff7a6b'
SETA = {OURO: 'ag', CIANO: 'ac', ROXO: 'am', ROSA: 'ap', VERDE: 'av', CINZA: 'ax', VERMELHO: 'ar'}
esc = html.escape
larg = lambda t, f: len(t) * f * .56
claro = lambda c: '#' + ''.join('%02x' % round(int(c[i:i + 2], 16) * .5 + 255 * .5) for i in (1, 3, 5))   # o texto da linha tem a cor dela, mais clara
L0, FAIXA = 60, 68   # a margem da esquerda · a faixa do nome dentro da moldura de uma região
coluna = lambda q, c: q.get('esquerda', L0) + c * q.get('passo', 330) + sum(v for k, v in q.get('ruas', {}).items() if c >= k)   # onde a coluna c começa · ruas = {coluna: o espaço a mais antes dela, para as linhas passarem}


def lugares(q):
    """cada peça no lugar dela → (as caixas, a altura de cada linha, a largura e a altura do quadro). A linha tem a altura da peça mais alta, e as outras ficam no meio dela"""
    P, col = q['pecas'], q.get('col', 240); M = lambda p: p[6]
    alt = lambda p: M(p).get('h') or (104 if M(p).get('losango') else 58 + 16 * (max(1, len(p[4])) - 1)); comeca = {r[3] for r in q.get('regioes', ())}; Y, y = {}, 150 + 22 * max(0, len(q.get('diz', ())) - 1)
    for i, l in enumerate(q['linhas']):
        nome, vao = l if isinstance(l, tuple) else (l, q.get('vao', 76)); h = max([alt(p) for p in P.values() if p[1] == nome] or [0])
        y += (0 if i == 0 else vao) + (FAIXA if nome in comeca else 0); Y[nome] = (y, h); y += h
    C = []
    for k, p in P.items():
        c, l, cor, t, L, abre, m = p; w = coluna(q, m['ate']) - coluna(q, c) + col if m.get('ate') else m.get('w', col); h = alt(p); x = coluna(q, c) + (0 if m.get('ate') else (col - w) / 2)
        C.append(dict(id=k, x=x, y=Y[l][0] + (Y[l][1] - h) / 2, w=w, h=h, cor=cor, t=t, linhas=L, abre=abre, falta=bool(m.get('falta')), losango=bool(m.get('losango')), lados=m.get('lados', 'NSLO'), onde=m.get('onde', '')))
    return C, Y, coluna(q, max(p[6].get('ate') or p[0] for p in P.values())) + col + q.get('margem', 130), y + 80


def molduras(q, Y):
    """as regiões → [(o nome, x, y, largura, altura da moldura, o retângulo do nome)]"""
    col = q.get('col', 240); x = lambda c: coluna(q, c)
    return [(t, x(c1) - 34, Y[l1][0] - FAIXA, x(c2) + col - x(c1) + 68, Y[l2][0] + Y[l2][1] + 24 - Y[l1][0] + FAIXA, (x(c1) - 18, Y[l1][0] - 58, len(t) * 13.4 + 16, 30)) for t, c1, c2, l1, l2 in q.get('regioes', ())]


def confere(nome, q, dentro):
    """SEM PONTA SOLTA: toda peça tem de onde vem e para onde vai (o começo e o fim de verdade são marcados), cada nome existe uma vez, toda ligação leva a uma peça que existe
    e o quadro é um desenho só, sem um pedaço à parte (ilhas = pode: "o que falta" é uma área ao lado da outra)"""
    P, G = q['pecas'], q['ligacoes']; erros = [str(l[:2]) + ': peça que não existe' for l in G if l[0] not in P or l[1] not in P]
    ts = [p[3] for p in P.values()]; erros += ['nome repetido: ' + t for t in set(ts) if ts.count(t) > 1]
    pares = [l[:2] for l in G]; erros += ['ligação repetida: %s' % (p,) for p in set(pares) if pares.count(p) > 1]
    for k, p in P.items():
        if not any(l[1] == k for l in G) and not p[6].get('comeco'): erros.append(k + ': nada chega nela')
        if not any(l[0] == k for l in G) and not p[6].get('fim'): erros.append(k + ': nada sai dela')
        if p[5] and p[5] not in dentro: erros.append(k + ': abre uma caixa que não existe (%s)' % p[5])
    junto, vai = set(), [next(iter(P))]   # um desenho só: de qualquer peça se chega a todas as outras
    while vai and not erros:
        k = vai.pop(); novas = {x for l in G for x in l[:2] if k in l[:2]} - junto; junto |= novas; vai += novas
    if not erros and len(junto) < len(P) and not q.get('ilhas'): erros.append('desenho partido: %s não se liga ao resto' % sorted(set(P) - junto if len(junto) * 2 > len(P) else junto))
    assert not erros, 'O QUADRO "%s" TEM PONTA SOLTA:\n%s' % (nome, '\n'.join(erros))


def rotas(nome, q, C, nomes):
    """o caminho de cada ligação (rotas.mjs), guardado em quadros-rotas.json enquanto as peças e as ligações forem as mesmas"""
    dados = json.dumps({'caixas': [{k: c[k] for k in ('id', 'x', 'y', 'w', 'h', 'lados', 'losango')} for c in C] + [{'id': n[0], 'x': n[1][0], 'y': n[1][1], 'w': n[1][2], 'h': n[1][3], 'lados': ''} for n in nomes],
                        'ligacoes': [{'de': l[0], 'para': l[1]} for l in q['ligacoes']]})
    marca = hashlib.sha1((dados + open(os.path.join(AQUI, 'rotas.mjs'), encoding='utf-8').read()).encode()).hexdigest(); arq = os.path.join(AQUI, 'quadros-rotas.json')
    G = json.load(open(arq, encoding='utf-8')) if os.path.exists(arq) else {}
    if G.get(nome, {}).get('marca') == marca: return G[nome]['rotas']
    r = subprocess.run(['node', os.path.join(AQUI, 'rotas.mjs')], input=dados, capture_output=True, text=True)
    assert r.returncode == 0, 'as linhas não saíram (npm i libavoid-js, e LIBAVOID=<a pasta dele>):\n' + r.stderr[-800:]
    G[nome] = {'marca': marca, 'rotas': json.loads(r.stdout)}; json.dump(G, open(arq, 'w', encoding='utf-8')); return G[nome]['rotas']


def _rotulo(P, t, ocupado, fios=()):
    """onde o texto da ligação fica: no trecho mais comprido em que ele cabe sem encostar em caixa, em outro texto nem — havendo lugar — em outra linha (fios)"""
    if fios: r = _rotulo(P, t, ocupado + fios); return r or _rotulo(P, t, ocupado)
    w = larg(t, 12) + 8; S = sorted(zip(P, P[1:]), key=lambda s: -(abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))); livre = lambda r: not any(r[0] < o[2] and r[2] > o[0] and r[1] < o[3] and r[3] > o[1] for o in ocupado)
    for (x1, y1), (x2, y2) in S:
        for f in (.5, .35, .65, .2, .8, .1, .9):
            if abs(y1 - y2) < .5 and abs(x2 - x1) > w + 14:
                x = min(max(x1 + (x2 - x1) * f, min(x1, x2) + w / 2 + 6), max(x1, x2) - w / 2 - 6)
                for y, r in ((y1 - 6, (x - w / 2, y1 - 17, x + w / 2, y1 - 3)), (y1 + 14, (x - w / 2, y1 + 3, x + w / 2, y1 + 17))):   # não coube em cima: embaixo
                    if livre(r): return x, y, 'middle', r
    for (x1, y1), (x2, y2) in S:
        for f in (.5, .35, .65, .2, .8):
            if abs(x1 - x2) < .5 and abs(y2 - y1) > 22:
                y = y1 + (y2 - y1) * f
                for a_, r in (('start', (x1 + 5, y - 8, x1 + 5 + w, y + 7)), ('end', (x1 - 5 - w, y - 8, x1 - 5, y + 7))):
                    if livre(r): return (x1 + 7 if a_ == 'start' else x1 - 7), y + 4, a_, r
    return None


def desenha(nome, q, dentro):
    """o quadro inteiro → o SVG, com as cores, as caixas e as linhas do circuito"""
    confere(nome, q, dentro); C, Y, W, H = lugares(q); MO = molduras(q, Y); R = rotas(nome, q, C, [(m[0], m[5]) for m in MO]); cor = {c['id']: c['cor'] for c in C}; O, F = [], []; a = O.append
    W = max(W, max(p[0] for r in R for p in r) + 60); a('<rect width="%d" height="%d" fill="url(#grid)"/><text x="42" y="58" class="h" font-size="34" letter-spacing="4">%s</text>' % (W, H, esc(q['titulo'])))
    for i, l in enumerate(q.get('diz', ())): a('<text x="42" y="%d" class="s" font-size="17">%s</text>' % (92 + i * 26, esc(l)))
    ocupado = [(c['x'] - 3, c['y'] - 9, c['x'] + c['w'] + 3, c['y'] + c['h'] + 9) for c in C] + [(n[0], n[1], n[0] + n[2], n[1] + n[3]) for n in (m[5] for m in MO)]
    for t, x, y, w, h, n in MO:
        a('<rect x="%g" y="%g" width="%g" height="%g" rx="18" fill="rgba(255,255,255,.012)" stroke="#2a3a4c" stroke-width="1.6" stroke-dasharray="3 6"/><text x="%g" y="%g" class="reg">%s</text>' % (x, y, w, h, n[0] + 4, n[1] + 23, esc(t)))
    for (de, para, t, est), P in zip(q['ligacoes'], R):
        c = cor[de] if est == 'feito' else CINZA; d = 'M' + ' L'.join('%g %g' % tuple(p) for p in P); tr = '' if est == 'feito' else ' stroke-dasharray="7 6"'
        a('<g class="fio" data-de="%s" data-para="%s">' % (de, para) + ('<path d="%s" stroke="%s" stroke-width="8" opacity=".13"/>' % (d, c) if est == 'feito' else '') + '<path d="%s" stroke="%s" stroke-width="2.4"%s marker-end="url(#%s)"/></g>' % (d, c, tr, SETA[c]))
    trechos = [[(min(x1, x2) - 2, min(y1, y2) - 2, max(x1, x2) + 2, max(y1, y2) + 2) for (x1, y1), (x2, y2) in zip(P, P[1:])] for P in R]
    for i, ((de, para, t, est), P) in enumerate(zip(q['ligacoes'], R)):
        r = _rotulo(P, t, ocupado, [f for j, T in enumerate(trechos) if j != i for f in T]) if t else None
        if r: ocupado.append(r[3]); F.append('<text x="%.1f" y="%.1f" class="fala" data-de="%s" data-para="%s" text-anchor="%s" fill="%s">%s</text>' % (r[0], r[1], de, para, r[2], claro(cor[de] if est == 'feito' else CINZA), esc(t)))
        elif t: print('%s: sem lugar para o texto %s → %s (%s)' % (nome, de, para, t))
    for c in C:
        x, y, w, h, k = c['x'], c['y'], c['w'], c['h'], CINZA if c['falta'] else c['cor']; m = x + w / 2; tr = ' stroke-dasharray="7 6"' if c['falta'] else ''
        a('<g class="peca%s" data-peca="%s"%s>' % (' toca' if c['abre'] else '', c['id'], ' data-dentro="%s" role="button" tabindex="0" aria-label="Abrir por dentro: %s"' % (c['abre'], esc(c['t'])) if c['abre'] else ' aria-label="%s"' % esc(c['t'])))
        if c['onde']: a('<title>%s</title>' % esc(c['onde']))
        forma = ('polygon points="%s"' % ' '.join('%g,%g' % p for p in ((m - 28, y), (m + 28, y), (x + w, y + h / 2 - 17), (x + w, y + h / 2 + 17), (m + 28, y + h), (m - 28, y + h), (x, y + h / 2 + 17), (x, y + h / 2 - 17))) if c['losango'] else 'rect x="%g" y="%g" width="%g" height="%g" rx="10"' % (x, y, w, h))
        if not c['falta']: a('<%s fill="none" stroke="%s" stroke-width="9" opacity=".14"/>' % (forma, k))
        topo = y + h / 2 - 8 * len(c['linhas']) + 5 if c['losango'] else y + 25
        a('<%s class="cx" fill="url(#chip)" stroke="%s" stroke-width="2"%s/><text x="%g" y="%g" class="h" font-size="15" text-anchor="middle">%s</text>' % (forma, k, tr, m, topo, esc(c['t'])))
        for i, l in enumerate(c['linhas']): a('<text x="%g" y="%g" class="s" font-size="12.5" text-anchor="middle">%s</text>' % (m, topo + (18 if c['losango'] else 20) + i * 16, esc(l)))
        a('</g>')
    return '<svg class="quadro" viewBox="0 0 %d %d" width="%d" height="%d" xmlns="http://www.w3.org/2000/svg"><g fill="none">%s</g></svg>' % (W, H, W, H, ''.join(O) + ''.join(F))
