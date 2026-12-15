# ARGUS · o comparador (Parte 2): o app × o RETRATO aprovado, peça por peça, pelo que APARECE na tela (não pelo nome do código).
# Medida exata, escrita só aqui (um lugar só): posição e tamanho ±1 px; cor, fundo, borda, raio e letra iguais; ícone com o mesmo desenho.
# Ruído: o app é aberto DUAS vezes; o que muda sozinho entre as duas aberturas não é escondido — vira "não conferido (muda sozinho)".
# Deslocamento em cascata: se tudo dali para baixo desce N px, aparece UMA vez ("a partir de X, tudo desce N px").
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato, aparelhos
TOL = 1.0   # px
BORDA_PONTOS = 0.0   # px; 0 = borda exata. No Android (setor_app/emulador.py) = 1: cada tela arredonda a borda para os PONTOS dela
                     # (PC 1 ponto por px, celular 3): 1,5 px vira 1 px num e 1,33 px no outro — o mesmo desenho (dono 30/11 07:22)
import re as _re
def _borda(v):
    """'1.33333px rgb(..) / 1px rgb(..)' -> [(largura, cor), ...]"""
    return [(float(m.group(1)), m.group(2).strip()) for m in (_re.match(r'\s*([\d.]+)px\s+(.*)', x) for x in (v or '').split(' / ')) if m]
def borda_igual(a, b):
    if a == b: return True
    if not BORDA_PONTOS: return False
    A, B = _borda(a), _borda(b)
    return len(A) == len(B) and all(ca == cb and abs(la - lb) < BORDA_PONTOS for (la, ca), (lb, cb) in zip(A, B))
CAMPOS = ('cor', 'fundo', 'borda', 'raio', 'letra')
def _nome(p, junto=()):
    """O NOME DA PEÇA como o dono a reconhece: o texto dela; a peça SEM texto (ícone, caixa) leva o texto mais perto na mesma tela — "ícone
    perto de “Notificações”", "caixa em volta de “Chame pelo nome…”" (dono 14/12 08:16 "Sim": o Argus dizia "caixa sobrando, ícone sobrando")."""
    if p['tipo'] != 'icone' and p['texto']: return '“%s”' % p['texto'][:40]
    base = 'ícone' if p['tipo'] == 'icone' else p['tipo']
    x, y, l, a = p['caixa']; cx, cy = x + l / 2, y + a / 2
    T = [q for q in junto if q is not p and q['tipo'] != 'icone' and q.get('texto')]
    if not T: return base
    centro = lambda q: (q['caixa'][0] + q['caixa'][2] / 2, q['caixa'][1] + q['caixa'][3] / 2)
    q = min(T, key=lambda q: (centro(q)[0] - cx) ** 2 + (centro(q)[1] - cy) ** 2); qx, qy = centro(q)
    dentro = x <= qx <= x + l and y <= qy <= y + a
    return '%s %s “%s”' % (base, 'em volta de' if dentro else 'perto de', q['texto'][:40])
def _par(pl, ap):
    """Junta cada peça do retrato com a peça do app que é a MESMA coisa: mesmo tipo e mesmo texto (ícone: mesmo desenho), a mais perto."""
    livres = list(range(len(ap))); pares = []; faltam = []
    for i, p in enumerate(pl):
        ch = (lambda q: q['tipo'] == p['tipo'] and (q.get('icone', {}).get('geo') == p.get('icone', {}).get('geo') if p['tipo'] == 'icone' else q['texto'] == p['texto']))
        cand = [j for j in livres if ch(ap[j])]
        if not cand and p['tipo'] == 'icone':   # ícone com outro desenho no mesmo lugar = ícone diferente (não falta)
            cand = [j for j in livres if ap[j]['tipo'] == 'icone' and abs(ap[j]['caixa'][0] - p['caixa'][0]) < 8 and abs(ap[j]['caixa'][1] - p['caixa'][1]) < 8]
        if not cand: faltam.append(p); continue
        j = min(cand, key=lambda j: abs(ap[j]['caixa'][0] - p['caixa'][0]) + abs(ap[j]['caixa'][1] - p['caixa'][1]))
        livres.remove(j); pares.append((p, ap[j]))
    return pares, faltam, [ap[j] for j in livres]
