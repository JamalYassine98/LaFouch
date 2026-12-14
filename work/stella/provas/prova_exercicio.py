# PROVA: o exercício do bug (B6, dono 07/12 00:00) — a cópia com o defeito, a busca tela a tela, a conferência com o gabarito e o placar
import json, os, sys, tempfile
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'escola'), os.path.join(R, 'base')]
import exercicio as E, placar
placar.ARQ = os.path.join(tempfile.mkdtemp(), 'placar.jsonl')   # o placar da escola numa pasta de mentira
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
W = tempfile.mkdtemp(); open(os.path.join(W, 'app.js'), 'w').write("tela('Ajustes',['Impressora','Sons e avisos']);tela('Dinheiro',['Câmbio'])")
ex = {'id': 't1', 'habilidade': 'ler tela', 'troca': {'arquivo': 'app.js', 'de': "'Sons e avisos'", 'para': "'Sons e aviso'"}, 'gabarito': {'tela': 'Ajustes', 'antes': 'Sons e avisos', 'depois': 'Sons e aviso'}}
P = tempfile.mkdtemp()
def abre(w): return open(os.path.join(w, 'app.js')).read()
def ler_de(src):
    import re
    def ler(A): return A['ve']
    return ler
def ir(A, t): pass
class Ap(dict): pass
def abre_ap(w):
    src = open(os.path.join(w, 'app.js')).read(); import re
    return {'telas': {m.group(1): re.findall(r"'([^']+)'", m.group(2)) for m in re.finditer(r"tela\('([^']+)',\[([^\]]*)\]\)", src)}, 'agora': None}
def ir_ap(A, t): A['agora'] = t
def ler_ap(A): return A['telas'].get(A['agora'], [])
f = E.roda(W, P, abre_ap, ['Ajustes', 'Dinheiro'], ir_ap, ler_ap, log=lambda t: None, ex=ex)
v('Ajustes' in f and 'Sons e aviso' in f and 'ACERTEI' in f and 'Placar: 1 de 1' in f, 'achou onde, conferiu com o gabarito e anotou o placar (%s)' % f[:90])
v("'Sons e avisos'" in open(os.path.join(W, 'app.js')).read(), 'o app de hoje nunca é mexido (o defeito mora só na cópia)')
ex2 = dict(ex, id='t2', gabarito={'tela': 'Dinheiro', 'antes': 'Câmbio', 'depois': 'Cambio'})
f2 = E.roda(W, P, abre_ap, ['Ajustes', 'Dinheiro'], ir_ap, ler_ap, log=lambda t: None, ex=ex2)
v('ERREI' in f2 and 'Placar: 1 de 2' in f2 and 'Dinheiro' not in f2.split('ERREI')[1], 'resposta em outro lugar = errou, sem entregar a resposta certa')
v(E.escolhe(P) is not None, 'sempre há um próximo exercício (os errados voltam)')
v('não cabe' in E.monta(W, dict(ex, troca={'arquivo': 'app.js', 'de': 'texto que não existe', 'para': 'x'}), os.path.join(P, 'c')), 'exercício que não cabe na versão do app: diz isso (nada fingido)')
v(len(E.lista()) >= 4 and all({'troca', 'gabarito'} <= set(x) for x in E.lista()), 'há exercícios preparados, cada um com a troca e o gabarito')
# INFINITO: a Stella inventa o exercício a partir do que o app mostra
import random
hoje = {'Ajustes': ['Impressora Nenhuma ⌄', 'Sons e avisos Ligados ⌄'], 'Dinheiro': ['Câmbio Cotações e trocas ›']}
js = "x('Impressora');y('Sons e avisos');z('Cotações e trocas');w('Câmbio');w('Câmbio')"
G = [E.gera(hoje, js, random.Random(i)) for i in range(40)]
v(all(g and js.count(g['troca']['de']) == 1 for g in G), 'cada exercício inventado estraga um texto que existe UMA vez no app (só aquele lugar)')
v(len({(g['gabarito']['tela'], g['troca']['para']) for g in G}) >= 8, 'sem repetir: 40 sorteios dão exercícios diferentes (%d)' % len({(g['gabarito']['tela'], g['troca']['para']) for g in G}))
v({g['jeito'] for g in G} >= {'letra', 'acento', 'some'}, 'vários jeitos de estragar (%s)' % sorted({g['jeito'] for g in G}))
v(all(g['troca']['de'] != "'Câmbio'" for g in G), 'texto que aparece 2 vezes no app nunca é usado (estragaria o lugar errado)')
W2 = tempfile.mkdtemp(); open(os.path.join(W2, 'app.js'), 'w').write("tela('Ajustes',['Impressora','Sons e avisos']);tela('Dinheiro',['Cotações e trocas'])")
f3 = E.roda(W2, tempfile.mkdtemp(), abre_ap, ['Ajustes', 'Dinheiro'], ir_ap, ler_ap, log=lambda t: None)
v('ACERTEI' in f3, 'sem exercício pedido, ele inventa um do app de hoje e acha (%s)' % f3[:80])
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
