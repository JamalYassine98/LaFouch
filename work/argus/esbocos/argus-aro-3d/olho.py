"""O olho do aro em camadas (dono 01/12, opção B): CONTORNO = a imagem do Flow (olho sem íris); ÍRIS = olho aprovado
− contorno, pixel por pixel, redonda (flow/olho-iris-subtraida.png). A íris fica presa numa
BOLA invisível atrás do contorno: olhar para um lado = a bola gira; a íris anda e fica mais estreita na direção em
que vira (o ângulo), e o contorno a corta por dentro.
python3 olho.py demo   -> saida/olho_olhando.mp4 + saida/olho_olhando_quadros.jpg"""
import sys, math, pathlib, subprocess, numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'; F = AQUI / 'flow'
BOLA = 300.0          # raio da bola do olho, em px da imagem do Flow (1376x768)


class Olho:
    def __init__(self):
        c = np.asarray(Image.open(F / 'olho-contorno-flow.png').convert('RGB')).astype(np.float32)
        self.contorno = c
        # a íris = olho aprovado − contorno, redonda (flow/olho-iris-subtraida.png); centro = o do olho em repouso
        self.iris = np.asarray(Image.open(F / 'olho-iris-subtraida.png').convert('RGB')).astype(np.float32)
        ys, xs = np.nonzero(self.iris.mean(2) > 80); self.c = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
        # por dentro do contorno: a área da amêndoa sem a linha — a íris (e o brilho dela) só aparece ali;
        # o contorno não se mexe, então esse corte é fixo e nada da íris passa para fora
        linha = c.mean(2) > 120
        amendoa = nd.binary_fill_holes(nd.binary_closing(linha, iterations=3))
        dentro = amendoa & ~nd.binary_dilation(linha, iterations=3)
        self.dentro = nd.gaussian_filter(dentro.astype(np.float32), 2.0)
        self._yy, self._xx = [v.astype(np.float32) for v in np.mgrid[0:768, 0:1376]]

    def imagem(self, yaw=0.0, pitch=0.0):
        """yaw > 0 olha para a esquerda da tela; pitch > 0 olha para cima (graus).
        3D: a íris está pintada na frente de uma BOLA (a imagem dela é a bola vista de frente). Para olhar, a bola
        gira; cada ponto da tela pega a cor do ponto da bola que ficou ali. A parte que vira para longe aperta mais
        que a do meio, como num olho de verdade."""
        a, b = math.radians(yaw), math.radians(pitch)
        Ry = np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]])
        Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
        Rt = (Rx @ Ry).T                                    # da tela de volta para a bola em repouso
        cx, cy = self.c
        X = self._xx - cx; Y = self._yy - cy; z2 = BOLA ** 2 - X ** 2 - Y ** 2
        Z = np.sqrt(np.maximum(z2, 0))
        P0 = np.tensordot(Rt, np.stack([X, Y, Z]), axes=1)  # o ponto da bola, antes de girar
        ok = (z2 > 0) & (P0[2] > 0)
        mx = np.where(ok, cx + P0[0], -10).astype(np.float32); my = np.where(ok, cy + P0[1], -10).astype(np.float32)
        iris = cv2.remap(self.iris, mx, my, cv2.INTER_LINEAR, borderValue=0)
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
