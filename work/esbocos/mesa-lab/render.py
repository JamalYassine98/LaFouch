"""Mesa de comando da STELLA, o laboratório (ESBOCO 02/12; o app só no escuro, a aba da Stella azulada). python3 render.py foto | video [seg]
foto  -> saida/mesa_escuro.png, mesa_claro.png e saida/esboco_mesa-globo.jpg (Hoje 112a × Proposta, escuro e claro)
video -> saida/mesa-lab_escuro.mp4 e _claro.mp4 (8 s, emenda sem corte)"""
import sys, pathlib, subprocess, threading, http.server, functools, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
AQUI = pathlib.Path(__file__).resolve().parent; S = AQUI / 'saida'; S.mkdir(exist_ok=True)
def servidor():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(AQUI)); h.log_message = lambda *a: None
    s = socketserver.ThreadingTCPServer(('127.0.0.1', 0), h); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
def confere_js():
    # trava: o código da página precisa compilar ANTES de abrir o navegador (um comentário // no meio da linha já engoliu código 4 vezes)
    import re, tempfile
    m = re.search(r'<script type="module">([\s\S]*?)</script>', (AQUI / 'mesa.html').read_text())
    f = tempfile.NamedTemporaryFile('w', suffix='.mjs', delete=False); f.write(m.group(1)); f.close()
    r = subprocess.run(['node', '--check', f.name], capture_output=True, text=True)
    if r.returncode: raise SystemExit('mesa.html não compila:\n' + r.stderr[-600:])
def abre(p, porta, tema):
    confere_js()
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); erros = []
    pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: erros.append(str(e)))
    pg.goto(f'http://127.0.0.1:{porta}/mesa.html?tema={tema}'); pg.wait_for_function('window.pronto === true', timeout=120000); return b, pg, erros
def foto():
    s = servidor()
    with sync_playwright() as p:
        for tema in ('escuro',):
            b, pg, e = abre(p, s.server_address[1], tema); pg.evaluate('window.quadro(1.3)'); pg.screenshot(path=str(S / f'mesa_{tema}.png')); b.close()
            if e: print(tema, 'erros:', e[:5])
    s.shutdown()
    hoje = Image.open(AQUI.parent / 'mesa-112a/esboco_112a_escuro.jpg'); print('hoje', hoje.size)
def video(seg=8):
    s = servidor(); fps = 24
    with sync_playwright() as p:
        for tema in ('escuro',):
            d = S / f'q_{tema}'; d.mkdir(exist_ok=True); [f.unlink() for f in d.glob('*.png')]
            b, pg, e = abre(p, s.server_address[1], tema)
            for i in range(int(seg * fps)): pg.evaluate(f'window.quadro({i / fps})'); pg.screenshot(path=str(d / f'{i:04d}.png'))
            b.close()
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', str(d / '%04d.png'), '-c:v', 'libx264', '-preset', 'veryfast',
                            '-crf', '20', '-pix_fmt', 'yuv420p', str(S / f'mesa-lab_{tema}.mp4')], check=True)
            [f.unlink() for f in d.glob('*.png')]; d.rmdir(); print(S / f'mesa-lab_{tema}.mp4', 'erros:', e[:3])
    s.shutdown()
def variantes():
    """atual × A × B, lado a lado (escuro) -> saida/variantes_ab.jpg"""
    s = servidor(); ims = []
    with sync_playwright() as p:
        for v in ('', 'a', 'b'):
            b, pg, e = abre(p, s.server_address[1], 'escuro')
            if v: pg.goto(f'http://127.0.0.1:{s.server_address[1]}/mesa.html?tema=escuro&v={v}'); pg.wait_for_function('window.pronto === true', timeout=120000)
            pg.evaluate('window.quadro(1.3)'); f = S / f'var_{v or "atual"}.png'; pg.screenshot(path=str(f)); b.close(); ims.append(Image.open(f).crop((0, 300, 780, 1330)))
            if e: print(v, e[:3])
    s.shutdown()
    F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 34); W, H = ims[0].size
    o = Image.new('RGB', (W * 3 + 40, H + 80), (245, 242, 240)); d = ImageDraw.Draw(o)
    for i, (im, t) in enumerate(zip(ims, ('HOJE (o 1º esboço)', 'A · cada um virado para a luz', 'B · o globo no meio dos seis'))):
        o.paste(im, (i * (W + 20), 80)); d.text((i * (W + 20) + 10, 20), t, font=F, fill=(144, 61, 111) if i else (60, 60, 60))
    o.save(S / 'variantes_ab.jpg', quality=88); print(S / 'variantes_ab.jpg')

if __name__ == '__main__':
    {'variantes': lambda: variantes(), 'foto': foto, 'video': lambda: video(float(sys.argv[2]) if len(sys.argv) > 2 else 24)}[sys.argv[1]]()
