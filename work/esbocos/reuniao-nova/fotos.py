# ESBOCO 08/12 — A REUNIÃO NOVA, trabalhar sem puxar o dono (o conceito do dono: "o app é a minha casa… não faz sentido eu ser puxado para a cozinha, a menos
# que você me chame para inspecionar a geladeira"). HOJE × PROPOSTA no celular do dono (só escuro, letra 1×), base v668 (0047d68df).
# DESENHO por cima do app real (as telas são as de verdade, com os mesmos dados); o montável vem depois do ok da ideia.
#   python3 work/esbocos/reuniao-nova/fotos.py   → /tmp/reunova/*.png
import sys, os, base64
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
OUT = '/tmp/reunova'; os.makedirs(OUT, exist_ok=True)
esboco.serve(esboco._monta('/tmp/rn_hoje', '0047d68df'), 8895)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
def abre(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8895/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg
def tela(pg, v): pg.evaluate("t=>window.__LF.setView(t)", v); pg.wait_for_timeout(900)
RATO = "([n,s])=>{const e=[...document.querySelectorAll('button,[data-act]')].find(x=>x.offsetParent&&(x.innerText||'').includes(n));e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return window.__tvRato(q.left+q.width/2,q.top+q.height/2,s)}"
CSS = """
#pxAviso{position:fixed;left:16px;right:16px;top:96px;z-index:99999;display:flex;gap:16px;align-items:center;padding:16px;border-radius:16px;background:var(--panel);border:1px solid var(--line);box-shadow:0 8px 24px rgba(0,0,0,.5)}
#pxAviso img{width:40px;height:40px;border-radius:50%;object-fit:cover;flex:none}
#pxAviso p{margin:0;flex:1;font-size:15px;line-height:1.4;color:var(--fg)} #pxAviso small{display:block;font-size:12px;color:var(--mute)}
#pxAviso button{flex:none;min-height:44px;padding:0 16px;border-radius:22px;border:1px solid var(--accent-fg);background:none;color:var(--accent-fg);font:inherit;font-size:15px}
#pxVolta{position:fixed;left:16px;top:96px;z-index:99999;min-height:44px;padding:0 16px;border-radius:22px;border:1px solid var(--line);background:var(--panel);color:var(--fg);font-size:15px;display:flex;align-items:center}
"""
with sync_playwright() as pw:
    # as telas de verdade de cada cômodo (os mesmos dados): o que a câmera de cada um mostra
    fotos = {}
    for nome, v, alvo, ses in (('esboco', 'ajustes', 'Sincronização', 'ESBOCO'), ('argus', 'vendas', 'Catálogo', 'ARGUS')):
        b, pg = abre(pw); tela(pg, v)
        try: pg.evaluate(RATO, [alvo, ses]); pg.wait_for_timeout(1000)
        except Exception as e: print('rato', nome, str(e)[:80])
        pg.screenshot(path=OUT + '/comodo_%s.png' % nome); b.close()
        fotos[nome] = 'data:image/png;base64,' + base64.b64encode(open(OUT + '/comodo_%s.png' % nome, 'rb').read()).decode()
    b, pg = abre(pw); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.add_style_tag(content=CSS)
    # HOJE: o senhor no quarto (Peças) → a ordem da ESBOCO puxa a tela dele para Ajustes
    tela(pg, 'estoque'); pg.screenshot(path=OUT + '/h1_quarto.png')
    tela(pg, 'ajustes'); pg.evaluate(RATO, ['Sincronização', 'ESBOCO']); pg.wait_for_timeout(1000); pg.screenshot(path=OUT + '/h2_puxado.png')
    pg.evaluate("()=>document.querySelectorAll('.tvRato').forEach(r=>r.style.display='none')")
    # PROPOSTA 1: o senhor continua em Peças (nada mexe na tela dele)
    tela(pg, 'estoque'); pg.screenshot(path=OUT + '/p1_quarto.png')
    # PROPOSTA 2: a Reunião — a câmera de cada um é o CÔMODO em que ele trabalha, ao vivo
    tela(pg, 'reuniao')
    pg.evaluate("o=>window.__reuEsboco(o)", {'ate': '', 'chama': [], 'quem': {
        'ARGUS': {'faz': 'conferindo', 'tela': 'Vendas', 'foto': fotos['argus']},
        'ESBOCO': {'faz': 'consertando', 'tela': 'Ajustes', 'foto': fotos['esboco']}}})
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{document.querySelectorAll('.reuCam .tvRato').forEach(r=>r.remove());document.querySelectorAll('.reuCam .saEt').forEach(e=>{e.lastChild.textContent=e.lastChild.textContent.replace(' · ',' · em ')})}")
    pg.screenshot(path=OUT + '/p2_cameras.png')
    # PROPOSTA 3: o CHAMADO — só quando a ESBOCO chama, o senhor vai (de onde estiver: aqui, em Peças)
    tela(pg, 'estoque')
    pg.evaluate("i=>{const a=document.createElement('div');a.id='pxAviso';a.innerHTML='<p><small>Claude · ESBOCO</small>Senhor, venha ver: Ajustes › Sincronização</p><button type=\"button\">Ir ›</button>';document.body.appendChild(a)}", 'data:image/jpeg;base64,' + base64.b64encode(open(L + '/work/esbocos/reuniao/img/esboco.jpg', 'rb').read()).decode())
    pg.wait_for_timeout(500); pg.screenshot(path=OUT + '/p3_chamado.png')
    # PROPOSTA 4: tocou "Ir ›" → entra no cômodo dela (a mesma tela, o ponteiro dela trabalhando) e "‹ Peças" o leva de volta
    pg.evaluate("()=>document.getElementById('pxAviso').remove()"); tela(pg, 'ajustes')
    pg.evaluate("()=>document.querySelectorAll('.tvRato').forEach(r=>r.style.display='')"); pg.evaluate(RATO, ['Sincronização', 'ESBOCO']); pg.wait_for_timeout(1000)
    # a volta é o "‹" que a tela já tem (regra 16): ele leva de volta ao cômodo do senhor — "‹ PEÇAS"
    pg.evaluate("()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(/invent[áa]rio/i.test(n.nodeValue)&&n.parentElement.offsetParent&&n.parentElement.getBoundingClientRect().top<200)n.nodeValue=n.nodeValue.replace(/invent[áa]rio/i,'Peças')}}")
    pg.screenshot(path=OUT + '/p4_entrou.png'); print('erros', E[:3]); b.close()
