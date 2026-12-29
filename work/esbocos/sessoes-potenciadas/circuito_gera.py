# O CIRCUITO DA STELLA: monta circuito.html (a página do artefato "O circuito da Stella") e, com --png, circuito.png. Um lugar só: mudou o sistema, muda AQUI.
#   quadros.py   o que cada peça faz por dentro, em fluxograma: o caminho, a decisão e a volta, nunca uma lista. 'unico' é o circuito inteiro
#   quadro.py    como se desenha, e a conferência que não deixa sair ponta solta · rotas.mjs as linhas (libavoid-js: npm i libavoid-js, e LIBAVOID=<a pasta dele>)
#   circuito.css · circuito.js   a página: arrastar, aproximar, abrir por dentro, voltar e ver junto
# O desenho de antes (a placa com as listas por dentro) e a história dele: work/obsoletos/circuito-antigo-25-12.
#   python3 circuito_gera.py [--png]
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import quadro
from quadros import QUADROS, GRUPOS, JA_DITO, DECIDE, FALTA
le = lambda n: open(os.path.join(AQUI, n), encoding='utf-8').read()


def falta(por=4):
    """☐ O QUE AINDA FALTA: ninguém escreve aqui. Sai das peças tracejadas e vermelhas de cada quadro — feito lá, some daqui — e tocar numa leva a ela. No circuito, a que abre outro
    quadro é contada lá; a que repete outra não conta duas vezes (quadros.JA_DITO); a que espera uma palavra do senhor vem primeiro e marcada (quadros.DECIDE)"""
    P, G, L, n = {}, [], [], 0; de = [k for _, Q in GRUPOS for k in Q]; assert sorted(de) == sorted(QUADROS), 'todo quadro é de um grupo, e de um só: %s' % (set(QUADROS) ^ set(de))
    for g, (nome, Q) in enumerate(GRUPOS):
        I = sorted(((k, i, p) for k in Q for i, p in QUADROS[k]['pecas'].items() if (p[6].get('falta') or p[2] == quadro.VERMELHO) and i not in JA_DITO.get(k, ()) and not (k == 'unico' and p[5])), key=lambda x: x[1] not in DECIDE.get(x[0], ()))
        n += len(I); nossas = sum(i in DECIDE.get(k, ()) for k, i, _ in I); P['g%d' % g] = (0, '%d.0' % g, quadro.OURO, nome, ('%d coisas' % len(I),) + (('◉ %d com o senhor' % nossas,) if nossas else ()), '', {'comeco': True})
        for j, (k, i, p) in enumerate(I):
            P[k + '.' + i] = (1 + j % por, '%d.%d' % (g, j // por), p[2], ('◉ ' if i in DECIDE.get(k, ()) else '') + p[3], p[4], k, {'falta': p[6].get('falta'), 'fim': True, 'onde': p[6].get('onde', '')}); G.append(('g%d' % g, k + '.' + i, '', FALTA))
        L += [('%d.%d' % (g, r), 40 if r else 80) for r in range((len(I) + por - 1) // por)]
    return {'titulo': '☐ O QUE AINDA FALTA · %d coisas' % n, 'ilhas': True, 'passo': 390, 'col': 300, 'diz': ['tracejada = falta fazer  ·  vermelho = a mudar  ·  ◉ = espera uma palavra do senhor  ·  toque numa: ela mostra onde fica'], 'linhas': L, 'pecas': P, 'ligacoes': G}


for k, q in QUADROS.items():   # a ficha do robô é o lugar de verdade: mudou, o quadro dele é revisto e ganha a marca nova
    if q.get('ficha'):
        r, m = q['ficha']; agora = hashlib.sha1(open(os.path.join(AQUI, '..', '..', 'stella', 'robos', r, 'identidade', 'PERSONALIDADE-%s.md' % r.upper()), 'rb').read()).hexdigest()[:8]
        assert agora == m, 'a ficha do %s mudou (%s, e o quadro "%s" foi feito com a %s): reveja o quadro em quadros.py' % (r, agora, k, m)
TODOS = dict(QUADROS, falta=falta()); EXISTE = set(TODOS); LEVA = {p[5] for q in TODOS.values() for p in q['pecas'].values()}
assert not (EXISTE - LEVA - {'cerebro', 'falta'}), 'quadro que nenhuma peça abre: %s' % sorted(EXISTE - LEVA - {'cerebro', 'falta'})
D = json.dumps({k: quadro.desenha(k, q, EXISTE) for k, q in TODOS.items()}, ensure_ascii=False).replace('</', '<\\/')
SETAS = ''.join('<marker id="%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="%s"/></marker>' % (i, c) for c, i in quadro.SETA.items())
PAGINA = '''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>O circuito da Stella</title>
<meta name="claude:search" content="Um mapa escuro, em estilo de placa de circuito, de como um sistema de robôs assistentes funciona: as pessoas, a memória, a escola, quem pensa, o PC, a nuvem e o caminho de uma frase, tudo ligado num desenho só, que se arrasta e se aproxima. Tocar numa peça abre o fluxograma dela por dentro, com o que já funciona e o que falta. Também chamado de diagrama de arquitetura ou mapa do sistema.">
<style>''' + le('circuito.css') + '''</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#0e1620" stroke-width="1"/></pattern><linearGradient id="chip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b232e"/><stop offset="1" stop-color="#0d1218"/></linearGradient>''' + SETAS + '''</defs></svg>
<div id="barra"><button type="button" id="volta" hidden>‹ O cérebro</button><button type="button" id="todas">Todas as peças ›</button><button type="button" id="falta">O que ainda falta ›</button></div>
<div id="mesa"></div>
<div class="bot"><button type="button" data-f="0">Inteiro</button><button type="button" data-f=".67" aria-label="Afastar">−</button><button type="button" data-f="1.5" aria-label="Aproximar">+</button></div>
<div id="junto" hidden>● vendo junto</div>
<script>
var D = ''' + D + ';\n' + le('circuito.js') + '''</script></body></html>'''
open(os.path.join(AQUI, 'circuito.html'), 'w', encoding='utf-8').write(PAGINA)
if '--png' in sys.argv:   # o circuito inteiro, numa foto
    import subprocess
    subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1.5});await p.goto('file://%s');const v=await p.evaluate(()=>[LG,AL]);await p.setViewportSize({width:v[0],height:v[1]});await p.addStyleTag({content:'.bot,#barra{display:none!important} #mesa{inset:0!important}'});await p.evaluate(()=>inteiro());await p.waitForTimeout(400);await p.screenshot({path:'%s'});await b.close();})()" % (os.path.join(AQUI, 'circuito.html'), os.path.join(AQUI, 'circuito.png'))], check=True)
print('ok: %d fluxogramas, %d peças' % (len(TODOS), sum(len(q['pecas']) for q in TODOS.values())))
