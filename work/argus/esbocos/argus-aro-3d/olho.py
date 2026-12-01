"""O olho do aro em camadas (dono 01/12, opção B): CONTORNO = a imagem do Flow (olho sem íris); ÍRIS = olho aprovado
− contorno, pixel por pixel, redonda (flow/olho-iris-subtraida.png). A íris fica presa numa
BOLA invisível atrás do contorno: olhar para um lado = a bola gira; a íris anda e fica mais estreita na direção em
que vira (o ângulo), e o contorno a corta por dentro.
python3 olho.py demo   -> saida/olho_olhando.mp4 + saida/olho_olhando_quadros.jpg"""
import sys, math, pathlib, subprocess, numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'; F = AQUI / 'flow'
BOLA = 300.0          # raio da bola do olho, em px da imagem do Flow (1376x768) — para os lados
BOLA_V = 170.0        # raio da bola para cima e para baixo (a amêndoa é baixa)


class Olho:
    SOPRO = (10.0, 55.0)  # quanto o brilho da íris se espalha (px): perto e cauda longa

    def __init__(self):
        c = np.asarray(Image.open(F / 'olho-contorno-flow.png').convert('RGB')).astype(np.float32)
        self.contorno = c
        # a íris = olho aprovado − contorno, redonda (flow/olho-iris-subtraida.png); centro = o do olho em repouso
        self.iris = np.asarray(Image.open(F / 'olho-iris-subtraida.png').convert('RGB')).astype(np.float32)
        ys, xs = np.nonzero(self.iris.mean(2) > 80); self.c = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
        # o brilho NÃO fica pintado na bola (perto da borda dela ele se espremia e virava sujeira): na bola vai só o
        # disco da íris; o brilho é a luz que esse disco solta, refeito na tela depois do giro, com a força medida
        # no olho aprovado
        yy, xx = np.mgrid[0:768, 0:1376]; r = np.hypot(xx - self.c[0], yy - self.c[1])
        self.disco = np.clip((131 - r) / 2, 0, 1).astype(np.float32)         # onde é íris (1) e onde não é (0)
        self.iris = self.iris * self.disco[..., None]
        # o brilho do aprovado tem uma parte perto e uma cauda longa: duas manchas suaves, forças medidas
        anel = ((r > 133) & (r < 230) & (np.abs(yy - self.c[1]) < 110))[..., None]
        o = np.asarray(Image.open(F / 'olho-flow-original.png').convert('RGB')).astype(np.float32)
        alvo = np.clip(o - c, 0, 255)
        B = [cv2.GaussianBlur(self.iris, (0, 0), s_) for s_ in self.SOPRO]
        Amat = np.stack([b_[anel[..., 0]].ravel() for b_ in B], 1); y_ = alvo[anel[..., 0]].ravel()
        self.forca = np.linalg.lstsq(Amat, y_, rcond=None)[0].clip(0)
        # por dentro do contorno: a área da amêndoa sem a linha — a íris (e o brilho dela) só aparece ali;
        # o contorno não se mexe, então esse corte é fixo e nada da íris passa para fora
        # O corte pela linha usa a PRÓPRIA linha do Flow, que já vem suave (sem degrau): quanto mais claro o ponto
        # da linha, mais ele cobre a íris. Um corte feito com contas de pixel inteiro deixava uma linha preta
        # serrilhada entre a íris e o contorno.
        Lc = c.mean(2)
        linha = Lc > 120
        amendoa = nd.binary_fill_holes(nd.binary_closing(linha, iterations=3))
        # medido na imagem do Flow: o miolo da linha passa de ~180, o brilho colado nela fica abaixo de ~120
        cobre = np.clip((Lc - 120) / 60, 0, 1)                                          # 1 em cima da linha
        self.dentro = nd.gaussian_filter(nd.binary_erosion(amendoa, iterations=2).astype(np.float32), 1.0) * (1 - cobre)
        self._yy, self._xx = [v.astype(np.float32) for v in np.mgrid[0:768, 0:1376]]

    def _bola(self, imgs, R, Rt):
        """gira a bola de raio R (Rt = da tela de volta para a bola em repouso) e devolve as imagens viradas."""
        cx, cy = self.c
        X = self._xx - cx; Y = self._yy - cy; z2 = R ** 2 - X ** 2 - Y ** 2
        Z = np.sqrt(np.maximum(z2, 0))
        P0 = np.tensordot(Rt, np.stack([X, Y, Z]), axes=1)  # o ponto da bola, antes de girar
        ok = (z2 > 0) & (P0[2] > 0)
        mx = np.where(ok, cx + P0[0], -10).astype(np.float32); my = np.where(ok, cy + P0[1], -10).astype(np.float32)
        return [cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderValue=0) for im in imgs]

    def imagem(self, yaw=0.0, pitch=0.0):
        """yaw > 0 olha para a esquerda da tela; pitch > 0 olha para cima (graus).
        3D: a íris está pintada na frente de uma BOLA (a imagem dela é a bola vista de frente). Para olhar, a bola
        gira; cada ponto da tela pega a cor do ponto da bola que ficou ali. A parte que vira para longe aperta mais
        que a do meio, como num olho de verdade.
        Para os lados: a bola grande (BOLA) — aprovada pelo dono 01/12 ('perfeito' para os lados e a diagonal).
        Para cima e para baixo: a amêndoa é baixa, então o giro vertical usa uma bola menor (BOLA_V): a íris anda
        menos e vira mais, sem sumir sob a linha."""
        a, b = math.radians(yaw), math.radians(pitch)
        imgs = [self.iris, self.disco]
        if abs(b) > 1e-6:
            Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
            imgs = self._bola(imgs, BOLA_V, Rx.T)
        if abs(a) > 1e-6:
            Ry = np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]])
            imgs = self._bola(imgs, BOLA, Ry.T)
        iris, disco = imgs[0], imgs[1][..., None]
        brilho = sum(f * cv2.GaussianBlur(iris, (0, 0), s_) for f, s_ in zip(self.forca, self.SOPRO)) * (1 - disco)
        return np.clip(self.contorno + (iris + brilho) * self.dentro[..., None], 0, 255)


