# ESBOCO 06/12 22:3x — o BOTÃO COPIAR na conversa da mesa (dono 22:28 "Exatamente"). HOJE = o pacote × PROPOSTA = + copiar.patch
import sys, os, subprocess
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/cp'; os.makedirs(OUT, exist_ok=True)
BASE = subprocess.check_output(['git', '-C', L, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()
H = esboco._monta('/tmp/argus_cp_hoje', BASE, '/tmp/hoje_cp.patch'); P = esboco._monta('/tmp/argus_cp_prop', BASE, '/tmp/prop_cp.patch')
esboco.serve(H, 8900); esboco.serve(P, 8901)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
MSG = [{'de': 'dono', 'texto': 'Quer que eu fale agora com o pc?', 'em': '2026-12-07T01:24:21.000Z'},
       {'de': 'claude', 'sessao': 'ESBOCO', 'texto': 'ESBOCO: sim, senhor, por favor. Cole para o PC: ```PC: religar a Stella agora com o main (recado da ESBOCO no status).``` Depois disso a câmera do Argus volta.', 'em': '2026-12-07T01:24:56.000Z'}]
def foto(porta, nome, toca):
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.grant_permissions(['clipboard-read', 'clipboard-write'])
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1200)
        pg.evaluate("()=>{window.__reuEsboco({ate:'23:01',quem:{ESBOCO:{faz:'',tela:'',foto:''}}});window.__tvEsboco({estado:'testando',codigo:'097517',vence:Date.now()+3e6});window.__LF.setView('reuniao')}")
        for m in MSG: pg.evaluate("m=>window.__tvMsg(m)", m)
        pg.evaluate("()=>window.__tvAbre(true)"); pg.wait_for_timeout(1200)
        r = None
        if toca:
            pg.evaluate("()=>{document.addEventListener('copy',e=>{window.__copiado=document.getSelection().toString()},true)}")
            pg.click('.cvCpB'); pg.wait_for_timeout(400); r = pg.evaluate("()=>[window.__copiado||'', (document.querySelector('.lfToast,.toast,[role=status]')||{}).innerText||'']")
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close(); return r
foto(8900, 'hoje', False); copiado = foto(8901, 'prop', True)
print('copiado:', copiado)
fotos = [('HOJE · o recado no meio do texto', OUT + '/hoje.png'), ('PROPOSTA · o bloco com "Copiar"', OUT + '/prop.png')]
ims = [Image.open(p).convert('RGB') for _, p in fotos]; w, h = ims[0].size; topo = 64; gap = 24
folha = Image.new('RGB', (len(ims) * w + gap, h + topo), (14, 14, 18)); dr = ImageDraw.Draw(folha)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
for i, ((tit, _), im) in enumerate(zip(fotos, ims)):
    x = i * (w + gap); folha.paste(im, (x, topo)); dr.text((x + 8, 16), tit, fill=(235, 235, 240) if i == 0 else (120, 220, 160), font=f)
folha.save(D + '/esboco_copiar.jpg', quality=85); print('ok')
