"""Teste (dono 01/12): a cabeça do Argus se mexe e o aro vai JUNTO, no mesmo quadro (a cabeça é o centro, sem
atraso), com os olhos orbitando dentro do aro (calmo). O movimento vem do vídeo antigo 'ouvindo' do Flow, medido
pela posição e inclinação do aro antigo (ajuste_aro_antigo.py) — só os números; nenhuma imagem do vídeo entra.
A cabeça é o retrato sem aro aprovado; só dá para mover e inclinar (uma foto não assente nem vira o rosto).
python3 movimento.py ouvindo 10   -> saida/movimento_ouvindo_10s.mp4"""
import sys, math, json, pathlib, subprocess, cv2, numpy as np
from PIL import Image
from scipy import ndimage as nd
import camadas as C

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'


def movimento(nome, n):
    """deslocamento (dx, dy) e inclinação (graus) por quadro, em relação ao quadro 0, sem o tremido do Flow."""
    p = np.array(json.loads((SAIDA / f'{nome}_aro_antigo.json').read_text()))
    m = np.stack([p[:, 0] - p[0, 0], p[:, 1] - p[0, 1], p[:, 5] - p[0, 5]], 1)
    m = nd.gaussian_filter1d(m, 3, axis=0, mode='nearest')          # o aro do Flow tremia sozinho ~0,9°
    if n > len(m): m = np.concatenate([m, np.repeat(m[-1:], n - len(m), 0)])   # depois do fim: fica parado
    return m[:n]


def calmo_giros(n, qps, pausas=(3, None), passo_s=2.0):
    a = round(pausas[0] * qps); b = round(passo_s * qps)
    return [0.0] * a + [45 * (1 - math.cos(math.pi * i / b)) / 2 for i in range(1, b + 1)] + [45.0] * (n - a - b)


def rodar(nome, segundos, qps=24):
    n = int(segundos * qps)
    metal, olho, _ = C.ler(); I, fundo = C.cabeca(); aro = C.Aro(metal, olho)
    B = np.asarray(Image.open(SAIDA / 'fundo_flow.png').convert('RGB')).astype(np.float32)
    cab = 1 - fundo                                                 # 1 onde é o Argus
    cx, cy = C.GEO['cx'], C.GEO['cy']                               # o centro do aro: em volta dele a cabeça inclina
    mov = movimento(nome, n); gir = calmo_giros(n, qps)
    d = SAIDA / 'quadros_mov'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i in range(n):
        dx, dy, ang = mov[i]
        M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0); M[0, 2] += dx; M[1, 2] += dy   # um movimento só, para os dois
        w = lambda im: cv2.warpAffine(im, M, (1280, 720), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        cab_i = np.clip(w(cab.astype(np.float32)), 0, 1)
        Ii = B * (1 - cab_i[..., None]) + w(I) * cab_i[..., None]   # a cabeça movida sobre o fundo parado
        tras, a, metal_f, olhos_f = aro.partes(gir[i])               # os olhos já orbitando dentro do aro...
        tras, a, metal_f, olhos_f = w(tras), w(a[..., 0])[..., None], w(metal_f), w(olhos_f)   # ...e o aro vai com a cabeça
        out = C.Aro.juntar(Ii, 1 - cab_i, tras, a, metal_f, olhos_f)
        Image.fromarray(out.astype(np.uint8)).save(d / f'{i:04d}.png')
    destino = SAIDA / f'movimento_{nome}_{segundos}s.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(destino)], check=True)
    print(destino, 'inclinação máx %.2f°, deslocamento máx %.1f px' % (abs(mov[:, 2]).max(), np.hypot(mov[:, 0], mov[:, 1]).max()))


if __name__ == '__main__':
    rodar(sys.argv[1], int(sys.argv[2]))
