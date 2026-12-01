"""O olho do aro em camadas (dono 01/12, opção B): CONTORNO = a imagem do Flow (olho sem íris); ÍRIS = recortada
do olho aprovado pela borda do próprio círculo (não encosta no contorno: nada é completado). A íris fica presa numa
BOLA invisível atrás do contorno: olhar para um lado = a bola gira; a íris anda e fica mais estreita na direção em
que vira (o ângulo), e o contorno a corta por dentro.
python3 olho.py demo   -> saida/olho_olhando.mp4 + saida/olho_olhando_quadros.jpg"""
import sys, math, pathlib, subprocess, numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'; F = AQUI / 'flow'
BOLA = 300.0          # raio da bola do olho, em px da imagem do Flow (1376x768)


def _fundo(e):
    return np.median(np.concatenate([e[:40, :40], e[:40, -40:], e[-40:, :40], e[-40:, -40:]]).reshape(-1, 3), 0)


class Olho:
    def __init__(self):
        o = np.asarray(Image.open(F / 'olho-flow-original.png').convert('RGB')).astype(np.float32)
        c = np.asarray(Image.open(F / 'olho-contorno-flow.png').convert('RGB')).astype(np.float32)
        self.fundo = _fundo(c)
        self.contorno = c
        d = np.clip(o - c, 0, 255); L = d.mean(2); ys, xs = np.nonzero(L > 80)
        self.c = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)     # centro do olho (da íris em repouso)
        yy, xx = np.mgrid[0:768, 0:1376]; r = np.hypot(xx - self.c[0], yy - self.c[1])
        w = np.clip((150 - r) / 22, 0, 1)                                   # a borda do círculo da íris + o brilho dela
        self.iris = d * w[..., None]
        # por dentro do contorno: a área da amêndoa, sem a linha (é ali que a íris aparece)
        linha = c.mean(2) > 120
        amendoa = nd.binary_fill_holes(nd.binary_closing(linha, iterations=3))
        dentro = amendoa & ~nd.binary_dilation(linha, iterations=2)
        self.dentro = nd.gaussian_filter(dentro.astype(np.float32), 1.5)

    def imagem(self, yaw=0.0, pitch=0.0):
        """yaw > 0 olha para a esquerda da tela; pitch > 0 olha para cima (graus)."""
        a, b = math.radians(yaw), math.radians(pitch)
        g = np.array([-math.sin(a) * math.cos(b), -math.sin(b), math.cos(a) * math.cos(b)])  # tela: x direita, y baixo
        off = BOLA * g[:2]
        n = math.hypot(g[0], g[1])
        if n < 1e-6: A = np.eye(2)
        else:
            u = g[:2] / n; R = np.array([[u[0], -u[1]], [u[1], u[0]]])
            A = R @ np.diag([g[2], 1.0]) @ R.T                            # estreita na direção em que a bola vira
        cx, cy = self.c
        M = np.zeros((2, 3), np.float32); M[:, :2] = A
        M[:, 2] = np.array([cx, cy]) + off - A @ np.array([cx, cy])
        iris = cv2.warpAffine(self.iris, M, (1376, 768), flags=cv2.INTER_LINEAR, borderValue=0)
        return np.clip(self.contorno + iris * self.dentro[..., None], 0, 255)


def suave(t):
    return (1 - math.cos(math.pi * max(0, min(1, t)))) / 2


def demo(qps=24):
    ol = Olho()
    roteiro = [(0, 0, 0.5), (35, 0, 0.8), (35, 0, 0.6), (0, 0, 0.8), (-35, 0, 0.8), (-35, 0, 0.6), (0, 0, 0.6),
               (0, 22, 0.6), (0, 22, 0.4), (25, -18, 0.8), (25, -18, 0.4), (0, 0, 0.8), (0, 0, 0.4)]
    quadros = []; atual = (0, 0)
    for y, p, s in roteiro:
        n = max(1, round(s * qps))
        for i in range(1, n + 1):
            t = suave(i / n); quadros.append((atual[0] + (y - atual[0]) * t, atual[1] + (p - atual[1]) * t))
        atual = (y, p)
    d = SAIDA / 'quadros_olho'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i, (y, p) in enumerate(quadros):
        Image.fromarray(ol.imagem(y, p).astype(np.uint8)[150:620, 300:1076]).resize((776, 470)).save(d / f'{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%04d.png'), '-vf', 'pad=776:472',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / 'olho_olhando.mp4')], check=True)
    poses = [(0, 0), (35, 0), (-35, 0), (0, 22), (25, -18), (18, 0)]
    t = Image.new('RGB', (388 * 3, 235 * 2))
    for k, (y, p) in enumerate(poses):
        t.paste(Image.fromarray(ol.imagem(y, p).astype(np.uint8)[150:620, 300:1076]).resize((388, 235)), ((k % 3) * 388, (k // 3) * 235))
    t.save(SAIDA / 'olho_olhando_quadros.jpg', quality=90)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir(); print(SAIDA / 'olho_olhando.mp4', len(quadros) / qps, 's')


if __name__ == '__main__':
    {'demo': demo}[sys.argv[1]]()
