import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# B6 · O EXERCÍCIO DO BUG (dono 07/12 00:00: "Sim" — ideia dele 23:55: "deveríamos deixar um bug para ver se ele conserta sozinho").
# Etapa 1 · ACHAR ONDE: uma CÓPIA do app de hoje com UM defeito escondido (exercicios/<id>.json: a troca e o gabarito, que o cérebro
# nunca vê). O Argus abre as duas no aparelho dele, anda pelas telas pelo MAPA DE CAMINHOS (o mesmo das ordens do dono), lê cada tela
# nas duas e diz onde está a diferença. A resposta é conferida com o gabarito → a nota vai ao placar (aprendizado/exercicios.jsonl) e o
# erro vira caso. O app de verdade (o Teste do dono) nunca é mexido: a cópia mora numa pasta própria.
# INFINITO (dono 07/12 00:17: "não adianta você preparar, precisa ser infinito"): ninguém prepara — a Stella INVENTA cada exercício
# na hora (gera): lê as telas do app de hoje, sorteia uma tela e um texto que exista UMA vez no app.js e estraga de um jeito sorteado
# (some uma letra, some o acento, troca um número, o botão fica sem nome). A resposta fica só com ela. Cada versão do app = exercícios
# novos. Os de exercicios/*.json ficam como reserva (o app de hoje sem texto que sirva).
# Etapa 2 (depois): ele propõe COMO consertar.   Prova: work/stella/provas/prova_exercicio.py
import glob, json, os, random, shutil, time

AQUI = os.path.dirname(os.path.abspath(__file__))
EXERCICIOS = os.path.join(AQUI, 'exercicios')


def lista(): return [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(EXERCICIOS, '*.json')))]


def monta(www, ex, destino):
    """a cópia com o defeito: o app de hoje + a troca do exercício (o texto tem de existir UMA vez — senão o exercício não cabe)."""
    t = ex['troca']; f = os.path.join(www, t['arquivo'])
    s = open(f, encoding='utf-8').read()
    if s.count(t['de']) != 1: return 'o exercício %s não cabe nesta versão do app' % ex['id']
    shutil.rmtree(destino, ignore_errors=True); shutil.copytree(www, destino)
    open(os.path.join(destino, t['arquivo']), 'w', encoding='utf-8').write(s.replace(t['de'], t['para']))
    return None


def le_telas(A, telas, ir, ler):
    """anda por cada tela (sempre do começo: o mesmo caminho do dono) e lê o que ela mostra → {tela: [textos]}."""
    out = {}
    for t in telas:
        try: ir(A, t); out[t] = ler(A)
        except Exception as e: out[t] = ['(não consegui abrir: %s)' % str(e)[:60]]
    return out


def compara(hoje, copia):
    """as diferenças tela a tela: o que sumiu e o que apareceu (a ordem não importa; o número que muda sozinho fica de fora)."""
    achados = []
    for t in hoje:
        a, b = set(hoje.get(t) or []), set(copia.get(t) or [])
        falta, novo = sorted(a - b), sorted(b - a)
        if falta or novo: achados.append({'tela': t, 'falta': falta, 'novo': novo})
    return achados


def confere(achados, gabarito):
    """acertou = achou a diferença na tela do gabarito, com o texto de antes sumindo ou o de depois aparecendo."""
    g = gabarito
    for a in achados:
        if a['tela'] != g['tela']: continue
        if any(g['antes'] in x for x in a['falta']) or any(g['depois'] in x for x in a['novo']): return True
    return False


def frase(achados):
    if not achados: return 'Não achei diferença nenhuma entre a cópia e o app de hoje.'
    a = achados[0]
    partes = []
    if a['falta']: partes.append('sumiu "%s"' % a['falta'][0][:60])
    if a['novo']: partes.append('apareceu "%s"' % a['novo'][0][:60])
    return 'Achei na tela %s: %s.' % (a['tela'], ' e '.join(partes)) + (' (e mais %d diferença%s)' % (len(achados) - 1, 's' if len(achados) > 2 else '') if len(achados) > 1 else '')


ARQ = 'exercicios.jsonl'   # o placar DOS EXERCÍCIOS (08/12: antes 'estudo.jsonl', o mesmo nome da FILA DO ESTUDO do cérebro na mesma pasta —
                           # dois escritores num lugar só quebravam o ciclo: KeyError 'area' em estudo.poe; achado do PC)


def _linhas(pasta):   # o placar dos exercícios mora na NUVEM como o resto do cérebro (a porta: base/guarda.py, 13/12); o arquivo é a cópia
    import guarda; return [x for x in guarda.le('stellaAprendizado', 'exercicios', os.path.join(pasta, ARQ)) if isinstance(x, dict)]


