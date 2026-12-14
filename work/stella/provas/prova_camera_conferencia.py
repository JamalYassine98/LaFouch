# PROVA: a câmera da conferência do chat (dono 14/12 09:45–09:52, "por que eu não posso ver ele conferir a tela? Na câmera"): o Transmissor
# responde a quem olha e SEGUE cada aba que a conferência abre (ela abre uma aba nova por vez e fecha a anterior) — o vídeo não para.
import os, sys
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'central')]
import video
from playwright.sync_api import sync_playwright
class Si:
    def __init__(s): s.p = None; s.r = None
    def pedido(s): return s.p
    def responde(s, i, r): s.r = r
ok = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); si = Si(); T = video.Transmissor(b.new_context(), None, si, 407, 904, 2, lambda t: None)
    ok.append(T.cdp is None and not T.filmando)   # nasce sem tela: nada a filmar ainda
    v = b.new_context().new_page()
    si.p = {'id': 'RETRATOS-1', 'oferta': v.evaluate("""async()=>{const pc=new RTCPeerConnection();pc.addTransceiver('video',{direction:'recvonly'});
      await pc.setLocalDescription(await pc.createOffer());await new Promise(r=>setTimeout(r,500));return JSON.stringify(pc.localDescription)}""")}
    c1 = b.new_context(); p1 = c1.new_page(); p1.set_content('<h1>tela um</h1>'); T.segue(p1); T.volta()
    for i in range(8): p1.evaluate("i=>document.body.innerHTML='<h1>passo '+i+'</h1>'", i); p1.wait_for_timeout(100)
    q1 = T.quadros; ok.append(bool(si.r) and T.filmando and q1 > 0); c1.close()
    c2 = b.new_context(); p2 = c2.new_page(); p2.set_content('<h1>tela dois</h1>'); T.segue(p2)
    for i in range(8): p2.evaluate("i=>document.body.innerHTML='<h2>dois '+i+'</h2>'", i); p2.wait_for_timeout(100)
    ok.append(T.filmando and T.quadros > q1); T.fecha(); b.close()
for o, t in zip(ok, ('sem tela, a câmera nasce desligada', 'alguém olhando: responde e filma a 1ª aba', 'a conferência abriu outra aba: a câmera segue nela, sem parar')):
    print(('ok    ' if o else 'FALHA ') + t)
print('RESULTADO: %d/3' % sum(ok)); sys.exit(sum(ok) != 3)