def compara(pl_pecas, app_pecas, ruido=()):
    """Devolve a lista de diferenças [(peça, o que, retrato, app, onde)] — vazia = igual ao retrato. onde = a caixa [x, y, l, a] da peça
    no app (no retrato, se ela falta no app): o relatório marca ali."""
    D = []; pares, faltam, sobram = _par(pl_pecas, app_pecas)
    rz = set(ruido)
    for p in faltam: D.append((_nome(p, pl_pecas), 'falta (está no retrato, não está no app)', p['caixa'], None, p['caixa']))
    for q in sobram: D.append((_nome(q, app_pecas), 'sobra (está no app, não está no retrato)', None, q['caixa'], q['caixa']))
    desl = []
    for p, q in pares:
        if (p['tipo'], p['texto'], tuple(p['caixa'])) in rz: D.append((_nome(p, pl_pecas), 'não conferido (muda sozinho no app)', None, None, q['caixa'])); continue
        dx, dy = q['caixa'][0] - p['caixa'][0], q['caixa'][1] - p['caixa'][1]
        dw, dh = q['caixa'][2] - p['caixa'][2], q['caixa'][3] - p['caixa'][3]
        if abs(dw) > TOL or abs(dh) > TOL: D.append((_nome(p, pl_pecas), 'tamanho', p['caixa'][2:], q['caixa'][2:], q['caixa']))
        if abs(dx) > TOL or abs(dy) > TOL: desl.append((p['caixa'][1], _nome(p, pl_pecas), round(dx, 1), round(dy, 1), q['caixa']))
        for c in CAMPOS:
            if c == 'borda' and borda_igual(p.get(c), q.get(c)): continue
            if p.get(c) != q.get(c): D.append((_nome(p, pl_pecas), c, p.get(c), q.get(c), q['caixa']))
        if p['tipo'] == 'icone':
            if p['icone']['geo'] != q['icone']['geo']: D.append((_nome(p, pl_pecas), 'desenho do ícone diferente', None, None, q['caixa']))
            if p['icone']['traco'] != q['icone']['traco'] or p['icone']['cor'] != q['icone']['cor']: D.append((_nome(p, pl_pecas), 'traço/cor do ícone', (p['icone']['traco'], p['icone']['cor']), (q['icone']['traco'], q['icone']['cor']), q['caixa']))
    # cascata: peças em ordem de cima para baixo; um mesmo (dx,dy) que continua até o fim vira UMA diferença
    desl.sort(); k = 0
    while k < len(desl):
        y0, nm, dx, dy, cx = desl[k]; j = k
        while j + 1 < len(desl) and (desl[j + 1][2], desl[j + 1][3]) == (dx, dy): j += 1
        if j > k: D.append((nm, 'a partir daqui, %d peças deslocadas %+.1f px (lado) %+.1f px (altura)' % (j - k + 1, dx, dy), None, None, cx))
        else: D.append((nm, 'posição %+.1f px (lado) %+.1f px (altura)' % (dx, dy), None, None, cx))
        k = j + 1
    return D
def ruido(a, b):
    """Peças que mudam entre duas aberturas do app (devia ser nenhuma: relógio e loja são fixos)."""
    pares, faltam, sobram = _par(a, b)
    rz = [(p['tipo'], p['texto'], tuple(p['caixa'])) for p, q in pares if p != q] + [(p['tipo'], p['texto'], tuple(p['caixa'])) for p in faltam]
    return rz
def mesma_versao(pecas, de, para):
    """A versão do app é DADO, não desenho: o número da versão gravado no retrato vira o da versão conferida (o retrato não
    precisa ser regravada a cada publicação; uma versão errada na tela continua aparecendo como diferença)."""
    if not de or not para or de == para: return pecas
    return [dict(p, texto=p['texto'].replace(de, para)) if p.get('texto') and de in p['texto'] else p for p in pecas]
def confere(pw, pl, porta=None, temas=None, navegador=None, olha=None, fica=None):
    """Abre o app (2× por tema, para achar ruído) e compara com o retrato. Devolve {tema: [diferenças]}. navegador = um já aberto (a
    conferência filmada: aovivo.camera) — cada abertura vira uma aba nele. olha(pg, D) = depois de comparar, na 2ª aba (já coletada:
    nada do que ela mostra entra na comparação), o olho percorre a tela e para em cada diferença (aovivo.olha — a câmera filma).
    fica(fecha, pg) = a última aba olhada NÃO fecha: passa a quem pediu (o aparelho do olho: ela vira a tela dele, maos/aparelho.confere)."""
    out = {}
    for tema in (temas or list(pl['temas'])):
        tela = retrato.tela_de(pl)
        L = []
        for vez in (1, 2):
            b, pg = retrato._abre_tela(pw, tela, tema, porta, navegador=navegador, foto=True); import abrir; abrir.pronta_para_foto(pg); L.append(pg.evaluate(retrato.COLETA)); v = pg.evaluate(retrato.VERSAO)   # FOTO: tempo de mentira (dono 30/11 08:30)
            if vez == 1 or not olha: b.close()
        out[tema] = compara(mesma_versao(pl['temas'][tema]['pecas'], pl.get('versao_app'), v), L[0], ruido(L[0], L[1]))
        if olha:
            try: olha(pg, out[tema])
            finally:
                if fica and tema == (temas or list(pl['temas']))[-1]: fica(b, pg)
                else: b.close()
    return out
