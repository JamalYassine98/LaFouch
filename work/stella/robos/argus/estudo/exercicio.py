import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# B6 · O EXERCÍCIO DO BUG (dono 07/12 00:00: "Sim" — ideia dele 23:55: "deveríamos deixar um bug para ver se ele conserta sozinho").
# Etapa 1 · ACHAR ONDE: uma CÓPIA do app de hoje com UM defeito escondido (exercicios/<id>.json: a troca e o gabarito, que o cérebro
# nunca vê). O Argus abre as duas no aparelho dele, anda pelas telas pelo MAPA DE CAMINHOS (o mesmo das ordens do dono), lê cada tela
# nas duas e diz onde está a diferença. A resposta é conferida com o gabarito → a nota vai ao placar (aprendizado/estudo.jsonl) e o
# erro vira caso. O app de verdade (o Teste do dono) nunca é mexido: a cópia mora numa pasta própria.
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


def placar(pasta, ex, acertou, achados):
    os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, 'estudo.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'exercicio': ex['id'], 'habilidade': ex.get('habilidade'),
                            'acertou': acertou, 'achou': achados[:3]}, ensure_ascii=False) + '\n')
    linhas = [json.loads(l) for l in open(os.path.join(pasta, 'estudo.jsonl'), encoding='utf-8') if l.strip()]
    return sum(1 for l in linhas if l['acertou']), len(linhas)


def escolhe(pasta):
    """o próximo exercício: um que ele ainda não acertou (os errados voltam); todos acertados = qualquer um."""
    try: feitos = {json.loads(l)['exercicio'] for l in open(os.path.join(pasta, 'estudo.jsonl'), encoding='utf-8') if l.strip() and json.loads(l)['acertou']}
    except OSError: feitos = set()
    L = lista(); faltam = [e for e in L if e['id'] not in feitos]
    return random.choice(faltam or L) if L else None


def roda(www, pasta, abre, telas, ir, ler, log=print, ex=None):
    """o exercício inteiro: escolhe, monta a cópia, lê as telas nas duas (abre(www) → um aparelho), compara, confere e anota.
    Volta a frase para o dono. abre/ir/ler vêm do aparelho (a prova troca por um de mentira)."""
    ex = ex or escolhe(pasta)
    if not ex: return 'Não há exercício preparado, senhor.'
    copia = os.path.join(pasta, 'exercicio-copia')
    m = monta(www, ex, copia)
    if m: return 'Não deu, senhor: %s.' % m
    A1 = abre(www); hoje = le_telas(A1, telas, ir, ler)
    A2 = abre(copia); copia_t = le_telas(A2, telas, ir, ler)
    achados = compara(hoje, copia_t); certo = confere(achados, ex['gabarito'])
    ok, n = placar(pasta, ex, certo, achados)
    log('estudo: %s %s' % (ex['id'], 'acertou' if certo else 'errou'))
    return '%s %s Placar: %d de %d.' % (frase(achados), 'ACERTEI, senhor.' if certo else 'ERREI, senhor — a resposta certa estava em outro lugar.', ok, n)
