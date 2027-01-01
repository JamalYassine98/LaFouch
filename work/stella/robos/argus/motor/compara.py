# ARGUS · BATE O OLHO NAS DUAS: a tela de hoje ao lado da aprovada, pelo que APARECE (não pelo nome do código), e cada coisa dita UMA vez.
#   o esquadro (_muda): cada peça com a mesma peça do retrato. Meio ponto já conta; cor, fundo, borda, raio e letra têm de ser iguais; o ícone, o mesmo desenho
#   a coisa (compara): as peças juntas que entraram ou saíram são uma coisa; as que mudaram do mesmo jeito, também; e tudo o que andou junto, também
#   entre as telas (junta): a mesma coisa em 29 telas é uma só, com a lista delas. A tela em que ela é quase igual aparece à parte, com a medida
# Ruído: se há diferença, a tela é aberta de novo; o que muda sozinho entre as duas aberturas não é escondido — vira "não conferido (muda sozinho)".
import collections, json, os, re, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import retrato
TOL = 0.5            # pontos. Medido em 01/01: de 1.956 peças iguais, nenhuma dava diferença entre 0 e 1. No Android (setor_app/emulador.py) = 2
BORDA_PONTOS = 0.0   # px; 0 = borda exata. No Android (setor_app/emulador.py) = 1: cada tela arredonda a borda para os PONTOS dela
                     # (PC 1 ponto por px, celular 3): 1,5 px vira 1 px num e 1,33 px no outro — o mesmo desenho (dono 30/11 07:22)
JUNTO = 32           # pontos: até onde uma peça que entrou (ou saiu) é da mesma coisa que a de cima
def _borda(v):
    """'1.33333px rgb(..) / 1px rgb(..)' -> [(largura, cor), ...]"""
    return [(float(m.group(1)), m.group(2).strip()) for m in (re.match(r'\s*([\d.]+)px\s+(.*)', x) for x in (v or '').split(' / ')) if m]
def borda_igual(a, b, folga=None):
    folga = BORDA_PONTOS if folga is None else folga
    if a == b: return True
    if not folga: return False
    A, B = _borda(a), _borda(b)
    return len(A) == len(B) and all(ca == cb and abs(la - lb) < folga for (la, ca), (lb, cb) in zip(A, B))
CAMPOS = ('cor', 'fundo', 'borda', 'raio', 'letra')
def _meio(c): return c[0] + c[2] / 2, c[1] + c[3] / 2
def _dentro(c, d): x, y = _meio(d); return c[0] <= x <= c[0] + c[2] and c[1] <= y <= c[1] + c[3]
def _nome(p, junto=()):
    """O NOME DA PEÇA como o dono a reconhece: o texto dela; a peça SEM texto (ícone, caixa) leva o texto mais perto na mesma tela — "ícone
    perto de “Notificações”", "caixa em volta de “Chame pelo nome…”" (dono 14/12 08:16 "Sim": o Argus dizia "caixa sobrando, ícone sobrando")."""
    if p['tipo'] != 'icone' and p['texto']: return '“%s”' % p['texto'][:40]
    base = 'ícone' if p['tipo'] == 'icone' else p['tipo']; cx, cy = _meio(p['caixa'])
    T = [q for q in junto if q is not p and q['tipo'] != 'icone' and q.get('texto')]
    if not T: return base
    q = min(T, key=lambda q: (_meio(q['caixa'])[0] - cx) ** 2 + (_meio(q['caixa'])[1] - cy) ** 2)
    return '%s %s “%s”' % (base, 'em volta de' if _dentro(p['caixa'], q['caixa']) else 'perto de', q['texto'][:40])
