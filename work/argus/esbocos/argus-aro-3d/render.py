"""Renderiza o aro 3D (aro3d.html) num navegador sem tela e monta a comparação com o aro de descanso aprovado.
python3 render.py comparar   -> saida/comparacao.jpg
python3 render.py giro N S   -> saida/giro.mp4 (N quadros por passo de olho, S passos)"""
import sys, base64, pathlib, subprocess, threading, http.server, functools, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = AQUI / 'saida'; SAIDA.mkdir(exist_ok=True)
DESC = AQUI.parent / 'mesa-stella/retratos/169/aro-descanso-limpo.jpg'


def servidor():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(AQUI))
    h.log_message = lambda *a: None
    s = socketserver.TCPServer(('127.0.0.1', 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def abrir(p):
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    erros = []; pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
    return b, pg, erros


def quadro(pg, giro):
    return base64.b64decode(pg.evaluate(f'window.quadro({giro})').split(',')[1])


def comparar():
    s = servidor()
    with sync_playwright() as p:
        b, pg, erros = abrir(p)
        pg.goto(f'http://127.0.0.1:{s.server_address[1]}/aro3d.html'); pg.wait_for_function('window.pronto === true', timeout=60000)
        (SAIDA / 'aro3d_descanso.png').write_bytes(quadro(pg, 0)); b.close()
        if erros: print('erros:', erros)
    s.shutdown()
    a = Image.open(DESC).convert('RGB'); c = Image.open(SAIDA / 'aro3d_descanso.png').convert('RGB')
    cx = (300, 90, 980, 390)
    A, C = a.crop(cx), c.crop(cx)
    sob = Image.blend(A, C, 0.5)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 22)
    W, H = A.size
    o = Image.new('RGB', (W, H * 3 + 3 * 40), (245, 242, 240)); d = ImageDraw.Draw(o)
    for i, (im, t) in enumerate(((A, 'APROVADO · aro de descanso (Flow)'), (C, 'PROPOSTA · aro em 3D, parte 1 (forma)'), (sob, 'OS DOIS SOBREPOSTOS (50%)'))):
        y = i * (H + 40); d.text((10, y + 8), t, font=f, fill=(144, 61, 111) if i == 1 else (60, 60, 60)); o.paste(im, (0, y + 40))
    o.save(SAIDA / 'comparacao.jpg', quality=92); print(SAIDA / 'comparacao.jpg')


def giro(N, S):
    s = servidor(); d = SAIDA / 'quadros'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    with sync_playwright() as p:
        b, pg, erros = abrir(p)
        pg.goto(f'http://127.0.0.1:{s.server_address[1]}/aro3d.html'); pg.wait_for_function('window.pronto === true', timeout=60000)
        for i in range(N * S): (d / f'{i:04d}.png').write_bytes(quadro(pg, i * 45 / N))
        b.close()
    s.shutdown()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', str(SAIDA / 'giro.mp4')], check=True)
    print(SAIDA / 'giro.mp4')


if __name__ == '__main__':
    {'comparar': lambda: comparar(), 'giro': lambda: giro(int(sys.argv[2]), int(sys.argv[3]))}[sys.argv[1]]()
