"""Passo inteiro do aro feito de UM meio passo uniforme do Flow + o mesmo trecho espelhado e tocado ao contrário.
As duas emendas caem em posições simétricas (o quadro e o seu espelho são iguais), então os olhos não escorregam.
python3 espelho.py A B  (A e B = quadros simétricos do aro-girando.mp4, meio passo entre eles)"""
import sys, pathlib, subprocess, numpy as np
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import volta as v
AQUI = pathlib.Path(__file__).resolve().parent

def montar(A, B, passos=6):
    fs = v.quadros()
    ida = [(k, 0) for k in range(A, B)]                 # A .. B-1
    volta = [(k, 1) for k in range(B, A, -1)]           # espelho de B .. A+1
    passo = ida + volta                                  # depois do último vem A de novo
    d = v.TMP / f'espelho_{A}_{B}'; d.mkdir(parents=True, exist_ok=True)
    for p in d.glob('*.png'): p.unlink()
    cache = {}
    def img(k, e):
        if (k, e) not in cache:
            im = Image.open(fs[k]).convert('RGB'); cache[(k, e)] = im.transpose(Image.FLIP_LEFT_RIGHT) if e else im
        return cache[(k, e)]
    seq = passo * passos
    for i, (k, e) in enumerate(seq): img(k, e).save(d / f'{i:04d}.png')
    out = AQUI / f'volta_espelho_{A}_{B}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', str(d / '%04d.png'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', str(out)], check=True)
    # PROVA: olhos da saída, quadro a quadro, por um passo inteiro + a emenda para o passo seguinte
    E = [v.olhos(np.array(img(k, e).convert('L')).astype(float)) for k, e in passo + passo[:1]]
    ps = [v.deslocamento(a, b)[0] for a, b in zip(E, E[1:])]
    sp = [v.deslocamento(a, b)[1] for a, b in zip(E, E[1:])]
    j1 = len(ida) - 1
    print('passo = %d quadros (%.2f s por olho, volta inteira %.1f s)' % (len(passo), len(passo) / 24, 8 * len(passo) / 24))
    print('PROVA px/quadro: mediana %.2f · mín %.2f · máx %.2f · desvio %.2f' % (np.median(ps), min(ps), max(ps), np.std(ps)))
    print('  emenda do meio (B): %.2f px · emenda do fim (A): %.2f px · olhos discordando no máx %.2f px' % (ps[j1], ps[-1], max(sp)))
    print(out)

if __name__ == '__main__':
    montar(int(sys.argv[1]), int(sys.argv[2]))
