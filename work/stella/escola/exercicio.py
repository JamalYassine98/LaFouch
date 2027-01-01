"""O EXERCÍCIO DO BUG: uma cópia do app do Teste com UM defeito escondido, e os olhos do Argus o procuram, no navegador do PC.

    ele lê as telas do app de hoje → O DEFEITO É INVENTADO na hora (inventa): some uma letra, um acento, um número muda, um botão fica sem nome → monta a cópia → ele lê as telas dela
    → o que está diferente (compara) → ◇ é o defeito? → a nota vai ao placar da escola, e o dono ouve o que ele achou

Ninguém prepara nada: cada versão do app dá exercícios novos (dono 07/12: “precisa ser infinito”). Quem sabe a resposta é só este arquivo. O app de verdade nunca é mexido: a cópia mora numa pasta dela."""
import glob, json, os, random, re, shutil, time, unicodedata
import casa, placar

RESERVA = casa.escola('exercicios')      # os já prontos, para quando nenhum texto do app de hoje serve
JEITOS = ('letra', 'acento', 'numero', 'some')


def faz(pasta, log=print):
    """O EXERCÍCIO INTEIRO, uns dois minutos → a frase para o dono"""
    from playwright.sync_api import sync_playwright
    import navegador_do_pc as N
    www, copia = N.baixa()[0], os.path.join(pasta, 'exercicio-copia')
    with sync_playwright() as pw:
        hoje = _le_o_app(pw, www, N.PORTA + 11); ex = inventa(hoje, www) or da_reserva()
        if not ex: return 'Não consegui inventar um exercício nesta versão do app, senhor.'
        nao = monta(www, ex, copia)
        if nao: return 'Não deu, senhor: %s.' % nao
        achou = compara(hoje, _le_o_app(pw, copia, N.PORTA + 12))
    certo = acertou(achou, ex['gabarito']); placar.anota('exercicio', 'argus', {'exercicio': ex['id'], 'habilidade': ex.get('habilidade'), 'acertou': certo, 'achou': achou[:3]})
    L = placar.linhas('exercicio'); log('estudo: %s %s' % (ex['id'], 'acertou' if certo else 'errou'))
    return '%s %s Placar: %d de %d.' % (conta(achou), 'ACERTEI, senhor.' if certo else 'ERREI, senhor — a resposta certa estava em outro lugar.', sum(1 for l in L if l.get('acertou')), len(L))


# ── LER O APP ─────────────────────────────────────────────────────────────────────────────────

def _le_o_app(pw, www, porta):
    """todas as telas que o mapa conhece → {tela: [o que está escrito nela]}"""
    import navegador_do_pc as N; from fonte import caminhos
    A, L = N.Aparelho(pw).abre(www, porta), {}
    try:
        for t in caminhos.telas():
            try:
                if not A.vai(t).startswith('cheguei'): A.recomeca(); A.vai(t)      # de onde está; não deu, do Início
                L[t] = A.olha()['textos']
            except Exception as e: L[t] = ['(não consegui abrir: %s)' % str(e)[:60]]
    finally: A.fecha()
    return L


# ── O DEFEITO ─────────────────────────────────────────────────────────────────────────────────

def inventa(hoje, www, sorte=None):
    """um texto que aparece numa tela, e uma vez só no código do app: estragá-lo muda só aquele lugar → {id, habilidade, troca, gabarito}, ou None"""
    try: codigo = open(os.path.join(www, 'app.js'), encoding='utf-8').read()
    except OSError: return None
    sorte, servem = sorte or random.Random(), []
    for tela, textos in hoje.items():
        for t in textos:
            W = [x for x in re.split(r'\s+', re.sub(r'[›⌄·]', ' ', t)) if x]; pedacos = {' '.join(W[i:j]) for i in range(len(W)) for j in range(i + 1, len(W) + 1)}      # (a tela junta o rótulo e o valor)
            servem += [(tela, p, aspa) for p in sorted((x for x in pedacos if len(x) >= 5), key=len, reverse=True) for aspa in [next((a for a in ("'", '"') if codigo.count(a + p + a) == 1), None)] if aspa]
    sorte.shuffle(servem)
    for tela, texto, aspa in servem:
        for jeito in sorte.sample(JEITOS, len(JEITOS)):
            novo = estraga(texto, jeito, sorte)
            if novo is not None and novo != texto:
                return {'id': 'gerado-%d' % int(time.time() * 1000), 'habilidade': 'ler tela', 'jeito': jeito, 'troca': {'arquivo': 'app.js', 'de': aspa + texto + aspa, 'para': aspa + novo + aspa},
                        'gabarito': {'tela': tela, 'antes': texto, 'depois': novo or '\u0000'}}
    return None


def estraga(t, jeito, sorte):
    """→ o texto com o defeito, ou None: este jeito não serve para ele"""
    if jeito == 'some': return ''
    if jeito == 'acento': return unicodedata.normalize('NFC', ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn'))
    if jeito == 'numero':
        D = [m.start() for m in re.finditer(r'\d', t)]
        if not D: return None
        i = sorte.choice(D); return t[:i] + str((int(t[i]) + 1 + sorte.randrange(8)) % 10) + t[i + 1:]
    L = [i for i, c in enumerate(t) if c.isalpha()]
    if len(L) < 4: return None
    i = sorte.choice(L[1:]); return t[:i] + t[i + 1:]


def da_reserva():
    """um que ele ainda não acertou; acertou todos, qualquer um"""
    certos = {l['exercicio'] for l in placar.linhas('exercicio') if l.get('acertou') and l.get('exercicio')}; L = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(RESERVA, '*.json')))]
    return random.choice([e for e in L if e['id'] not in certos] or L) if L else None


def monta(www, ex, copia):
    """a cópia do app, com o defeito → '' ou por que não deu"""
    t = ex['troca']; codigo = open(os.path.join(www, t['arquivo']), encoding='utf-8').read()
    if codigo.count(t['de']) != 1: return 'o exercício %s não cabe nesta versão do app' % ex['id']
    shutil.rmtree(copia, ignore_errors=True); shutil.copytree(www, copia)
    with open(os.path.join(copia, t['arquivo']), 'w', encoding='utf-8') as f: f.write(codigo.replace(t['de'], t['para']))
    return ''


# ── O QUE ELE ACHOU ─────────────────────────────────────────────────────────────────────────────

def compara(hoje, copia):
    """tela por tela: o que sumiu, e o que apareceu. A ordem não importa"""
    L = [{'tela': t, 'falta': sorted(set(hoje[t] or []) - set(copia.get(t) or [])), 'novo': sorted(set(copia.get(t) or []) - set(hoje[t] or []))} for t in hoje]
    return [a for a in L if a['falta'] or a['novo']]


def acertou(achou, g):
    """◇ achou a tela certa, e nela o texto de antes sumiu, ou o estragado apareceu?"""
    return any(a['tela'] == g['tela'] and (any(g['antes'] in x for x in a['falta']) or any(g['depois'] in x for x in a['novo'])) for a in achou)


def conta(achou):
    if not achou: return 'Não achei diferença nenhuma entre a cópia e o app de hoje.'
    a, mais = achou[0], len(achou) - 1; partes = ['%s "%s"' % (v, a[k][0][:60]) for k, v in (('falta', 'sumiu'), ('novo', 'apareceu')) if a[k]]
    return 'Achei na tela %s: %s.' % (a['tela'], ' e '.join(partes)) + (' (e mais %d diferença%s)' % (mais, 's' if mais > 1 else '') if mais else '')
