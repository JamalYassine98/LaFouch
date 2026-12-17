# Filma a Central Stella no ritmo REAL da aula (uma pergunta a cada 2,9 s; a correção chega e a pergunta seguinte vem ~0,1 s depois)
# uso: python3 filma.py <www> <porta> <saida> hoje|prop [quadros de teste: 0,50,118…]
import sys, os, json, subprocess
R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW, PORTA, SAIDA, MODO = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
SO = set(int(x) for x in sys.argv[5].split(',')) if len(sys.argv) > 5 else None
L = json.load(open('/home/claude/lafouch/work/esbocos/mapa-unico/stella-estudando/linhas-da-aula-real-16-12.json'))
AULA = 'Escrever a fala do cliente do jeito certo'; FPS = 24
# o roteiro, quadro a quadro: (fase, k = quantas perguntas já chegaram, letras)
ROT = [('livre0', 0, 0)] * 48
for k in (1, 2, 3, 4):
    N = len(L[k - 1]['f'])
    ROT += [('pergunta', k, min(N, t)) for t in range(67)] + [('resposta', k, N)] * 3
ROT += [('fim', 4, 0)] * 60
esboco.serve(WWW, PORTA); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]; os.makedirs(SAIDA, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA; E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.add_style_tag(content='*{animation:none!important}')
    pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(600)
    relogio = {}; ant = ['']; trocas = []
    POE = """async ([o, sel, t]) => { window.__stellaEsboco(o); await new Promise(r => setTimeout(r, 0));
      let v = null; for (let i = 0; i < 80 && !(v = document.querySelector(sel)) ; i++) await new Promise(r => setTimeout(r, 50));
      if (!v) return 'sem vídeo';
      for (let i = 0; i < 80 && v.readyState < 2; i++) await new Promise(r => setTimeout(r, 50));
      v.pause(); const alvo = t % (v.duration || 5);
      if (Math.abs(v.currentTime - alvo) > 0.001) { await new Promise(r => { v.addEventListener('seeked', r, { once: true }); v.currentTime = alvo; setTimeout(r, 1500); }); }
      const cam = document.querySelector('.stCam').getBoundingClientRect();
      return [v.getAttribute('data-cena') || v.getAttribute('src'), Math.round(cam.left), Math.round(cam.top), Math.round(cam.width), Math.round(cam.height), document.querySelectorAll('.stPalco video').length]; }"""
    for n, (fase, k, letras) in enumerate(ROT):
        ls = L[:k]; em_aula = fase in ('pergunta', 'resposta'); feitas = k - 1 if fase == 'pergunta' else k
        linhas = [{'i': i, 'f': x['f'], 'r': (x['r'] if (i < k - 1 or fase != 'pergunta') else ''), 'g': x['g'], 'c': (x['c'] if (i < k - 1 or fase != 'pergunta') else False)} for i, x in enumerate(ls)]
        e = {'aula': AULA, 'materia': 'lingua-real', 'total': 100, 'feitas': feitas, 'certas': sum(1 for x in ls[:feitas] if x['c']), 'linhas': linhas, 'fase': 'fim' if fase == 'fim' else fase if em_aula else '', 'letras': letras} if k else None
        livre = 'rezando' if fase == 'fim' else 'desenhando'
        cena = ('anotando' if (MODO == 'prop' or fase == 'pergunta') else 'olhando') if em_aula else livre   # a cena que cada versão mostra
        if cena != ant[0]:
            trocas.append(n); ant[0] = cena
            if MODO == 'hoje': relogio[cena] = 0   # hoje o vídeo nasce de novo a cada troca: recomeça do zero
        t = relogio.get(cena, 0) / FPS; relogio[cena] = relogio.get(cena, 0) + 1
        if SO is not None and n not in SO: continue
        r = pg.evaluate(POE, [{'pc': True, 'livre': livre, 'estudo': e}, ('.stPalco video.on[data-cena="%s"]' % cena) if MODO == 'prop' else '.stPalco video', t])
        pg.screenshot(path='%s/q%04d.jpg' % (SAIDA, n), type='jpeg', quality=92)
        if SO is not None or n % 60 == 0: print(n, fase, k, cena, r, flush=True)
    json.dump({'trocas': trocas, 'n': len(ROT)}, open(SAIDA + '/roteiro.json', 'w'))
    print('quadros', len(ROT), 'trocas', trocas, 'erros', E[:3]); b.close()
subprocess.run(['fuser', '-k', '%d/tcp' % PORTA], capture_output=True)
