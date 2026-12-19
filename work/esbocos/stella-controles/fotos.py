# Fotografa o esboço "os controles da Stella" (a Central Stella, v745): python3 fotos.py <saida>
# Monta DUAS cópias do app de verdade (hoje = a base; proposta = a base + mudanca.patch) e fotografa: a Central hoje × proposta e a janela
# nos estados dela (parado · estudando · pausado · PC desligado · a confirmação do cancelar). O estado vem de window.__stellaEsboco (só em #test).
import sys, os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
SAIDA = sys.argv[1]; os.makedirs(SAIDA, exist_ok=True); BASE = open(AQUI + '/base.txt').read().strip()
BOL = [['Português', 99], ['Espanhol', 99], ['Língua certa', 95], ['Língua real', 74], ['Contexto', 85], ['Montar a frase', 99], ['Limites', 93], ['Situação', 79]]
def est(pc=True, **ctl): return {'pc': pc, 'livre': 'lendo', 'estudo': None, 'boletim': BOL, 'ctl': dict({'anim': True, 'voz': False, 'estudo': 'parado', 'folha': 12, 'feitas': 0, 'total': 0}, **ctl)}
def roda(nome, www, porta, passos):
    esboco.serve(www, porta); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(700)
        for foto, o, faz in passos:
            pg.evaluate("o=>{window.__stellaEsboco(o)}", o); pg.wait_for_timeout(500)
            for sel in faz: pg.click(sel); pg.wait_for_timeout(500)
            pg.wait_for_timeout(400); pg.screenshot(path='%s/%s-%s.jpg' % (SAIDA, nome, foto), type='jpeg', quality=92)
            print(nome, foto, pg.evaluate("()=>{const j=document.querySelector('.stCtlJn,.lfCf');return j?j.innerText.replace(/\\n+/g,' | ').slice(0,200):'(sem janela)'}"), flush=True)
            pg.keyboard.press('Escape'); pg.wait_for_timeout(300); pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        print(nome, 'erros', ER[:3]); b.close()
    subprocess.run(['fuser', '-k', '%d/tcp' % porta], capture_output=True)
hoje = esboco._monta('/tmp/stctl_hoje', BASE); prop = esboco._monta('/tmp/stctl_prop', BASE, AQUI + '/mudanca.patch')
B = '[data-act="stCtl"]'
roda('hoje', hoje, 8871, [('1-central', est(), [])])
roda('prop', prop, 8872, [('1-central', est(), []), ('2-parado', est(), [B]), ('3-estudando', est(estudo='estudando', feitas=5, total=12), [B]), ('4-pausado', est(estudo='pausado', feitas=5, total=12, anim=False), [B]),
                          ('5-pc-desligado', est(pc=False), [B]), ('6-cancelar', est(estudo='estudando', feitas=5, total=12), [B, '[data-act="stCancela"]']), ('7-nada-na-folha', est(folha=0), [B]),
                          ('8-iniciando', est(pede='iniciar'), [B]), ('9-ligando-as-vozes', est(pede='voz'), [B])])
# a ALTERNATIVA da confirmação (uma janela de cada vez: a pergunta dentro da mesma janela) — só para o dono escolher vendo
roda('alt', prop, 8873, [('6-cancelar-na-mesma-janela', est(estudo='estudando', feitas=5, total=12, confirma=True), [B])])
