import sys, os, json, time, subprocess
import numpy as np, cv2
R='/home/claude/lafouch-app'
sys.path.insert(0,R+'/work/stella'); import casa
for d in subprocess.check_output(['find',R+'/work','-name','aparelhos.py','-o','-name','loja.py']).decode().split(): sys.path.insert(0,os.path.dirname(d))
sys.path.insert(0,R+'/work/stella/robos/argus/motor'); sys.path.insert(0,R+'/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW, PORTA, SAIDA, MODO = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
L = json.load(open('/tmp/cam/linhas.json'))
esboco.serve(WWW, PORTA); W,Hh,dpr,toque = aparelhos.FAIXA[aparelhos.DONO]; os.makedirs(SAIDA, exist_ok=True)
X0, LARG = 170, 930; s = W/LARG
Q = np.float32([[198,114],[754,57],[740,327],[247,459]]); c = Q.mean(0); Q = c + (Q-c)*0.86
Q = np.float32([[(x-X0)*s, y*s] for x,y in Q]); W0,H0 = 560,300
H = cv2.getPerspectiveTransform(np.float32([[0,0],[W0,0],[W0,H0],[0,H0]]), Q)
m3 = 'matrix3d(%s)' % ','.join('%.6f'%v for v in [H[0,0],H[1,0],0,H[2,0], H[0,1],H[1,1],0,H[2,1], 0,0,1,0, H[0,2],H[1,2],0,H[2,2]])
CSS = '''
html.visita .esTela{padding:96px 24px 24px}
.esLema{display:block;text-align:center;color:#e6c98a;letter-spacing:.04em;margin-bottom:8px}
.esCam{display:block;position:relative;margin:0 -24px 16px;height:%(h).1fpx;overflow:hidden;background:#05070d}
.esCam img{position:absolute;left:%(l).1fpx;top:0;width:%(w).1fpx;height:%(h).1fpx;max-width:none}
.esHolo{position:absolute;left:0;top:0;width:%(W0)dpx;height:%(H0)dpx;transform-origin:0 0;transform:%(m)s;display:flex;flex-direction:column;justify-content:center;color:#a9e6ff;opacity:.94;text-shadow:0 0 6px rgba(120,210,255,.9),0 0 18px rgba(90,190,255,.55);font-weight:300;letter-spacing:.03em}
.esHolo small{font-size:19px!important;opacity:.7;margin-bottom:6px}.esHolo i{font-style:normal;font-size:40px;line-height:48px;display:block}
.esHolo .ok{color:#9af0c0!important;text-shadow:0 0 6px rgba(110,235,170,.9),0 0 18px rgba(80,220,150,.5)}.esHolo small.ok{margin-top:18px}
.esHolo.lema{align-items:center;text-align:center;color:#f1d79a;text-shadow:0 0 8px rgba(240,205,130,.9),0 0 24px rgba(235,190,100,.5)}.esHolo.lema i{font-size:46px;line-height:60px}
.esCur{display:inline-block;width:10px;height:10px;border-radius:50%%;background:#fff;margin-left:8px;box-shadow:0 0 12px 4px rgba(150,225,255,.95)}
.esV,.esTela *{animation:none!important}
.esTela b{margin:0 0 8px}.esBar{margin-bottom:8px}.esTela .esR{margin-top:16px}
.esMiniV{position:absolute;inset:0;display:grid;align-content:center;overflow:hidden}.esMiniV .esCam{margin:0;width:%(W)dpx;zoom:%(z).4f}
''' % dict(h=720*s, l=-X0*s, w=1280*s, W0=W0, H0=H0, m=m3, W=W, z=100.0/W)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS+['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base='http://lafouch-teste:%d/'%PORTA; E=[]; pg.on('pageerror', lambda e: E.append(str(e)))
    d = loja.cenario('normal'); pg.goto(base+'version.json'); pg.evaluate(loja.POE,[loja.CHAVE,d['ls'],d['big']])
    pg.evaluate("u=>location.replace(u)", base+'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.add_style_tag(content=CSS)
    pg.evaluate("()=>window.__LF.setView('argus')"); pg.wait_for_timeout(600)
    pg.evaluate("s=>window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000,sessoes:s})", ['ARGUS','TRACO'])
    pg.wait_for_function("()=>document.querySelectorAll('#comodos iframe').length>=1&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)", timeout=30000)
    pg.wait_for_timeout(2500)
    pg.evaluate("()=>{for(var k=1;k<=120;k++){for(var p of ['a','o','r']){var i=new Image();i.src='fl/'+p+'_'+String(k).padStart(3,'0')+'.jpg'}}}"); pg.wait_for_timeout(5000)
    n=[0]; clip=['o',0]
    def quadro(fase, k, letras):
        tipo = 'a' if fase=='pergunta' else 'r' if fase=='lema' else 'o'
        if tipo!=clip[0]: clip[0]=tipo; clip[1]=0
        fr = clip[1]%120+1; clip[1]+=1
        ls=L[:k]; feitas = k if fase=='resposta' else max(0,k-1)
        e={'aula':'Escrever a fala do cliente do jeito certo','total':100,'feitas':feitas,'certas':sum(1 for x in ls[:feitas] if x['c']),'linhas':ls,'fase':fase,'letras':letras,'quadro':'fl/%s_%03d.jpg'%(tipo,fr)}
        pg.evaluate("o=>window.__olhosPC(o)", {'OFICINA':{'faz':'a Stella estuda','estudo':e}})
        pg.screenshot(path='%s/q%04d.jpg'%(SAIDA,n[0]),type='jpeg',quality=90); n[0]+=1
    if MODO=='foto':
        for _ in range(2): quadro('lema',0,0)
        pg.evaluate("()=>{var e=[...document.querySelectorAll('.saMon')].find(x=>/Oficina/.test(x.innerText)); e&&e.click()}"); pg.wait_for_timeout(700)
        quadro('lema',0,0); quadro('pergunta',2,30); quadro('resposta',2,99); print(n[0],E); b.close(); sys.exit()
    for _ in range(52): quadro('lema',0,0)
    pg.evaluate("()=>{var e=[...document.querySelectorAll('.saMon')].find(x=>/Oficina/.test(x.innerText)); e&&e.click()}")
    for _ in range(68): quadro('lema',0,0)
    for k in (1,2,3):
        f=L[k-1]['f']; N=len(f); t=0
        while t < max(52, int(N/1.2)+16): quadro('pergunta',k,min(N,int(t*1.2))); t+=1
        for _ in range(60 if L[k-1]['c'] else 88): quadro('resposta',k,N)
    for _ in range(20): quadro('resposta',3,99)
    print(n[0],E); b.close()
subprocess.run(['fuser','-k','%d/tcp'%PORTA],capture_output=True)
