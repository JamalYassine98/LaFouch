import sys, os
sys.path[:0] = ['/home/claude/lafouch/work/kit', '/home/claude/lafouch/work/stella/robos/argus/motor']
import kit, esboco, retrato, compara
from playwright.sync_api import sync_playwright
B = open('/home/claude/lafouch/work/esbocos/teste-ao-vivo/base.txt').read().strip()   # v643 (ad2e36feb), refeito 03/12
hoje = esboco._monta('/tmp/argus_tv_hoje', B)
prop = esboco.prepara('teste-ao-vivo', base=B)
esboco.serve(hoje, 8841); esboco.serve(prop, 8842)
NUV = "()=>{const S=__LF.S;S.nuvem=Object.assign({},S.nuvem||{},{rt:'teste',u:'dono@lafouch.com',ok:1});}"
def abre(pw, porta, esc, host='lafouch-teste'):
    b = pw.chromium.launch(executable_path=kit.sim.EXE, args=kit.sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = kit.sim.contexto(b, 407, 832, toque=True, dpr=2, lingua='pt-BR', escuro=esc, sem_trabalhador=True)
    c.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('http://localhost', 'http://127.', 'http://lafouch-teste', 'data:')) else r.abort())
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    import abrir; c.add_init_script(abrir.js('base')); c.add_init_script(abrir.relogio(None) if False else '')
    pg = c.new_page(); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.goto('http://%s:%d/index.html#test' % (host, porta)); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1200); pg.evaluate(NUV); pg.wait_for_timeout(300)
    return b, pg, E
def aj(pg):
    pg.evaluate("()=>__LF.ACT.view('ajustes')"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{const r=document.querySelector('[data-k=tv]')||document.querySelector('[data-k=upd]');r&&r.scrollIntoView({block:'center'})}"); pg.wait_for_timeout(400)
T = {}
with sync_playwright() as pw:
    for esc in (True,):   # app só escuro (dono 02/12 12:02)
        t = 'escuro' if esc else 'claro'
        b, pg, E = abre(pw, 8841, esc); aj(pg); pg.evaluate('()=>scrollTo(0,0)'); H = pg.evaluate(retrato.COLETA); aj(pg); pg.screenshot(path='/tmp/eb/tv_hoje_aj_%s.png' % t); T['hoje', t] = E; b.close()
        b, pg, E = abre(pw, 8842, esc); aj(pg); pg.evaluate('()=>scrollTo(0,0)'); P = pg.evaluate(retrato.COLETA); T['dif', t] = [str(d)[:150] for d in compara.compara(H, P)]; aj(pg); pg.screenshot(path='/tmp/eb/tv_1_aj_%s.png' % t)
        pg.evaluate("()=>__LF.ACT.tvTeste()"); pg.wait_for_timeout(900); pg.screenshot(path='/tmp/eb/tv_2_codigo_%s.png' % t)
        cod = pg.evaluate("()=>document.querySelector('.tvCod').textContent")
        pg.evaluate("()=>window.__tvEsboco({estado:'testando',passo:12,total:30,agora:'Pedidos online'})"); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/eb/tv_3_testando_%s.png' % t)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(900); pg.screenshot(path='/tmp/eb/tv_4_faixa_%s.png' % t)
        pg.evaluate("()=>window.__tvEsboco({estado:'terminado',difs:2})"); pg.evaluate("()=>__LF.ACT.tvTeste && document.getElementById('canalFaixa')"); pg.wait_for_timeout(300)
        pg.evaluate("()=>{window.__tvEsboco({estado:'terminado',difs:2});}"); pg.evaluate("()=>__LF.ACT.view('ajustes')"); pg.wait_for_timeout(700)
        # janela do fim (aberta pelo toque na linha, sem gerar código novo: o estado já é 'terminado' e o toque abre a janela do fim)
        pg.evaluate("()=>{const r=document.querySelector('[data-k=tv] .ajR');r&&r.scrollIntoView({block:'center'})}"); pg.wait_for_timeout(300)
        pg.screenshot(path='/tmp/eb/tv_5_aj_fim_%s.png' % t)
        T['prop', t] = (E, cod, pg.evaluate("()=>[!!document.querySelector('[data-k=tv]'), (document.getElementById('canalFaixa')||{}).textContent]"))
        b.close()
        # o app OFICIAL (localhost) nunca mostra a linha
        b, pg, E = abre(pw, 8842, esc, host='localhost'); aj(pg); T['oficial', t] = (E, pg.evaluate("()=>[!!document.querySelector('[data-k=tv]'), typeof __LF.ACT.tvTeste, !!document.getElementById('canalFaixa')]")); b.close()
for k, v in T.items():
    if k[0] == 'dif': print(k, len(v)); [print('   ', x) for x in v]
    else: print(k, v)
