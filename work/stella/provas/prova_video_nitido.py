# PROVA: o vídeo das câmeras do PC fica NÍTIDO com a tela parada (dono 07/12 00:40: "moles e com quadradinhos")
import os, sys, time
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'central')]
import video
from playwright.sync_api import sync_playwright
class Si:
    def __init__(s): s.p = None; s.r = None
    def pedido(s): return s.p
    def responde(s, i, r): s.r = r
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--force-device-scale-factor=2']); ctx = b.new_context(viewport={'width': 407, 'height': 832}, device_scale_factor=2)
    pg = ctx.new_page(); pg.set_content('<body style="background:#111;color:#eee;font:15px sans-serif">' + ''.join('<p>Texto pequeno %d — Sons e avisos · Ligados</p>' % i for i in range(40)) + '</body>')
    si = Si(); T = video.Transmissor(ctx, pg, si, 407, 832, 2, lambda t: None)
    v = ctx.new_page(); v.set_content('<video autoplay muted playsinline></video>')
    si.p = {'id': 'x', 'oferta': v.evaluate("""async()=>{window.pc=new RTCPeerConnection();pc.addTransceiver('video',{direction:'recvonly'});pc.ontrack=e=>document.querySelector('video').srcObject=e.streams[0];
      await pc.setLocalDescription(await pc.createOffer());await new Promise(r=>setTimeout(r,1500));return JSON.stringify(pc.localDescription)}""")}
    T.volta(); v.evaluate("a=>pc.setRemoteDescription(JSON.parse(a))", si.r)
    for i in range(6): T.volta(); pg.evaluate("n=>document.querySelectorAll('p')[n].textContent+='.'", i); time.sleep(0.4)
    g = "async()=>{const s=await pc.getStats();let o={};s.forEach(x=>{if(x.type==='inbound-rtp'&&x.kind==='video')o={q:x.qpSum||0,f:x.framesDecoded||0,w:x.frameWidth}});return o}"
    for i in range(4): T.volta(); time.sleep(0.5)
    a1 = v.evaluate(g)
    for i in range(6): T.volta(); time.sleep(0.5)
    a2 = v.evaluate(g); T.fecha(); b.close()
qp = (a2['q'] - a1['q']) / max(1, a2['f'] - a1['f']); quadros = a2['f'] - a1['f']
ok = [quadros > 5, qp <= 22, a2.get('w') == 814]
print(('ok  ' if ok[0] else 'FALHA ') + 'com a tela parada o vídeo continua mandando quadros (%d em 3 s) — o codificador refina a imagem' % quadros)
print(('ok  ' if ok[1] else 'FALHA ') + 'a tela parada fica nítida (QP médio %.0f; antes ~35, o "mole com quadradinhos")' % qp)
print(('ok  ' if ok[2] else 'FALHA ') + 'em 2× (%s px de largura)' % a2.get('w'))
print('RESULTADO: %d/3' % sum(ok)); sys.exit(sum(ok) != 3)
