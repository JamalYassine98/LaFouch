"""Vida no aro (dono 01/12, pontos 1 e 3): (1) a luz de cada olho do aro acende o cabelo e a testa logo embaixo,
na cor do olho; (3) de vez em quando UM olho do aro pisca (a piscada aprovada, a luz apagando junto).
Tudo no retrato aprovado, com o calmo aprovado (parado + passo de 1/8).
python3 vida.py   -> saida/vida_calmo_15s.mp4 + saida/vida_luz_comparacao.jpg"""
import math, pathlib, subprocess, numpy as np
from PIL import Image
import camadas as C, olho as O

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'
LUZ_RAIO = 48.0       # até onde a luz de um olho chega no cabelo (px)
LUZ_FORCA = 1.4       # quanto ela clareia: com o olho aberto, ~60 pontos no cabelo bem embaixo dele (de 255)
LUZ_TRAS = 0.35       # os olhos da metade de trás estão atrás da cabeça: iluminam menos


class Textura:
    """leva uma imagem do olho grande (1376x768, a do olho.py) para o tamanho do olho no aro, do mesmo jeito que
    o olho aprovado do aro foi feito (saida/olho.png): fundo tirado, mesmo recorte, mesma escala."""
    def __init__(self):
        e = np.asarray(Image.open(O.F / 'olho-flow-original.png').convert('RGB')).astype(np.float32)
        e = np.clip(e - self._fundo(e), 0, 255); L = e.mean(2); ys, xs = np.nonzero(L > 4)
        cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
        ml, ma = max(xs.max() - cx, cx - xs.min()) + 8, max(ys.max() - cy, cy - ys.min()) + 8
        self.caixa = (int(cx - ml), int(cy - ma), int(cx + ml), int(cy + ma))
        self.tam = Image.open(SAIDA / 'olho.png').size

    @staticmethod
    def _fundo(e):
        return np.median(np.concatenate([e[:40, :40], e[:40, -40:], e[-40:, :40], e[-40:, -40:]]).reshape(-1, 3), 0)

    def __call__(self, e):
        e = np.clip(e - self._fundo(e), 0, 255)
        x0, y0, x1, y1 = self.caixa
        return np.asarray(Image.fromarray(e[y0:y1, x0:x1].round().astype(np.uint8)).resize(self.tam, Image.LANCZOS)).astype(np.float32)


def luz_na_cabeca(texs, giro, cab):
    """a luz que cada olho joga no cabelo: mais perto, mais luz; na cor e na força do olho naquele quadro."""
    yy, xx = np.mgrid[0:720, 0:1280].astype(np.float32); luz = np.zeros((720, 1280, 3), np.float32)
    for k in range(8):
        th = math.radians(C.GEO['fase0'] + 45 * k + giro); x, y = C.tela(th)
        t = texs[k]; cor = t.reshape(-1, 3).mean(0)                 # a luz média do olho (apaga quando ele pisca)
        peso = LUZ_FORCA * (1.0 if C.e_frente(th) else LUZ_TRAS)
        luz += peso * cor * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * LUZ_RAIO ** 2))[..., None]
    return luz * cab[..., None]


def calmo_com_vida(segundos=15, qps=24):
    metal, olho_aro, _ = C.ler(); I, fundo = C.cabeca(); aro = C.Aro(metal, olho_aro); cab = 1 - fundo
    tex = Textura(); pisc = [tex(q) for q in O.piscada(O.Olho())]
    n = segundos * qps
    # o calmo aprovado: parado e, de vez em quando, um passo de 1/8 em 2 s (aqui aos 5 s e aos 11 s)
    giros, base = [], 0.0
    passos = [5.0, 11.0]
    for i in range(n):
        t = i / qps; g = base
        for p in passos:
            if t >= p + 2: g = 45 * (passos.index(p) + 1)
            elif t >= p: g = 45 * passos.index(p) + 45 * (1 - math.cos(math.pi * (t - p) / 2)) / 2; break
        giros.append(g)
    # as piscadas, ALEATÓRIAS (dono 01/12): quem pisca e quando é sorteado; regras: só olhos que aparecem (os da
    # frente e os das pontas, nunca um atrás da cabeça), nunca o mesmo lugar duas vezes seguidas, uma de cada vez,
    # intervalo entre 2 e 5 s. No app o sorteio é na hora; aqui a semente fixa deixa o teste repetível.
    rng = np.random.default_rng(7)
    def visiveis(g):
        ks = []
        for k in range(8):
            th = math.radians(C.GEO['fase0'] + 45 * k + g); x = C.tela(th)[0] - C.GEO['cx']
            if C.e_frente(th) or abs(x) > 200: ks.append((k, round(x / 60)))   # lugar na tela, de 60 em 60 px
        return ks
    piscadas, t, ultimo = [], rng.uniform(1.0, 2.5), None
    while t < segundos - 1:
        g = giros[int(t * qps)]
        cand = [(k, lugar) for k, lugar in visiveis(g) if lugar != ultimo]
        k, ultimo = cand[rng.integers(len(cand))]
        piscadas.append((t, k)); t += rng.uniform(2.0, 5.0)
    d = SAIDA / 'quadros_vida'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    print('piscadas (s, olho):', [(round(a, 1), k) for a, k in piscadas])
    for i in range(n):
        texs = [olho_aro] * 8; t = i / qps
        for tp, k in piscadas:
            j = int(round((t - tp) * qps))
            if 0 <= j < len(pisc): texs[k] = pisc[j]
        Ii = I + luz_na_cabeca(texs, giros[i], cab)
        q = C.Aro.juntar(Ii, fundo, *aro.partes(giros[i], texs))
        Image.fromarray(q.astype(np.uint8)).save(d / f'{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / 'vida_calmo_15s.mp4')], check=True)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir()
    # comparação parada: sem a luz no cabelo x com a luz
    sem = C.Aro.juntar(I, fundo, *aro.partes(0)); com = C.Aro.juntar(I + luz_na_cabeca([olho_aro] * 8, 0, cab), fundo, *aro.partes(0))
    C.painel([(Image.fromarray(sem.astype(np.uint8)), 'ANTES · sem a luz dos olhos no cabelo'),
              (Image.fromarray(com.astype(np.uint8)), 'PROPOSTA · a luz dos olhos acende o cabelo')], (380, 80, 900, 400), SAIDA / 'vida_luz_comparacao.jpg')
    print(SAIDA / 'vida_calmo_15s.mp4')


if __name__ == '__main__':
    calmo_com_vida()