def placar(pasta, ex, acertou, achados):
    import guarda
    os.makedirs(pasta, exist_ok=True)
    guarda.acrescenta('stellaAprendizado', 'exercicios', os.path.join(pasta, ARQ), {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'exercicio': ex['id'],
                      'habilidade': ex.get('habilidade'), 'acertou': acertou, 'achou': achados[:3]})
    linhas = _linhas(pasta)
    return sum(1 for l in linhas if l.get('acertou')), len(linhas)


def escolhe(pasta):
    """o próximo exercício: um que ele ainda não acertou (os errados voltam); todos acertados = qualquer um."""
    feitos = {l['exercicio'] for l in _linhas(pasta) if l.get('acertou') and l.get('exercicio')}
    L = lista(); faltam = [e for e in L if e['id'] not in feitos]
    return random.choice(faltam or L) if L else None


ESTRAGOS = ('letra', 'acento', 'numero', 'some')


def _estraga(t, jeito, sorte):
    import unicodedata
    if jeito == 'acento':
        sem = unicodedata.normalize('NFD', t); sem = ''.join(c for c in sem if unicodedata.category(c) != 'Mn'); sem = unicodedata.normalize('NFC', sem)
        return sem if sem != t else None
    if jeito == 'numero':
        import re
        d = [m.start() for m in re.finditer(r'\d', t)]
        if not d: return None
        i = sorte.choice(d); return t[:i] + str((int(t[i]) + 1 + sorte.randrange(8)) % 10) + t[i + 1:]
    if jeito == 'some': return ''
    letras = [i for i, c in enumerate(t) if c.isalpha()]
    if len(letras) < 4: return None
    i = sorte.choice(letras[1:]); return t[:i] + t[i + 1:]


def gera(hoje, js, sorte=None):
    """um exercício novo a partir do que o app de hoje MOSTRA: {id, habilidade, troca, gabarito}; None se nada serve.
    O texto estragado é um pedaço que aparece na tela E exatamente uma vez no app.js (entre aspas): estragar só aquele lugar."""
    import re
    sorte = sorte or random.Random()
    candidatos = []
    for tela, textos in hoje.items():
        for t in textos:
            w = [x for x in re.split(r'\s+', re.sub(r'[›⌄·]', ' ', t)) if x]   # a tela junta rótulo e valor ("Sons e avisos Ligados"):
            janelas = {' '.join(w[i:j]) for i in range(len(w)) for j in range(i + 1, len(w) + 1)}   # o pedaço que o app.js tem entre aspas
            for pedaco in sorted((x for x in janelas if len(x) >= 5), key=len, reverse=True):
                for aspa in ("'", '"'):
                    if js.count(aspa + pedaco + aspa) == 1: candidatos.append((tela, pedaco, aspa)); break
    sorte.shuffle(candidatos)
    for tela, pedaco, aspa in candidatos:
        for jeito in sorte.sample(ESTRAGOS, len(ESTRAGOS)):
            novo = _estraga(pedaco, jeito, sorte)
            if novo is None or novo == pedaco: continue
            return {'id': 'gerado-%d' % int(time.time() * 1000), 'habilidade': 'ler tela', 'jeito': jeito,
                    'troca': {'arquivo': 'app.js', 'de': aspa + pedaco + aspa, 'para': aspa + novo + aspa},
                    'gabarito': {'tela': tela, 'antes': pedaco, 'depois': novo or '\u0000'}}
    return None


def roda(www, pasta, abre, telas, ir, ler, log=print, ex=None):
    """o exercício inteiro: escolhe, monta a cópia, lê as telas nas duas (abre(www) → um aparelho), compara, confere e anota.
    Volta a frase para o dono. abre/ir/ler vêm do aparelho (a prova troca por um de mentira)."""
    A1 = abre(www); hoje = le_telas(A1, telas, ir, ler)   # primeiro o app de hoje: é dele que nasce o exercício (infinito)
    if not ex:
        try: ex = gera(hoje, open(os.path.join(www, 'app.js'), encoding='utf-8').read())
        except OSError: ex = None
        ex = ex or escolhe(pasta)
    if not ex: return 'Não consegui inventar um exercício nesta versão do app, senhor.'
    copia = os.path.join(pasta, 'exercicio-copia')
    m = monta(www, ex, copia)
    if m: return 'Não deu, senhor: %s.' % m
    A2 = abre(copia); copia_t = le_telas(A2, telas, ir, ler)
    achados = compara(hoje, copia_t); certo = confere(achados, ex['gabarito'])
    ok, n = placar(pasta, ex, certo, achados)
    log('estudo: %s %s' % (ex['id'], 'acertou' if certo else 'errou'))
    return '%s %s Placar: %d de %d.' % (frase(achados), 'ACERTEI, senhor.' if certo else 'ERREI, senhor — a resposta certa estava em outro lugar.', ok, n)