PISCA = (5, 23)       # os quadros da piscada no vídeo do Flow (flow/olho-piscando-flow.mp4): fecha em 5-15, abre em 16-22


def piscada(olho):
    """a piscada: o contorno fechando do vídeo do Flow (sem pálpebra, aprovado 01/12) e a LUZ APAGANDO JUNTO (dono):
    quanto mais fechado, mais fraca a luz do olho. A abertura é medida em cada quadro do próprio vídeo."""
    cap = cv2.VideoCapture(str(F / 'olho-piscando-flow.mp4')); qs = []
    while True:
        ok, f = cap.read()
        if not ok: break
        qs.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2RGB), (1376, 768), interpolation=cv2.INTER_LANCZOS4).astype(np.float32))
    def abertura(q):
        col = q.mean(2)[:, int(olho.c[0])]; ys = np.nonzero(col > 170)[0]
        return ys.max() - ys.min() if len(ys) else 0
    aberto, fundo = abertura(qs[0]), np.median(qs[0][:40, :40].reshape(-1, 3), 0)
    fechado = min(abertura(q) for q in qs[PISCA[0]:PISCA[1]])
    saida = []
    for q in qs[PISCA[0]:PISCA[1]]:
        f = (abertura(q) - fechado) / max(aberto - fechado, 1)                  # 1 aberto, 0 fechado
        saida.append(np.clip(fundo + (q - fundo) * (0.25 + 0.75 * f), 0, 255))   # a luz apaga junto
    return saida


def suave(t):
    return (1 - math.cos(math.pi * max(0, min(1, t)))) / 2


def demo(qps=24):
    ol = Olho()
    roteiro = [(0, 0, 0.5), (28, 0, 0.8), (28, 0, 0.6), (0, 0, 0.8), (-28, 0, 0.8), (-28, 0, 0.6), (0, 0, 0.6),
               (0, 25, 0.6), (0, 25, 0.4), (0, -25, 0.8), (0, -25, 0.4), (25, -18, 0.8), (25, -18, 0.4), (0, 0, 0.8), (0, 0, 0.4)]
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
    poses = [(0, 0), (28, 0), (-28, 0), (0, 25), (0, -25), (25, -18)]
    t = Image.new('RGB', (388 * 3, 235 * 2))
    for k, (y, p) in enumerate(poses):
        t.paste(Image.fromarray(ol.imagem(y, p).astype(np.uint8)[150:620, 300:1076]).resize((388, 235)), ((k % 3) * 388, (k // 3) * 235))
    t.save(SAIDA / 'olho_olhando_quadros.jpg', quality=90)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir(); print(SAIDA / 'olho_olhando.mp4', len(quadros) / qps, 's')


def demo_piscar(qps=24):
    ol = Olho(); pisc = piscada(ol); qs = []
    parado = lambda n, y=0, p=0: [ol.imagem(y, p)] * n
    def ir(de, para, s):
        n = round(s * qps); return [ol.imagem(de[0] + (para[0] - de[0]) * suave(i / n), de[1] + (para[1] - de[1]) * suave(i / n)) for i in range(1, n + 1)]
    qs += parado(18) + pisc + parado(16) + ir((0, 0), (22, 0), 0.6) + parado(14, 22) + ir((22, 0), (0, 0), 0.6) + parado(10) + pisc + parado(18)
    d = SAIDA / 'quadros_pisca'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i, q in enumerate(qs): Image.fromarray(q.astype(np.uint8)[150:620, 300:1076]).save(d / f'{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%04d.png'), '-vf', 'pad=776:472',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / 'olho_piscando.mp4')], check=True)
    t = Image.new('RGB', (388 * 6, 235))
    for k, i in enumerate(range(0, len(pisc), 3)): t.paste(Image.fromarray(pisc[i].astype(np.uint8)[150:620, 300:1076]).resize((388, 235)), (388 * k, 0))
    t.save(SAIDA / 'olho_piscando_quadros.jpg', quality=90)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir(); print(SAIDA / 'olho_piscando.mp4', len(qs) / qps, 's')


if __name__ == '__main__':
    {'demo': demo, 'piscar': demo_piscar}[sys.argv[1]]()