def _par(pl, ap):
    """Junta cada peça do retrato com a peça do app que é a MESMA coisa: primeiro a que está no mesmo lugar, depois a mais perto. Uma caixa sem texto é a mesma se tem o mesmo
    tamanho, ou se guarda alguma coisa em comum: a barra da conversa não é a linha que estava ali"""
    def textos(p, L): return {q['texto'] for q in L if q.get('texto') and q is not p and _dentro(p['caixa'], q['caixa'])}
    def mesma(p, q):
        if q['tipo'] != p['tipo']: return False
        if p['tipo'] == 'icone': return q.get('icone', {}).get('geo') == p.get('icone', {}).get('geo')
        if q['texto'] != p['texto']: return False
        if p['texto'] or _perto(p['caixa'][2:], q['caixa'][2:]): return True
        a, b = textos(p, pl), textos(q, ap); return bool(a & b) or not a and not b and _dentro(p['caixa'], q['caixa']) and _dentro(q['caixa'], p['caixa'])
    livres, pares, faltam = list(range(len(ap))), {}, []
    for so_no_lugar in (True, False):
        for i, p in enumerate(pl):
            if i in pares: continue
            cand = [j for j in livres if (_perto(p['caixa'], ap[j]['caixa']) if so_no_lugar else True) and mesma(p, ap[j])]
            if not cand and not so_no_lugar and p['tipo'] == 'icone':   # ícone com outro desenho no mesmo lugar = ícone diferente (não falta)
                cand = [j for j in livres if ap[j]['tipo'] == 'icone' and abs(ap[j]['caixa'][0] - p['caixa'][0]) < 8 and abs(ap[j]['caixa'][1] - p['caixa'][1]) < 8]
            if cand: pares[i] = min(cand, key=lambda j: abs(ap[j]['caixa'][0] - p['caixa'][0]) + abs(ap[j]['caixa'][1] - p['caixa'][1])); livres.remove(pares[i])
    return [(pl[i], ap[j]) for i, j in sorted(pares.items())], [p for i, p in enumerate(pl) if i not in pares], [ap[j] for j in livres]
def _perto(a, b): return all(abs(x - y) <= TOL + 1e-6 for x, y in zip(a, b))
def _muda(p, q):
    """O ESQUADRO, numa peça → {o que mudou: (no retrato, hoje)}, sem o lugar; e quanto ela andou (lado, altura)"""
    M = {}
    if p['tipo'] == 'icone' and p['icone']['geo'] != q['icone']['geo']: M['desenho do ícone diferente'] = (None, None)
    for c in CAMPOS:
        if p.get(c) != q.get(c) and not (c == 'borda' and borda_igual(p.get(c), q.get(c))): M[c] = (p.get(c), q.get(c))
    if p['tipo'] == 'icone' and (p['icone']['traco'], p['icone']['cor']) != (q['icone']['traco'], q['icone']['cor']): M['traço/cor do ícone'] = ((p['icone']['traco'], p['icone']['cor']), (q['icone']['traco'], q['icone']['cor']))
    if not _perto(p['caixa'][2:], q['caixa'][2:]): M['tamanho'] = (p['caixa'][2:], q['caixa'][2:])
    d = (0, 0) if _perto(p['caixa'][:2], q['caixa'][:2]) else (round(q['caixa'][0] - p['caixa'][0], 1), round(q['caixa'][1] - p['caixa'][1], 1)); return M, d
def _coisas(P, ficam):
    """as peças que entraram (ou saíram) → as coisas: uma dentro da outra, ou uma embaixo da outra sem nada que ficou no meio"""
    G = []
    for p in sorted(P, key=lambda p: (p['caixa'][1], -p['caixa'][2] * p['caixa'][3])):
        x, y, l, a = p['caixa']
        def junto(g):
            if any(_dentro(q['caixa'], p['caixa']) for q in g): return True
            fim = max(q['caixa'][1] + q['caixa'][3] for q in g)
            return not any(q.get('fixo') for q in g + [p]) and y - fim <= JUNTO and not any(fim - 1 <= _meio(f['caixa'])[1] <= y + 1 or y <= _meio(f['caixa'])[1] <= min(fim, y + a) for f in ficam)
        g = next((g for g in reversed(G) if junto(g)), None); g.append(p) if g else G.append([p])
    return G
