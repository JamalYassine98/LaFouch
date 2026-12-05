"""Grava o esboço do aro: folha de quadros (JPG) e o filme (MP4) de todos os comportamentos.
python3 render.py folha | filme   (saída em ./saida/)"""
import sys, os, subprocess, base64, pathlib
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = AQUI / 'saida'; SAIDA.mkdir(exist_ok=True)

CENAS = [  # (estado, segundos, título, frase)
    ('chegar', 3.5, 'Ao chegar', 'A Mesa abre: os olhos acendem do primeiro ao último e o aro dá meia volta.'),
    ('parado', 5.0, 'Parado', 'Quieto. O brilho respira devagar; de vez em quando um olho pisca.'),
    ('ouvindo', 4.0, 'Ouvindo', 'Os olhos se viram para quem está falando.'),
    ('pensando', 5.0, 'Pensando', 'Balança de leve; um brilho lento passa de olho em olho.'),
    ('conferindo', 4.5, 'Conferindo', 'Apagam e acendem um a um — cada olho é uma conferência de verdade.'),
    ('grande', 6.0, 'Conferência grande', 'Gira devagar, depois mais rápido; a velocidade é o progresso. Desacelera e para.'),
    ('selo', 3.5, 'Selo dado', 'Uma volta rápida, brilho forte, e para no descanso — junto do aceno da cabeça.'),
    ('alerta', 4.0, 'Alerta', 'Freia com um pequeno tranco; só o olho do problema fica aceso, olhando para você.'),
    ('toque', 4.5, 'Tocar no aro', 'O olho tocado vem para a frente e mostra o nome e o último resultado.'),
    ('conta', 3.5, 'Conta de olhos', 'Olhos acesos = conferências que passaram · âmbar = atenção · apagado = ainda não conferiu.'),
]
QUADRO_FOLHA = {'chegar': .55, 'parado': .3, 'ouvindo': .5, 'pensando': .4, 'conferindo': .45,
                'grande': .5, 'selo': .4, 'alerta': .6, 'toque': .5, 'conta': .5}

def abre(p):
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 720})
    pg.goto((AQUI / 'aro.html').as_uri()); pg.evaluate('window.pronto'); return b, pg

def png(pg):
    return pg.locator('#c').screenshot(type='png')

def folha():
    from PIL import Image, ImageDraw, ImageFont
    with sync_playwright() as p:
        b, pg = abre(p); fotos = []
        for est, D, tit, fr in CENAS:
            pg.evaluate('([e,t,D,ti,f])=>quadro(e,t,D,false,ti,f)', [est, D * QUADRO_FOLHA[est], D, tit, fr])
            f = SAIDA / f'q_{est}.png'; f.write_bytes(png(pg)); fotos.append(f)
        pg.evaluate("()=>quadro('parado',0,5,true,'Reduzir movimento ligado','O aro fica parado no descanso; só o brilho muda.')")
        f = SAIDA / 'q_reduzir.png'; f.write_bytes(png(pg)); fotos.append(f); b.close()
    hoje = AQUI.parent / 'mesa-stella' / 'retratos' / '169' / 'argus.jpg'
    W, H, M = 640, 360, 24
    fonte = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 30)
    fonte2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf', 22)
    itens = [('HOJE · o aro vem pintado no vídeo', hoje)] + [('PROPOSTA', f) for f in fotos]
    cols, linhas = 3, (len(itens) + 2) // 3
    folha = Image.new('RGB', (M + cols * (W + M), 110 + linhas * (H + 52) + 90), (245, 242, 240))
    d = ImageDraw.Draw(folha)
    d.text((M, 28), 'Esboço · o aro do Argus em código (camada própria, por cima do rosto sem aro)', font=fonte, fill=(30, 25, 30))
    for k, (rot, f) in enumerate(itens):
        x = M + (k % cols) * (W + M); y = 110 + (k // cols) * (H + 52)
        d.text((x, y), rot, font=fonte2, fill=(144, 61, 111) if rot == 'PROPOSTA' else (90, 90, 90))
        folha.paste(Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS), (x, y + 30))
    d.text((M, folha.height - 70), 'O rosto é só um retrato parado aqui; nos vídeos (Flow) ele pisca, acena e sorri, e o aro acompanha a cabeça.', font=fonte2, fill=(40, 40, 40))
    d.text((M, folha.height - 40), 'Cores: azul-gelo = em ordem · âmbar = atenção · vermelho = problema. Um olho por parte do sistema (8).', font=fonte2, fill=(40, 40, 40))
    out = SAIDA / 'esboco_aro_folha.jpg'; folha.save(out, quality=90); print(out)

def filme(fps=24):
    tmp = SAIDA / 'quadros'; tmp.mkdir(exist_ok=True)
    for f in tmp.glob('*.png'): f.unlink()
    n = 0
    with sync_playwright() as p:
        b, pg = abre(p)
        for est, D, tit, fr in CENAS:
            for k in range(int(D * fps)):
                pg.evaluate('([e,t,D,ti,f])=>quadro(e,t,D,false,ti,f)', [est, k / fps, D, tit, fr])
                (tmp / f'{n:05d}.png').write_bytes(png(pg)); n += 1
        b.close()
    out = SAIDA / 'esboco_aro_comportamentos.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', str(tmp / '%05d.png'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', str(out)], check=True)
    for f in tmp.glob('*.png'): f.unlink()
    print(out, n, 'quadros')

if __name__ == '__main__':
    {'folha': folha, 'filme': filme}[sys.argv[1]]()
