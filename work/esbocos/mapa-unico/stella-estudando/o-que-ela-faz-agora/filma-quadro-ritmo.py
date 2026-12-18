# Filma a Central Stella recebendo os passos de uma prova NO TEMPO DE VERDADE do PC (a resposta chega e, no mesmo instante, a pergunta seguinte):
#   python3 filma-quadro-ritmo.py <www> <porta> <saida> <segundos>
# <www> = o app montado (o de HOJE, v739, ou o da PROPOSTA: mudanca-quadro-no-mesmo-ritmo.patch). Os passos entram pela MESMA porta do canal
# (stChegou, pelo gancho de teste __stellaChegou). As perguntas e respostas são reais (aulas de 15–18/12, matéria "qual é a situação").
import sys, os, json, time, subprocess
R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW, PORTA, SAIDA, SEG = sys.argv[1], int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
A = 'Prova: qual é a situação'
BOL = [['Português', 99], ['Espanhol', 99], ['Língua certa', 95], ['Língua real', 74], ['Contexto', 85], ['Montar a frase', 99], ['Limites', 93], ['Situação', 79]]
P = [('modelos transparentes por favor', 'procura armação transparente', 'procura armação transparente', True),
     ('proteção pra tela', 'nenhum livro serve', 'procura lente com filtro de luz azul', False),
     ('era pra minha irmã, mandei pro nome errado', 'quer cancelar porque pediu o presente para a pessoa errada', 'quer cancelar porque pediu o presente para a pessoa errada', True)]
CADA = 3.0   # segundos por pergunta no PC (medido em 18/12: 3,0 s); a pergunta seguinte chega 0,05 s depois da resposta
EV = []; feitas, certas = 61, 46
for k, (f, r, g, c) in enumerate(P):
    EV.append((0.6 + k * CADA, {'aula': A, 'faz': 'prova', 'total': 300, 'feitas': feitas, 'certas': certas, 'fase': 'pergunta', 'f': f}))
    feitas += 1; certas += c
    EV.append((0.6 + (k + 1) * CADA - 0.05, {'aula': A, 'faz': 'prova', 'total': 300, 'feitas': feitas, 'certas': certas, 'fase': 'resposta', 'f': f, 'r': r, 'g': g, 'c': c}))
esboco.serve(WWW, PORTA); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]; os.makedirs(SAIDA, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(600)
    pg.evaluate("o=>window.__stellaEsboco(o)", {'pc': True, 'livre': 'rezando', 'estudo': None, 'boletim': BOL}); pg.wait_for_timeout(1500)
    pg.evaluate("E => E.forEach(x => setTimeout(() => window.__stellaChegou(x[1]), x[0] * 1000))", EV)
    t0 = time.time(); T = []
    while time.time() - t0 < SEG:
        t = time.time() - t0; pg.screenshot(path='%s/q%04d.jpg' % (SAIDA, len(T)), type='jpeg', quality=88); T.append(t)
    json.dump(T, open(SAIDA + '/tempos.json', 'w')); print(len(T), 'quadros em', round(T[-1], 1), 's ·', ER[:3]); b.close()
subprocess.run(['fuser', '-k', '%d/tcp' % PORTA], capture_output=True)