def _volta(g):
    x, y = min(p['caixa'][0] for p in g), min(p['caixa'][1] for p in g); return [x, y, round(max(p['caixa'][0] + p['caixa'][2] for p in g) - x, 1), round(max(p['caixa'][1] + p['caixa'][3] for p in g) - y, 1)]
def _nome_da_coisa(g, todas):
    if len(g) == 1: return _nome(g[0], todas)
    T = [p for p in g if p['texto'] and p['tipo'] != 'icone']; maior = max(g, key=lambda p: p['caixa'][2] * p['caixa'][3])
    if not T: return _nome(maior, todas)
    if len(T) == 1: return 'a parte de “%s”' % T[0]['texto'][:40]
    return 'de “%s” até “%s”' % (T[0]['texto'][:40], T[-1]['texto'][:40])
def compara(pl_pecas, app_pecas, ruido=()):
    """→ [(a coisa, o que mudou, no retrato, hoje, onde)], uma linha por coisa — vazia = igual ao retrato. onde = a caixa [x, y, l, a] dela no app (no retrato, se falta no app): o
    relatório marca ali. No que entrou e no que saiu, as peças vão juntas; no que mudou, {o que: o valor}"""
    if pl_pecas == app_pecas and not ruido: return []
    pares, faltam, sobram = _par(pl_pecas, app_pecas); rz = set(ruido); so = lambda p: _chave(p) in rz; ficam = [p for p, _ in pares]
    D, mudou, andou = [], {}, collections.defaultdict(list); sozinhas = [q for q in sobram if so(q)] + [q for _, q in pares if so(q)] + [p for p in faltam if so(p)]
    for o_que, P, todas, k in (('falta (está no retrato, não está no app)', faltam, pl_pecas, 2), ('sobra (está no app, não está no retrato)', sobram, app_pecas, 3)):
        for g in _coisas([p for p in P if not so(p)], ficam if k == 2 else [q for _, q in pares]):
            x = [_nome_da_coisa(g, todas), o_que + (' · %d peças' % len(g) if len(g) > 1 else ''), None, None, _volta(g)]; x[k] = g; D.append(tuple(x))
    if sozinhas: D.append((_nome_da_coisa(sozinhas, app_pecas), 'não conferido (muda sozinho no app)' + (' · %d peças' % len(sozinhas) if len(sozinhas) > 1 else ''), None, None, _volta(sozinhas)))
    M = [(p, q) + _muda(p, q) for p, q in pares if not so(q)]
    for p, q, m, d in M: d != (0, 0) and andou[d].append((p, q))
    for p, q, m, d in M:
        so_ela = d != (0, 0) and len(andou[d]) == 1
        if m or so_ela: mudou.setdefault(json.dumps([m, d if so_ela else None]), []).append((p, q, m, d if so_ela else None))
    for g in mudou.values():
        p, q, m, d = g[0]; o_que = list(m) + (['posição %+.1f px (lado) %+.1f px (altura)' % d] if d else [])
        D.append((_nome(p, pl_pecas) + (' e mais %d peça(s)' % (len(g) - 1) if len(g) > 1 else ''), ', '.join(o_que), {c: v[0] for c, v in m.items()}, {c: v[1] for c, v in m.items()}, q['caixa']))
    for (dx, dy), g in andou.items():
        if len(g) > 1: p, q = min(g, key=lambda t: t[0]['caixa'][1]); D.append((_nome(p, pl_pecas), 'a partir daqui, %d peças deslocadas %+.1f px (lado) %+.1f px (altura)' % (len(g), dx, dy), None, None, q['caixa']))
    return D
