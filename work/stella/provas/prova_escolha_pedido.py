# PROVA · CONFERÊNCIA INTELIGENTE · PARTE 2 — A ESCOLHA PELO PEDIDO (liberada pelo dono 08/12). Um mapa de mentira (3 telas + o
# núcleo que roda em todas), mudanças de mentira e um repositório git de mentira para o diff. Nada do app de verdade é tocado.
import os, sys, tempfile, subprocess
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); import escolha
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
NUC = list(range(1, 11))   # o núcleo: as linhas 1–10 de nucleo.js rodam em todas
M = {'commit': 'base', 'telas': {
    'app-inicio': {'tela': 'Início', 'js': {'nucleo.js': NUC, 'inicio.js': [1, 2, 3]}, 'css': [1, 2]},
    'app-pecas': {'tela': 'Peças', 'js': {'nucleo.js': NUC, 'pecas.js': [5, 6, 7]}, 'css': [1, 20]},
    'app-cambio': {'tela': 'Câmbio', 'js': {'nucleo.js': NUC, 'cambio.js': [1, 2], 'pecas.js': [7]}, 'css': [1, 30]},
    'app-a': {'tela': 'A', 'js': {'nucleo.js': NUC}, 'css': [1]}, 'app-b': {'tela': 'B', 'js': {'nucleo.js': NUC}, 'css': [1]},
    'app-c': {'tela': 'C', 'js': {'nucleo.js': NUC}, 'css': [1]}}}
r = escolha.pelo_pedido(['Peças'], M, {'src/pecas.js': [5]})
caso('mexeu só na tela pedida: confere ela + o Início, sem aviso', r['completa'] is None and r['telas'] == ['Início', 'Peças'] and r['alem'] == [], r)
r = escolha.pelo_pedido(['Peças'], M, {'src/pecas.js': [7]})
caso('a linha também roda no Câmbio: o Câmbio entra e o Argus avisa "mexeu além do pedido"', r['alem'] == ['Câmbio'] and 'Câmbio' in r['telas'], r)
r = escolha.pelo_pedido(['Peças'], M, {'src/nucleo.js': [3]})
caso('mexeu no núcleo (todas as telas): pede a COMPLETA', r['completa'] and 'quase todas' in r['completa'], r)
r = escolha.pelo_pedido(['Câmbio'], M, {'www/style.css': [30]})
caso('CSS de uma tela só: só ela (+ o Início)', r['completa'] is None and r['telas'] == ['Câmbio', 'Início'], r)
caso('sem mapa (nenhuma completa antes): pede a COMPLETA', 'mapa' in (escolha.pelo_pedido(['Peças'], None, {})['completa'] or ''))
caso('o pedido não diz as telas: pede a COMPLETA', 'não diz' in (escolha.pelo_pedido([], M, {})['completa'] or ''))
caso('arquivo novo: pede a COMPLETA', 'novo' in (escolha.pelo_pedido(['Peças'], M, {}, novos=['src/x.js'])['completa'] or ''))
caso('arquivo fora do mapa: pede a COMPLETA', 'fora do mapa' in (escolha.pelo_pedido(['Peças'], M, {'src/outro.js': [1]})['completa'] or ''))
caso('o build mudou de verdade: pede a COMPLETA', 'build' in (escolha.pelo_pedido(['Peças'], M, {}, build=['build.js'])['completa'] or ''))
# o diff de verdade, num repositório de mentira
G = tempfile.mkdtemp(); run = lambda *a: subprocess.run(['git', *a], cwd=G, capture_output=True, text=True, check=True)
run('init', '-q'); run('config', 'user.email', 'p@p'); run('config', 'user.name', 'p')
os.makedirs(os.path.join(G, 'src')); os.makedirs(os.path.join(G, 'www'))
open(os.path.join(G, 'src', 'pecas.js'), 'w').write('\n'.join('l%d' % i for i in range(1, 11)) + '\n')
open(os.path.join(G, 'www', 'sw.js'), 'w').write("const V='lafouch-v667';\nself.x=1;\n")
run('add', '-A'); run('commit', '-qm', 'base'); base = run('rev-parse', 'HEAD').stdout.strip()
open(os.path.join(G, 'src', 'pecas.js'), 'w').write('\n'.join(('MUDOU' if i == 6 else 'l%d' % i) for i in range(1, 11)) + '\n')
open(os.path.join(G, 'www', 'sw.js'), 'w').write("const V='lafouch-v668';\nself.x=1;\n")
run('commit', '-qam', 'mudou')
lin, novos, build = escolha.mexidas(base, G)
caso('o diff acha a linha mexida (pecas.js:6) e o número da versão no sw.js NÃO conta como build mudado', lin == {'src/pecas.js': [6]} and not novos and not build, (lin, novos, build))
open(os.path.join(G, 'www', 'sw.js'), 'w').write("const V='lafouch-v668';\nself.x=2;\n"); run('commit', '-qam', 'sw de verdade')
caso('o sw.js mudou de verdade: conta', escolha.mexidas(base, G)[2] == ['www/sw.js'])
F = tempfile.mkdtemp(); open(os.path.join(F, '140-x.md'), 'w').write('implementar\nTelas: Peças, Câmbio\n')
caso('o pedido lê a linha "Telas:" do item da Fila', escolha.telas_do_pedido('140-x', F) == ['Peças', 'Câmbio'])
src = open(L + '/work/stella/robos/argus/setor_app/porta.py', encoding='utf-8').read()
caso('a porta usa a escolha SÓ na rápida com pedido, e nunca dá FALHA por ela (aviso ou ok)',
     "if pedido is not None and not completa:" in src and "'aviso' if E['alem'] else 'ok'" in src and "'FALHA'" not in src.split('PARTE 2 (dono 08/12)')[1].split('with RD.bloco')[0])
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
