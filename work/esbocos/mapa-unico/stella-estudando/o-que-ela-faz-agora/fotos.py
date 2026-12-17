# Fotografa os estados da Central Stella (o que ela faz agora): python3 fotos.py <www> <porta> <saida> hoje|prop
import sys, os, json, subprocess
R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW, PORTA, SAIDA, MODO = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
L = json.load(open('/home/claude/lafouch/work/esbocos/mapa-unico/stella-estudando/linhas-da-aula-real-16-12.json'))
def lin(k, aberta=True):   # as k primeiras linhas; a última ainda sem resposta se aberta
    return [{'i': i, 'f': x['f'], 'r': '' if (aberta and i == k - 1) else x['r'], 'g': x['g'], 'c': False if (aberta and i == k - 1) else x['c']} for i, x in enumerate(L[:k])]
errou = next(i for i, x in enumerate(L) if not x['c']) + 1
A = 'Escrever a fala do cliente do jeito certo'
if MODO == 'hoje':
    E = [('h1-treino', 'desenhando', {'pc': True, 'livre': 'desenhando', 'estudo': {'aula': A, 'materia': 'lingua-real', 'total': 100, 'feitas': 100, 'certas': 78, 'fase': 'fim', 'linhas': [], 'letras': 0}}),
         ('h2-parada', 'olhando', {'pc': True, 'livre': 'rezando', 'estudo': {'aula': A, 'materia': 'lingua-real', 'total': 100, 'feitas': 3, 'certas': 2, 'fase': 'resposta', 'linhas': lin(3, False), 'letras': 99}})]
else:
    E = [('p1-aula', 'anotando', {'pc': True, 'livre': 'rezando', 'estudo': {'aula': A, 'faz': 'aula', 'total': 100, 'feitas': 2, 'certas': 2, 'fase': 'pergunta', 'linhas': lin(3), 'letras': 14}}),
         ('p2-correcao', 'olhando', {'pc': True, 'livre': 'rezando', 'estudo': {'aula': A, 'faz': 'correcao', 'total': 100, 'feitas': errou, 'certas': sum(1 for x in L[:errou] if x['c']), 'fase': 'resposta', 'linhas': lin(errou, False), 'letras': 99}}),
         ('p3-prova', 'anotando', {'pc': True, 'livre': 'rezando', 'estudo': {'aula': 'Prova: entender a situação', 'faz': 'prova', 'total': 300, 'feitas': 120, 'certas': None, 'fase': '', 'linhas': [], 'letras': 0}}),
         ('p4-treino', 'anotando', {'pc': True, 'livre': 'rezando', 'estudo': {'aula': 'Treino: entender a situação', 'faz': 'treino', 'total': 92, 'feitas': 37, 'certas': None, 'fase': '', 'linhas': [], 'letras': 0}}),
         ('p5-parou', 'rezando', {'pc': True, 'livre': 'rezando', 'estudo': {'aula': 'Treino: entender a situação', 'faz': 'treino', 'total': 92, 'feitas': 37, 'certas': None, 'fase': 'fim', 'linhas': [], 'letras': 0}}),
         ('p6-desligado', 'dormindo', {'pc': False, 'livre': 'rezando', 'estudo': {'aula': 'Treino: entender a situação', 'faz': 'treino', 'total': 92, 'feitas': 92, 'certas': None, 'fase': 'fim', 'linhas': [], 'letras': 0}})]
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