def _chave(p): return p['tipo'], p['texto'], tuple(p['caixa'])
def ruido(a, b):
    """Peças que mudam entre duas aberturas do app (devia ser nenhuma: relógio e loja são fixos)."""
    pares, faltam, sobram = _par(a, b); return [_chave(p) for p, q in pares if _muda(p, q) != ({}, (0, 0))] + [_chave(p) for p in faltam + sobram]
def mesma_versao(pecas, de, para):
    """A versão do app é DADO, não desenho. Aqui, só nas peças que já vieram medidas de fora (o Android): na tela aberta, quem põe o número é retrato.le."""
    if not de or not para or de == para: return pecas
    return [dict(p, texto=p['texto'].replace(de, para)) if p.get('texto') and de in p['texto'] else p for p in pecas]
def junta(telas):
    """CADA COISA UMA VEZ. telas = {a tela: [o que compara achou nela]} → [(a coisa, o que mudou, as telas em que é igual, {a tela em que é quase igual: o que tem de diferente})]"""
    F, sai = {}, []
    for t, D in telas.items():
        vez = collections.Counter()
        for d in D:
            P = d[2] or d[3]; k = json.dumps([d[1], [_chave(p)[:2] for p in P]] if isinstance(P, list) and any(p['texto'] for p in P) else [*d[:4], d[4] if isinstance(P, list) else None], ensure_ascii=False)      # (sem texto nenhum, só é a mesma coisa se é igual em tudo)
            vez[k] += 1; F.setdefault((k, vez[k]), []).append((t, d))
    for L in F.values():
        pecas = lambda d: d[2] or d[3]; d0 = L[0][1]
        if not isinstance(pecas(d0), list): sai.append((d0[0], frase(d0), [t for t, _ in L], {})); continue
        C = collections.Counter(json.dumps(pecas(d), sort_keys=True) for _, d in L); comum = json.loads(C.most_common(1)[0][0]); quase = {t: '; '.join('%s: %s' % (x[0], frase(x)) for x in compara(comum, pecas(d))) for t, d in L}
        sai.append((d0[0], d0[1], [t for t, _ in L if not quase[t]], {t: q for t, q in quase.items() if q}))
    return sorted(sai, key=lambda x: -len(x[2]) - len(x[3]))
def frase(d):
    """o que mudou, com os valores: uma cor quase igual só se vê pelo número"""
    v = [(c, a, d[3].get(c)) for c, a in d[2].items() if a != d[3].get(c)] if isinstance(d[2], dict) and isinstance(d[3], dict) else []; t = lambda x: ' '.join(map(str, x)) if isinstance(x, (list, tuple)) else str(x or 'nada')
    return d[1] + (' (%s)' % '; '.join('%s: %s → %s' % (c, t(a), t(b)) for c, a, b in v) if v else '')
def diz(telas):
    """as linhas que se leem, uma por coisa"""
    L, nas = [], lambda T: ('%d telas: ' % len(T) if len(T) > 1 else '') + ', '.join(T)
    for a, b, T, Q in junta(telas):
        iguais = {}; [iguais.setdefault(q, []).append(t) for t, q in Q.items()]
        L.append('%s: %s · em %s' % (a, b, ' · '.join(([nas(T)] if T else []) + ['quase igual em %s (%s)' % (nas(t), q) for q, t in iguais.items()])))
    return L
