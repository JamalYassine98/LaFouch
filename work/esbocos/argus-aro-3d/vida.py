"""Vida no aro (dono 01/12, pontos 1 e 3): (1) a luz de cada olho do aro acende o cabelo e a testa logo embaixo,
na cor do olho; (3) de vez em quando UM olho do aro pisca (a piscada aprovada, a luz apagando junto).
Tudo no retrato aprovado, com o calmo aprovado (parado + passo de 1/8).
python3 vida.py   -> saida/vida_calmo_20s.mp4 + saida/vida_luz_comparacao.jpg"""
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
        th = math.radians(C.GEO['fase0'] + 45 * k + giro)
        _, _, cor, (x, y) = C.fonte_de_luz(texs[k], th)              # a luz sai da íris (e apaga quando ele pisca)
        peso = LUZ_FORCA * (1.0 if C.e_frente(th) else LUZ_TRAS)
        luz += peso * cor * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * LUZ_RAIO ** 2))[..., None]
    return luz * cab[..., None]


def roteiro_calmo(segundos, qps, dura_piscada, semente=157):
    """o calmo aprovado (giros e piscadas sorteados): devolve o giro de cada quadro, as piscadas
    (início s, olho, velocidade) e os passos do giro. Um lugar só: o retrato parado e os rostos do Flow usam o mesmo roteiro."""
    n = int(segundos * qps)
    # um toque de aleatoriedade em tudo (dono 01/12): o passo de 1/8 (2 s, aprovado) cai em tempos sorteados, e as
    # piscadas têm hora, olho, velocidade e às vezes uma piscada dupla sorteados — nada se repete no mesmo ritmo.
    # No app o sorteio é na hora; aqui a semente fixa deixa o teste repetível.
    rng = np.random.default_rng(semente)              # semente escolhida para o teste mostrar um giro lento e um rápido
    # o giro (dono 01/12): sempre da esquerda para a direita, mas QUANTO gira é sorteado (20° a 110°) e ele para em
    # QUALQUER ponto — o descanso é onde ele parou por último (o aro guarda o ângulo; nada volta a uma posição fixa).
    # A VELOCIDADE também é sorteada, à parte do tamanho: às vezes devagar (~15°/s), às vezes decidido (~60°/s).
    passos, t = [], rng.uniform(3.0, 6.0)
    while t < segundos - 2.5:
        graus = rng.uniform(20.0, 110.0)
        vel = rng.triangular(15.0, 32.0, 60.0)                       # graus por segundo, sorteada à parte
        dur = float(np.clip(graus / vel, 0.8, 4.0))                  # nem tranco (< 0,8 s) nem travado (> 4 s)
        passos.append((t, graus, dur)); t += dur + rng.uniform(3.5, 7.5)
    giros = []
    for i in range(n):
        t = i / qps; g = 0.0
        for p, graus, dur in passos:
            if t >= p + dur: g += graus
            elif t >= p: g += graus * (1 - math.cos(math.pi * (t - p) / dur)) / 2; break
            else: break
        giros.append(g)
    # piscadas: só olhos que aparecem (os da frente e os das pontas, nunca um atrás da cabeça), nunca o mesmo
    # lugar duas vezes seguidas, uma de cada vez, intervalo de 2 a 5 s
    def visiveis(g):
        ks = []
        for k in range(8):
            th = math.radians(C.GEO['fase0'] + 45 * k + g); x = C.tela(th)[0] - C.GEO['cx']
            if C.e_frente(th) or abs(x) > 200: ks.append((k, round(x / 60)))   # lugar na tela, de 60 em 60 px
        return ks
    piscadas, t, ultimo = [], rng.uniform(1.0, 2.5), None
    dura = dura_piscada
    while t < segundos - 1.5:
        g = giros[int(t * qps)]
        cand = [(k, lugar) for k, lugar in visiveis(g) if lugar != ultimo]
        k, ultimo = cand[rng.integers(len(cand))]
        vel = rng.uniform(0.8, 1.25)                                 # umas mais rápidas, outras mais lentas
        piscadas.append((t, k, vel))
        if rng.random() < 0.2:                                       # às vezes, uma piscada dupla
            piscadas.append((t + dura / vel + 0.12, k, vel * 1.1))
        t = piscadas[-1][0] + rng.uniform(2.0, 5.0)
    return giros, piscadas, passos


def texturas_no_quadro(t, qps, piscadas, olho_aro, pisc):
    """as 8 texturas de olho no instante t: o olho aprovado, ou o quadro da piscada de quem está piscando."""
    texs = [olho_aro] * 8
    for tp, k, vel in piscadas:
        j = int(round((t - tp) * qps * vel))
        if 0 <= j < len(pisc) and t >= tp: texs[k] = pisc[j]
    return texs


def calmo_com_vida(segundos=20, qps=24):
    metal, olho_aro, _ = C.ler(); I, fundo = C.cabeca(); aro = C.Aro(metal, olho_aro); cab = 1 - fundo
    tex = Textura(); pisc = [tex(q) for q in O.piscada(O.Olho())]
    n = segundos * qps
    giros, piscadas, passos = roteiro_calmo(segundos, qps, len(pisc) / qps)
    d = SAIDA / 'quadros_vida'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    print('giros (início s, graus, duração s):', [(round(p, 1), round(gr), round(d, 1)) for p, gr, d in passos]); print('piscadas (s, olho, vel):', [(round(a, 1), k, round(v, 2)) for a, k, v in piscadas])
    for i in range(n):
        t = i / qps; texs = texturas_no_quadro(t, qps, piscadas, olho_aro, pisc)
        Ii = C.luz_suave(I, luz_na_cabeca(texs, giros[i], cab))
        q = C.Aro.juntar(Ii, fundo, *aro.partes(giros[i], texs))
        Image.fromarray(q.astype(np.uint8)).save(d / f'{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / f'vida_calmo_{segundos}s.mp4')], check=True)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir()
    # comparação parada: sem a luz no cabelo x com a luz
    sem = C.Aro.juntar(I, fundo, *aro.partes(0)); com = C.Aro.juntar(C.luz_suave(I, luz_na_cabeca([olho_aro] * 8, 0, cab)), fundo, *aro.partes(0))
    C.painel([(Image.fromarray(sem.astype(np.uint8)), 'ANTES · sem a luz dos olhos no cabelo'),
              (Image.fromarray(com.astype(np.uint8)), 'PROPOSTA · a luz dos olhos acende o cabelo')], (380, 80, 900, 400), SAIDA / 'vida_luz_comparacao.jpg')
    print(SAIDA / f'vida_calmo_{segundos}s.mp4')


if __name__ == '__main__':
    calmo_com_vida()
