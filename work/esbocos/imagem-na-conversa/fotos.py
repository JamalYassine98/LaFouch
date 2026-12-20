# Fotografa o esboço "o robô manda uma imagem na conversa" (v751): python3 fotos.py <saida>
# A cópia do app de verdade (a base) + mudanca.patch (só o gancho de esboço que põe a imagem no lugar da que viria da nuvem).
import sys, os, subprocess, base64
AQUI = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
SAIDA = sys.argv[1]; os.makedirs(SAIDA, exist_ok=True); BASE = open(AQUI + '/base.txt').read().strip()
IMG = 'data:image/jpeg;base64,' + base64.b64encode(open('/tmp/circ_mini.jpg', 'rb').read()).decode()
H = lambda m: '2026-12-20T18:%02d:00.000Z' % m; C = 'stellaFotos/r-argus-1220-150200-001.jpg'
PEDE = {'de': 'dono', 'em': H(2), 'texto': 'Argus, me passa o circuito da Stella'}
HOJE = [PEDE, {'de': 'argus', 'em': H(3), 'texto': 'Entendido, senhor. Daqui eu não consigo mostrar essa imagem na tela do senhor; ela está no PC, na pasta do projeto.'}]
COM = [PEDE, {'de': 'argus', 'em': H(3), 'texto': 'Aqui está o circuito da Stella, senhor.', 'fotoNuvem': C}]
STE = [{'de': 'dono', 'em': H(2), 'texto': 'Stella, me mostra o circuito'}, {'de': 'stella', 'em': H(3), 'texto': 'Aqui está, senhor.', 'fotoNuvem': C}]
def roda(passos):
    www = esboco._monta('/tmp/imgconv_prop', BASE, AQUI + '/mudanca.patch'); esboco.serve(www, 8876); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:8876/'; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(700)
        for foto, conversa, img, faz in passos:
            pg.evaluate("([L,c,u])=>{ if (u!==undefined) window.__chatFotoEsboco(c,u); window.__chatEsboco(L); }", [conversa, C, img]); pg.wait_for_timeout(900)
            for sel in faz: pg.click(sel); pg.wait_for_timeout(700)
            pg.screenshot(path='%s/%s.jpg' % (SAIDA, foto), type='jpeg', quality=92); print(foto, flush=True)
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        print('erros', ER[:3]); b.close()
    subprocess.run(['fuser', '-k', '8876/tcp'], capture_output=True)
roda([('0-hoje', HOJE, IMG, []), ('1-o-argus-manda', COM, IMG, []), ('3-a-stella-manda', STE, IMG, []), ('4-carregando', COM, '', []), ('5-nao-carregou', COM, None, []), ('2-tocar-amplia', COM, IMG, ['.cvFt'])])   # o ampliar por último (ele fica aberto)
