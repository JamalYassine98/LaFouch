# Fotografa os estados da Central Stella (o que ela faz agora): python3 fotos.py <www> <porta> <saida> hoje|prop
import sys, os, json, subprocess
R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW, PORTA, SAIDA, MODO = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
A = 'Prova: qual é a situação'
BOL = [['Português', 99], ['Espanhol', 99], ['Língua certa', 95], ['Língua real', 74], ['Contexto', 85], ['Montar a frase', 99], ['Limites', 93], ['Situação', 79]]
P = [('minha vista cansou', '1', '0', 'pergunta se precisa de exame recente', 'nenhum livro serve', False),
     ('modelos transparentes por favor', '6', '6', 'procura armação transparente', 'procura armação transparente', True),
     ('era pra minha irmã, mandei pro nome errado', '3', '3', 'quer cancelar porque pediu o presente para a pessoa errada', 'quer cancelar porque pediu o presente para a pessoa errada', True),
     ('a lente ficou arranhada', '4', '0', 'cliente está arrependido', 'nenhum livro serve', False)]
nome = MODO == 'prop'
def est(feitas, certas, ks, fase='resposta', letras=99, **mais):
    L = [{'i': 60 + n, 'f': P[k][0], 'r': P[k][3 if nome else 1], 'g': P[k][4 if nome else 2], 'c': P[k][5]} for n, k in enumerate(ks)]
    o = {'pc': True, 'livre': 'rezando', 'estudo': dict({'aula': A, 'faz': 'prova', 'total': 300, 'feitas': feitas, 'certas': certas, 'fase': fase, 'linhas': L, 'letras': letras}, **mais)}
    if nome:
        o['boletim'] = BOL; import random; R = random.Random(7); m = ['1'] * certas + ['0'] * (feitas - certas); R.shuffle(m); m[-1] = '1' if L[-1]['c'] else '0'; o['estudo']['marcas'] = ''.join(m)
    return o
E = [('1-pergunta', 'anotando', est(61, 46, [0, 1], 'pergunta', 17)), ('2-acertou', 'anotando', est(62, 47, [0, 1])), ('3-errou', 'anotando', est(64, 48, [2, 3])), ('4-comprida', 'anotando', est(63, 48, [1, 2])),
     ('5-livre', 'rezando', dict(est(300, 237, [2, 3], 'fim'), livre='rezando'))]
MODO = 'prop'
esboco.serve(WWW, PORTA); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]; os.makedirs(SAIDA, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.add_style_tag(content='*{animation:none!important}')
    pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(600)
    POE = """async ([o, sel]) => { window.__stellaEsboco(o); await new Promise(r => setTimeout(r, 0));
      let v = null; for (let i = 0; i < 80 && !(v = document.querySelector(sel)) ; i++) await new Promise(r => setTimeout(r, 50));
      if (!v) return 'sem vídeo';
      for (let i = 0; i < 80 && v.readyState < 2; i++) await new Promise(r => setTimeout(r, 50));
      v.pause(); await new Promise(r => { v.addEventListener('seeked', r, { once: true }); v.currentTime = 1.2; setTimeout(r, 1500); });
      const t = document.querySelector('.stTela'); return [v.getAttribute('data-cena') || v.getAttribute('src'), Math.round(t.getBoundingClientRect().bottom), t.innerText.replace(/\\n+/g, ' | ').slice(0, 160)]; }"""
    for nome, cena, o in E:
        r = pg.evaluate(POE, [o, ('.stPalco video.on[data-cena="%s"]' % cena) if MODO == 'prop' else '.stPalco video'])
        pg.wait_for_timeout(250); pg.screenshot(path='%s/%s.jpg' % (SAIDA, nome), type='jpeg', quality=92); print(nome, r, flush=True)
    print('erros', ER[:3]); b.close()
subprocess.run(['fuser', '-k', '%d/tcp' % PORTA], capture_output=True)
