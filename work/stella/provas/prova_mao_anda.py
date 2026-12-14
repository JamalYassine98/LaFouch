# PROVA: a mão do Argus ANDA até o botão e só então toca (dono 06/12 23:42: "o mouse dele pula diretamente para o botão")
import os, sys
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'robos/argus/maos')]
import maos
from playwright.sync_api import sync_playwright
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
PAG = """<body style="margin:0;height:900px"><button id=b style="position:absolute;left:200px;top:300px;width:100px;height:40px">Ajustes</button>
<nav id=mainnav style="position:fixed;bottom:0"><button id=a style="width:80px;height:40px">Peças</button></nav>
<script>window.L=[];window.__tvRato=(x,y,s)=>{L.push(['anda',Math.round(x),Math.round(y),s]);return new Promise(r=>setTimeout(()=>{L.push(['chegou']);r()},300))};
b.onclick=()=>L.push(['toque b']);a.onclick=()=>L.push(['toque a'])</script></body>"""
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(viewport={'width': 400, 'height': 800}); pg.set_content(PAG)
    M = maos.Maos(pg); M._casa = lambda: None
    M.toca('Ajustes'); L = pg.evaluate('L')
    v(L[:3] == [['anda', 250, 320, 'ARGUS'], ['chegou'], ['toque b']], 'toca: o ponteiro anda até o CENTRO do botão, chega, e só então toca (%s)' % L[:3])
    v(M.ponto == {'x': int(250 / 400 * 100 + .5), 'y': int(320 / 800 * 100 + .5)}, 'o ponto do toque é o centro do botão (o mesmo que a câmera mostra)')
    pg.evaluate('L.length=0'); M.aba('Peças'); L = pg.evaluate('L')
    v([x[0] for x in L] == ['anda', 'chegou', 'toque a'], 'aba: a mesma mão que anda (um jeito só de tocar) (%s)' % [x[0] for x in L])
    # o app da Fila 145 (o OLHO): quem toca é o próprio olho do app (anda, vira a seta, a onda, toca, volta a ser olho) — a mão não toca de novo
    pg.evaluate("L.length=0;window.__tvOlho={toca:(e,s)=>{L.push(['olho',e.id,s]);return new Promise(r=>setTimeout(()=>{e.click();r()},300))}}")
    M.toca('Ajustes'); L = pg.evaluate('L')
    v(L == [['olho', 'b', 'ARGUS'], ['toque b']], 'app com o olho (Fila 145): o olho do Argus toca, uma vez só (%s)' % L)
    pg.evaluate('delete window.__tvRato; delete window.__tvOlho; L.length=0'); M.toca('Ajustes'); v(pg.evaluate('L') == [['toque b']], 'sem o ponteiro do app (fora do Teste): toca como antes')
    br.close()
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
