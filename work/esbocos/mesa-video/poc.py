# ESBOCO 06/12 21:1x — PROVA DE CONCEITO do VÍDEO DE VERDADE na mesa (dono 21:07: "quero opção 2").
# O aparelho do Argus é um Chromium sem tela: o próprio Chrome filma a aba (CDP Page.startScreencast, os quadros já prontos) → um
# "transmissor" desenha cada quadro num canvas → canvas.captureStream() → WebRTC → o "celular do dono" (outra aba) recebe num <video>.
# Aqui os dois lados estão na mesma máquina e a "apresentação" (oferta/resposta) passa por uma variável — na mesa ela passa pela nuvem.
import sys, os, time, base64, json
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW = '/tmp/argus_reu_enc/www'; esboco.serve(WWW, 8896)
W, H, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
VAZIA = 'about:blank'
TX = """async ([w,h])=>{ const c=document.createElement('canvas'); c.width=w; c.height=h; document.body.appendChild(c);
  window._cx=c.getContext('2d'); window._q=0;
  window.quadro=(b64)=>{ const i=new Image(); i.onload=()=>{ _cx.drawImage(i,0,0,w,h); _q++; }; i.src='data:image/jpeg;base64,'+b64; };
  const pc=new RTCPeerConnection(); window._pc=pc; c.captureStream(15).getTracks().forEach(t=>pc.addTrack(t));
  const o=await pc.createOffer(); await pc.setLocalDescription(o);
  await new Promise(r=>{ setTimeout(r,3000); if(pc.iceGatheringState==='complete') r(); pc.onicegatheringstatechange=()=>pc.iceGatheringState==='complete'&&r(); });
  return JSON.stringify(pc.localDescription); }"""
RX = """async (oferta)=>{ const v=document.createElement('video'); v.autoplay=true; v.muted=true; v.playsInline=true; document.body.appendChild(v);
  const pc=new RTCPeerConnection(); window._pc=pc; pc.ontrack=e=>{ v.srcObject=e.streams[0]||new MediaStream([e.track]); };
  await pc.setRemoteDescription(JSON.parse(oferta)); const a=await pc.createAnswer(); await pc.setLocalDescription(a);
  await new Promise(r=>{ setTimeout(r,3000); if(pc.iceGatheringState==='complete') r(); pc.onicegatheringstatechange=()=>pc.iceGatheringState==='complete'&&r(); });
  window._v=v; return JSON.stringify(pc.localDescription); }"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required', '--disable-features=WebRtcHideLocalIpsWithMdns'])
    # 1) o aparelho do Argus: o app de verdade (v655 do ramo da APP)
    ca = sim.contexto(b, W, H, toque=toque, dpr=2, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    ca.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    ca.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    app = ca.new_page(); base = 'http://lafouch-teste:8896/'
    d = loja.cenario('normal'); app.goto(base + 'version.json'); app.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    app.evaluate("u=>location.replace(u)", base + 'index.html#test'); app.wait_for_function('window.__LF', timeout=20000); app.wait_for_timeout(1200)
    tx = ca.new_page(); rx = b.new_context().new_page()
    print('app aberto', flush=True); oferta = tx.evaluate(TX, [W, H]); print('oferta', len(oferta), flush=True); resposta = rx.evaluate(RX, oferta)
    tx.evaluate("a=>window._pc.setRemoteDescription(JSON.parse(a))", resposta)
    # 2) o Chrome filma a aba do app: cada quadro vai para o transmissor
    print('resposta', len(resposta), flush=True); cdp = ca.new_cdp_session(app); n = [0]
    def chegou(e):
        n[0] += 1; cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']})
        try: tx.evaluate("b=>window.quadro(b)", e['data'])
        except Exception: pass
    cdp.on('Page.screencastFrame', chegou)
    cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 70, 'maxWidth': W * 2, 'maxHeight': H * 2, 'everyNthFrame': 1})
    # 3) o "Argus" mexe: troca de tela 4 vezes em 4 s; o "dono" mede o vídeo que chega
    t0 = time.time()
    for tela in ('estoque', 'ajustes', 'fx', 'inicio'):
        app.evaluate("t=>window.__LF.setView(t)", tela); app.wait_for_timeout(1000)
    st = rx.evaluate("""async()=>{ const s=await window._pc.getStats(); let f=0,fps=0,w=0,h=0;
        s.forEach(r=>{ if(r.type==='inbound-rtp'&&r.kind==='video'){ f=r.framesDecoded; fps=r.framesPerSecond||0; w=r.frameWidth; h=r.frameHeight; } });
        return {quadros_recebidos:f, fps, w, h, estado: window._pc.connectionState, video_tem_imagem: window._v.videoWidth>0}; }""")
    dur = time.time() - t0
    st['quadros_filmados'] = n[0]; st['segundos'] = round(dur, 1)
    rx.screenshot(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'poc_recebido.png'))
    print(json.dumps(st, ensure_ascii=False)); b.close()