def _sem_dado(P): return [dict(p, texto=re.sub(r'\d[\d.,]*', '#', p['texto'])) for p in P]
def ao_vivo(aprovado, hoje):
    """A TELA DO DONO, com os dados dele, e o retrato, com os da loja de mentira: só o que não depende de dado. A cor, a letra, a borda e o ícone de toda peça que está nas duas; e a altura
    da letra e o lado do que está escrito sempre igual. O que entra, o que sai e o lugar mais abaixo mudam com os dados; e a letra do celular é outra: a palavra mais larga ou mais estreita continua
    presa pela esquerda, pelo meio ou pela direita → como compara"""
    G, fixo = {}, lambda p: p['tipo'] != 'icone' and p['texto'] and '#' not in p['texto']
    for p, q in _par(_sem_dado(aprovado), _sem_dado(hoje))[0]:
        m, (dx, _) = _muda(p, q); a, b = p['caixa'], q['caixa']; largo = b[2] - a[2]
        if 'tamanho' in m and not (fixo(p) and abs(b[3] - a[3]) > 2): m.pop('tamanho')
        if 'borda' in m and borda_igual(*m['borda'], folga=1): m.pop('borda')
        if fixo(p) and min(abs(dx), abs(dx + largo / 2), abs(dx + largo)) > 1: m['lado'] = (a[0], b[0])
        if m: G.setdefault(json.dumps(m), []).append((p, q, m))
    return [(_nome(L[0][0], aprovado) + (' e mais %d peça(s)' % (len(L) - 1) if len(L) > 1 else ''), ', '.join(L[0][2]), {c: v[0] for c, v in L[0][2].items()}, {c: v[1] for c, v in L[0][2].items()}, L[0][1]['caixa']) for L in G.values()]
def com_o_proposto(aprovado, proposto, hoje):
    """A TELA, O APROVADO E O PROPOSTO → (o veredito, [o que o esboço traz e a tela ainda não tem]). O projeto é de outro dia: o número que só mudou com os dados não conta"""
    if not compara(aprovado, hoje): v = 'igual ao aprovado'
    elif not compara(proposto, hoje): v = 'igual ao proposto'
    else: v = 'diferente dos dois'
    R, P, H = map(_sem_dado, (aprovado, proposto, hoje)); so = lambda D: [d for d in D if not (isinstance(d[2] or d[3], list) and all(re.fullmatch(r'#?', p['texto']) and p['tipo'] == 'texto' for p in d[2] or d[3])) and not (d[0] == '“#”' and set(d[2] or ()) <= {'tamanho'})]
    nova = {json.dumps([d[0], d[1]]) for d in so(compara(R, P))}; return v, [d for d in so(compara(H, P)) if json.dumps([d[0], d[1]]) in nova]
def confere(pw, pl, porta=None, temas=None, navegador=None, olha=None, fica=None, proposto=None):
    """Abre o app e compara com o retrato. Devolve {tema: [as coisas diferentes]}. Igual: segue. Diferente: abre de novo, para o que muda sozinho não passar por defeito. navegador = um já aberto
    (a conferência filmada: aovivo.camera) — cada abertura vira uma aba nele. olha(pg, D) = depois de comparar, na última aba (já lida: nada do que ela mostra entra na comparação), o olho
    percorre a tela e para em cada diferença (aovivo.olha — a câmera filma). fica(fecha, pg) = a última aba olhada NÃO fecha: passa a quem pediu (setor_app/confere_tela).
    proposto = um dicionário que recebe {tema: [(o projeto, o veredito, o que falta fazer)]}"""
    import abrir
    out, T = {}, temas or list(pl['temas']); projetos = retrato.projetos(pl) if proposto is not None else []
    for tema in T:
        def abre(): b, pg = retrato._abre_tela(pw, retrato.tela_de(pl), tema, porta, navegador=navegador, foto=True); abrir.pronta_para_foto(pg); return b, pg, retrato.le(pg, pl)   # FOTO: tempo de mentira (dono 30/11 08:30)
        certo = pl['temas'][tema]['pecas']; b, pg, hoje = abre(); D = compara(certo, hoje)
        if D: b.close(); b, pg, de_novo = abre(); D = compara(certo, hoje, ruido(hoje, de_novo))
        out[tema] = D
        if projetos: proposto[tema] = [(x['esboco'], *com_o_proposto(certo, x['temas'][tema]['pecas'], hoje)) for x in projetos if tema in x['temas']]
        try: olha and olha(pg, D)
        finally: fica(b, pg) if olha and fica and tema == T[-1] else b.close()
    return out
