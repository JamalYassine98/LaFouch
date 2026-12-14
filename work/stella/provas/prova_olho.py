# PROVA: O OLHO DAS SESSÕES (dono 06/12 23:07) — o mesmo filme do vídeo vai, quadro a quadro, para a pasta do PC só enquanto uma
# sessão olha ("quer" renovado); cada mudança da tela vira um quadro; sem renovar, para; só os últimos ficam.
import os, sys, tempfile, time
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'central')]
import video
from playwright.sync_api import sync_playwright
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
class Sinal:
    def pedido(self): return None
    def responde(self, *a): pass
OLHO = tempfile.mkdtemp(); LOG = []
quadros = lambda: [f for f in os.listdir(OLHO) if f[0].isdigit()]
with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 360, 'height': 640}); pg = ctx.new_page()
    pg.set_content('<body style="background:#111;color:#fff;font:40px sans-serif"><div id=t>Início</div></body>')
    T = video.Transmissor(ctx, pg, Sinal(), 360, 640, 1, LOG.append, olho=OLHO)
    T.volta(); v(not T.filmando and not quadros(), 'ninguém olhando: não filma nem grava')
    open(os.path.join(OLHO, 'quer'), 'w').close(); T.volta(); time.sleep(0.5)
    v(T.filmando and T.gravando, 'a sessão deixou o "quer": o PC filma e grava')
    for i, nome in enumerate(('Ajustes', 'Peças', 'Vender')):
        pg.evaluate("n=>document.getElementById('t').textContent=n", nome); pg.wait_for_timeout(250); T.volta()
    n = len(quadros()); v(n >= 3, 'cada mudança da tela vira um quadro (%d quadros)' % n)
    v(all(f[:-4].isdigit() for f in quadros()), 'o nome do quadro é a hora (ms): a sessão sabe a ordem e o momento')
    video.OLHO_GUARDA = 2; pg.evaluate("()=>document.getElementById('t').textContent='Dinheiro'"); pg.wait_for_timeout(300); T.volta()
    v(len(quadros()) <= 2, 'só os últimos ficam (os mais velhos saem)')
    os.utime(os.path.join(OLHO, 'quer'), (time.time() - 60, time.time() - 60)); T.volta()
    v(not T.gravando and not T.filmando, '"quer" velho (sessão saiu): para de gravar e a câmera desliga')
    T.fecha(); b.close()
print("RESULTADO: %d/%d" % (ok, tot))
if ok != tot: sys.exit(1)
# O FILME EM 2× (dono 06/12 23:06 "a resolução está estranha"): o aparelho do Argus abre o Chrome forçando a escala do celular
sys.path[:0] = [os.path.join(R, 'robos/argus/maos'), os.path.join(os.path.dirname(R), 'kit')]
import aparelho, base64 as B64, io
from PIL import Image
ok2 = 0
with sync_playwright() as pw:
    A = aparelho.Aparelho(pw); A.pg.set_content('<div id=t style="font:40px sans-serif">0</div>'); TAM = []
    cdp = A.ctx.new_cdp_session(A.pg)
    cdp.on('Page.screencastFrame', lambda e: (cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']}), TAM.append(Image.open(io.BytesIO(B64.b64decode(e['data']))).size)))
    W = A.pg.viewport_size['width']; cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 75, 'maxWidth': W * aparelho.DPR, 'maxHeight': 4000})
    for i in range(3): A.pg.evaluate("n=>document.getElementById('t').textContent=n", str(i)); A.pg.wait_for_timeout(250)
    print(('ok  ' if TAM and all(t[0] == W * aparelho.DPR for t in TAM) else 'FALHA ') + 'todo quadro do filme sai em %d× (%s)' % (aparelho.DPR, TAM[-1:] if TAM else '—'))
    ok2 = TAM and all(t[0] == W * aparelho.DPR for t in TAM)
    A.ctx.close()
    if A.b: A.b.close()
sys.exit(0 if ok2 else 1)
