# ESBOCO 02/12 — "Esboços no celular" (só no LaFouch Teste): Hoje × Proposta. O app abre em http://lafouch-teste:<porta>/ (o mesmo
# nome que a casca do APK de teste usa) para o canal dizer "teste"; a lista e o esboço.json vêm por rota (os do GitHub, na versão real).
import sys, os, json
sys.path.insert(0, '/home/claude/lafouch/work/stella/robos/argus/motor'); sys.path.insert(0, '/home/claude/lafouch/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
H = esboco._monta('/tmp/argus_esb_cel_hoje', '8a8d09740') if not os.path.exists('/tmp/argus_esb_cel_hoje/www') else '/tmp/argus_esb_cel_hoje/www'
P = esboco.prepara('esboco-no-celular'); esboco.serve(H, 8871); esboco.serve(P, 8872)
LISTA = [{'id': 'mesa-lab', 'nome': 'Mesa de comando', 'desde': '02/12', 'onde': 'Stella'},
         {'id': 'backup-janela', 'nome': 'Arquivo de backup em linhas', 'desde': '29/11', 'onde': 'Ajustes › Cópias e nuvem'},
         {'id': 'gerenciar-grupo', 'nome': 'Gerenciar grupo sem seta', 'desde': '29/11', 'onde': 'Peças'}]
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw, porta, esb=None):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/teste/esbocos/lista.json', lambda r: r.fulfill(json=LISTA))
    c.route('**/esboco.json', (lambda r: r.fulfill(json=esb)) if esb else (lambda r: r.fulfill(status=404, body='')))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")   # sem a abertura animada nas fotos
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.goto(base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1500)
    return b, pg
CEN = {'hoje_inicio': (8871, None, [('v', 'inicio')]),
       'inicio': (8872, None, [('v', 'inicio')]),
       'lista': (8872, None, [('v', 'esbocos')]),
       'aberto': (8872, LISTA[1], [('v', 'ajustes')]),
       'decidir': (8872, LISTA[1], [('v', 'ajustes'), ('act', 'esbDecide')]),
       'ajuste': (8872, LISTA[1], [('v', 'ajustes'), ('act', 'esbDecide'), ('id', 'esbAj')]),
       'aprovado': (8872, LISTA[1], [('v', 'ajustes'), ('act', 'esbDecide'), ('id', 'esbOk')])}
out = {}
with sync_playwright() as pw:
    for nome, (porta, esb, passos) in CEN.items():
        b, pg = abre(pw, porta, esb); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        for k, a in passos:
            if k == 'v': pg.evaluate("t=>window.__LF.setView(t)", a)
            elif k == 'id': pg.evaluate("a=>document.getElementById(a).click()", a)
            else: pg.evaluate("a=>document.querySelector('[data-act='+a+']').click()", a)
            pg.wait_for_timeout(900)
        out[nome] = {'view': pg.evaluate("()=>__LF.S.view"), 'faixa': pg.evaluate("()=>{const f=document.getElementById('canalFaixa');return f&&f.textContent}"), 'erros': E}
        pg.screenshot(path='/tmp/eb/ec_%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
