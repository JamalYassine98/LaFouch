"""Aro do Argus em camadas, tiradas da foto aprovada (aro-descanso-limpo.jpg).
  metal  = a foto sem os olhos (fica parado: um aro liso girando parece não se mexer)
  olho   = um olho de frente recortado da foto (olho + brilho, somado por luz)
  o 3D   = a régua GEO do aro3d.html diz onde cada olho fica a cada quadro e se está na frente (metade de cima) ou atrás da cabeça.
python3 camadas.py separar      -> saida/metal.png, saida/olhos.png, saida/olho.png, saida/camadas.jpg
python3 camadas.py descanso     -> saida/montado_descanso.png + saida/comparacao_camadas.jpg
python3 camadas.py giro N S     -> saida/giro_camadas.mp4 (N quadros por passo de 45°, S passos)"""
import sys, re, math, json, pathlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = AQUI / 'saida'; SAIDA.mkdir(exist_ok=True)
DESC = AQUI.parent / 'mesa-stella/retratos/169/aro-descanso-limpo.jpg'

# uma régua só: a mesma GEO do aro3d.html
_g = re.search(r'const GEO = \{([^}]*)\}', (AQUI / 'aro3d.html').read_text()).group(1)
GEO = {k.strip(): float(v) for k, v in (p.split(':') for p in _g.split(','))}
E = math.radians(GEO['elev'])
RY = GEO['R'] * math.sin(E)                      # meio-eixo vertical da elipse na tela
FAIXAS = (GEO['cy'] - GEO['h'] / 2 * math.cos(E), GEO['cy'] + GEO['h'] / 2 * math.cos(E))  # centro da faixa de cima e de baixo


def tela(th, Y=0.0):
    """ponto do aro (ângulo th, altura Y) -> (x, y) na tela; th=90° fica embaixo na tela (a metade de trás, ver e_frente)."""
    return (GEO['cx'] + GEO['R'] * math.cos(th), GEO['cy'] - Y * math.cos(E) + GEO['R'] * math.sin(th) * math.sin(E))


def carregar():
    return np.asarray(Image.open(DESC).convert('RGB')).astype(np.float32)


# ---------- 1. separar ----------
def achar_olhos(img):
    """centro de cada olho na foto: o ponto mais forte de azul-claro perto de onde a régua manda."""
    L = img.mean(2); az = img[..., 2] - img[..., 0]
    s = nd.gaussian_filter(L * (az > 8), 6)
    cs = []
    for k in range(8):
        th = math.radians(GEO['fase0'] + 45 * k); x0, y0 = tela(th)
        ys, xs = np.mgrid[int(y0) - 30:int(y0) + 31, int(x0) - 40:int(x0) + 41]
        w = s[ys, xs]; m = w >= w.max() * 0.7
        cs.append((float((xs * w)[m].sum() / w[m].sum()), float((ys * w)[m].sum() / w[m].sum()), th))
    return cs


def mascara_olhos(cs, ax=76, ay=56):
    H, W = 720, 1280; yy, xx = np.mgrid[0:H, 0:W]; m = np.zeros((H, W), bool)
    for x, y, th in cs:
        a = ax * max(abs(math.sin(th)), 0.7)
        m |= ((xx - x) / a) ** 2 + ((yy - y) / ay) ** 2 <= 1
    return m


def polar(xx, yy, yc):
    """coordenadas da elipse de uma faixa: ângulo phi e 'raio' rho (rho=1 em cima da faixa)."""
    u = (xx - GEO['cx']) / GEO['R']; v = (yy - yc) / RY
    return np.arctan2(v, u), np.hypot(u, v)


def amostra(img, x, y):
    return np.stack([nd.map_coordinates(img[..., c], [y, x], order=1, mode='nearest') for c in range(3)], -1)


def dist_faixa(xx, yy, yc):
    phi, rho = polar(xx, yy, yc)
    return np.abs(rho - 1) / np.hypot(np.cos(phi) / GEO['R'], np.sin(phi) / RY)   # distância em px até a faixa


def ao_longo(img, m, xs, ys, yc):
    """valor da faixa num ponto apagado: liga os dois lados da área apagada andando pela própria faixa
    (mesmo rho, mesma distância dela) — a faixa é igual em toda a volta."""
    phi, rho = polar(xs, ys, yc); lados = []
    for sinal in (-1, 1):
        ph = phi.copy(); ativo = np.ones(len(ph), bool)
        for _ in range(600):
            ph[ativo] += sinal * 0.002
            x = GEO['cx'] + GEO['R'] * rho * np.cos(ph); y = yc + RY * rho * np.sin(ph)
            xi = np.clip(np.round(x).astype(int), 0, 1279); yi = np.clip(np.round(y).astype(int), 0, 719)
            ativo &= m[yi, xi]
            if not ativo.any(): break
        ph += sinal * 0.004
        x = GEO['cx'] + GEO['R'] * rho * np.cos(ph); y = yc + RY * rho * np.sin(ph)
        lados.append((ph, amostra(img, x, y)))
    (p0, c0), (p1, c1) = lados
    t = ((phi - p0) / np.maximum(p1 - p0, 1e-6))[:, None]
    return c0 * (1 - t) + c1 * t


def tirar_olhos(img, m, larg=7.0):
    """o metal embaixo dos olhos: fundo liso + cada faixa continuada por ela mesma; onde as duas faixas
    se cruzam (nas pontas), fica a mais clara — metal por cima do fundo."""
    H, W = img.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
    longe = np.ones((H, W), bool)
    for yc in FAIXAS: longe &= dist_faixa(xx, yy, yc) > larg
    halo = nd.binary_dilation(m, iterations=40)       # o brilho do olho vai além do olho: fica fora da conta do fundo
    ok = (longe & ~halo).astype(np.float32)             # fundo de verdade: longe das faixas e do brilho dos olhos
    fundo = np.stack([nd.gaussian_filter(img[..., c] * ok, 60) for c in range(3)], -1) / np.maximum(nd.gaussian_filter(ok, 60), 1e-3)[..., None]
    out = img.copy(); ys, xs = np.nonzero(m); xf, yf = xs.astype(np.float64), ys.astype(np.float64)
    val = fundo[ys, xs]
    for yc in FAIXAS:
        d = dist_faixa(xf, yf, yc); sel = d <= larg
        if sel.any():
            v = ao_longo(img, m, xf[sel], yf[sel], yc)
            val[sel] = np.maximum(val[sel], v)
    out[ys, xs] = val
    return out


def separar():
    img = carregar(); cs = achar_olhos(img); m = mascara_olhos(cs)
    # o metal vem do Flow (a foto aprovada sem os olhos, Nano Banana Pro, 01/12); sem ela, o conserto por código
    mf = SAIDA / 'metal_flow.png'
    metal = np.asarray(Image.open(mf).convert('RGB')).astype(np.float32) if mf.exists() else tirar_olhos(img, m)
    olhos = np.clip(img - metal, 0, 255) * m[..., None]
    Image.fromarray(metal.round().astype(np.uint8)).save(SAIDA / 'metal.png')
    Image.fromarray(olhos.round().astype(np.uint8)).save(SAIDA / 'olhos.png')
    # o olho-modelo: o olho do Flow (um olho só, grande e nítido, fundo preto, Nano Banana Pro, 01/12),
    # diminuído até o contorno ter a largura do olho da frente na foto aprovada, sem o encurtamento do aro.
    fo = AQUI / 'flow' / 'olho-flow-original.png'
    e = np.asarray(Image.open(fo).convert('RGB')).astype(np.float32)
    fundo = np.median(np.concatenate([e[:40, :40], e[:40, -40:], e[-40:, :40], e[-40:, -40:]]).reshape(-1, 3), 0)
    e = np.clip(e - fundo, 0, 255)                                  # fundo preto de verdade: o olho soma luz
    L = e.mean(2); ys, xs = np.nonzero(L > 90); larg_flow = xs.max() - xs.min()
    x, y, th = cs[1]                                                # olho da frente (th 67,5°)
    d = np.clip(img - metal, 0, 255).mean(2)[int(y) - 25:int(y) + 25, int(x) - 50:int(x) + 50]
    yy_, xx_ = np.nonzero(d > 90); larg_foto = (xx_.max() - xx_.min()) / math.sin(th)
    esc = larg_foto / larg_flow
    ys, xs = np.nonzero(L > 4); cxf, cyf = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    meia_l, meia_a = max(xs.max() - cxf, cxf - xs.min()) + 8, max(ys.max() - cyf, cyf - ys.min()) + 8
    e = e[int(cyf - meia_a):int(cyf + meia_a), int(cxf - meia_l):int(cxf + meia_l)]
    tam = (2 * round(e.shape[1] * esc / 2) + 1, 2 * round(e.shape[0] * esc / 2) + 1)
    corte = np.asarray(Image.fromarray(e.round().astype(np.uint8)).resize(tam, Image.LANCZOS))
    print(f'olho do Flow: contorno {larg_flow}px -> {larg_foto:.1f}px (escala {esc:.4f}), textura {tam}')
    Image.fromarray(corte).save(SAIDA / 'olho.png')
    for x, y, th in cs: print(f'olho th={math.degrees(th):6.1f}  foto=({x:6.1f},{y:6.1f})  régua={tuple(round(v, 1) for v in tela(th))}')
    cx = (300, 90, 980, 390)
    painel([(Image.fromarray(img.astype(np.uint8)), 'APROVADO · foto do Flow'),
            (Image.fromarray(metal.round().astype(np.uint8)), 'CAMADA 1 · o metal sem os olhos (Flow)'),
            (Image.fromarray(np.clip(olhos * 1.0, 0, 255).astype(np.uint8)), 'CAMADA 2 · os olhos, com o brilho')], cx, SAIDA / 'camadas.jpg')


# ---------- 2. montar ----------
# A FRENTE do aro é a metade de CIMA na tela: o retrato aprovado mostra a faixa da frente passando por cima do
# cabelo e a metade de baixo sumindo atrás da cabeça (o aro é visto um pouco de baixo). Uma regra só, aqui.
def e_frente(th):
    return math.sin(th) < 0


def lado_frente():
    """para cada ponto da tela: 1 se a faixa mais perto dele está na metade da frente."""
    H, W = 720, 1280; yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
    d, f = [], []
    for yc in FAIXAS:
        phi, rho = polar(xx, yy, yc)
        d.append(np.abs(rho - 1) / np.hypot(np.cos(phi) / GEO['R'], np.sin(phi) / RY)); f.append(np.sin(phi) < 0)
    return np.where(d[0] <= d[1], f[0], f[1]).astype(np.float32)


def olhos_no_giro(olho, giro):
    """os 8 olhos na tela, separados em frente e trás (luz somada sobre preto). olho = uma textura para os 8, ou
    uma lista de 8 (cada olho no seu estado: piscando, outra cor...)."""
    texs = olho if isinstance(olho, (list, tuple)) else [olho] * 8
    frente, tras = np.zeros((720, 1280, 3), np.float32), np.zeros((720, 1280, 3), np.float32)
    for k in range(8):
        olho = texs[k]; oh, ow = olho.shape[:2]
        th = math.radians(GEO['fase0'] + 45 * k + giro)
        x, y = tela(th); s = math.sin(th)
        tx = abs(s)                                               # o olho fica de lado perto das pontas
        ty = -math.cos(th) * math.sin(E) * (1 if s >= 0 else -1)  # a inclinação da faixa naquele ponto
        if tx < 0.02: continue
        cxo, cyo = (ow - 1) / 2, (oh - 1) / 2
        x0, y0 = int(x - ow / 2 - 2), int(y - oh / 2 - abs(ty) * ow / 2 - 2)
        x1, y1 = int(x + ow / 2 + 3), int(y + oh / 2 + abs(ty) * ow / 2 + 3)
        yy, xx = np.mgrid[max(y0, 0):min(y1, 720), max(x0, 0):min(x1, 1280)].astype(np.float64)
        u = (xx - x) / tx; v = (yy - y) - ty * u
        pedaco = amostra(olho.astype(np.float32), u + cxo, v + cyo)
        dentro = ((u + cxo >= 0) & (u + cxo <= ow - 1) & (v + cyo >= 0) & (v + cyo <= oh - 1))[..., None]
        alvo = frente if e_frente(th) else tras
        alvo[yy.astype(int), xx.astype(int)] += pedaco * dentro
    return frente, tras


class Aro:
    """o metal (parado) separado em frente e trás, com quanto ele cobre o que está atrás (a)."""
    def __init__(self, metal, olho):
        self.olho = olho
        self.base = np.median(metal[:60, :200].reshape(-1, 3), 0)  # o fundo da foto do metal: o que não é metal
        luz = np.clip(metal - self.base, 0, 255)
        lf = lado_frente()[..., None]
        self.luz_f, self.luz_t = luz * lf, luz * (1 - lf)
        self.a_f = np.clip(nd.gaussian_filter(self.luz_f.max(2), 0.6) / 110, 0, 1)[..., None]
        # onde há metal (0 a 1), para o reflexo dos olhos só brilhar na faixa
        self.metal = np.clip(luz.max(2) / 120, 0, 1); self.lf = lf
        # cada pedaço de metal: em que faixa está e em que ângulo do aro (para o reflexo andar pela faixa)
        ys, xs = np.nonzero(self.metal > 0.02); xf, yf = xs.astype(np.float64), ys.astype(np.float64)
        ds = [dist_faixa(xf, yf, yc) for yc in FAIXAS]; banda = np.where(ds[0] <= ds[1], 0, 1)
        phi = np.where(banda == 0, polar(xf, yf, FAIXAS[0])[0], polar(xf, yf, FAIXAS[1])[0])
        self.ys_m, self.xs_m, self.banda_m, self.phi_m = ys, xs, banda, phi
        self.metal_m = self.metal[ys, xs]

    def partes(self, giro, olhos=None):
        """as 3 peças do aro num giro: luz de trás, quanto o metal da frente cobre (a) e a luz da frente.
        olhos: a textura de cada um dos 8 olhos neste quadro (sem nada, o olho aprovado nos 8)."""
        texs = self.olho if olhos is None else olhos
        of, ot = olhos_no_giro(texs, giro)
        rf, rt = self.reflexo(texs if isinstance(texs, (list, tuple)) else [texs] * 8, giro)
        return self.luz_t + ot + rt, self.a_f, self.a_f * self.base + self.luz_f + rf, of

    # força e largura do reflexo: as do reflexo que o Flow tinha pintado no metal (medidas por limpar_metal.py em
    # saida/reflexo_medida.json): a luz que estava parada no metal é a mesma que agora anda com o olho
    _m = json.loads((SAIDA / 'reflexo_medida.json').read_text()) if (SAIDA / 'reflexo_medida.json').exists() else {'largura_graus': 5.0, 'forca_media': 12.0}
    REFLEXO_ABRE = math.radians(_m['largura_graus'])
    REFLEXO_FORCA = 1.5 * _m['forca_media'] / 38.9     # 1,5× a medida do Flow (dono 01/12: no celular o Argus é
                                                       # pequeno); 38,9 = a luz média do olho aprovado aberto

    def reflexo(self, texs, giro):
        """a luz de cada olho no METAL da faixa ao lado (como na foto aprovada, onde a faixa clareia perto dos olhos).
        Princípio (dono 01/12): a luz é DO OLHO e herda tudo dele (cabeça → aro → olho → luz) e cai no objeto de
        verdade, que é contínuo. Por isso ela é feita NO ARO, não na tela: cada pedaço de metal sabe em que ângulo do
        aro está, e o olho acende só o metal no mesmo ponto do aro (um pouco antes e depois), nas duas faixas que
        encostam nele — ela escorrega pela faixa com o olho, encurta nas pontas como a faixa e nunca acende a faixa
        do outro lado. A luz sai da ÍRIS: olhando para um lado, ela vai para aquele lado; olhando para cima, a faixa
        de cima clareia mais. Força e alcance medidos na foto aprovada (≈ +12 na faixa colada no olho, some em ~10°)."""
        tot = np.zeros((720, 1280, 3), np.float32)
        for k in range(8):
            th = math.radians(GEO['fase0'] + 45 * k + giro)
            thl, cima, cor, _ = fonte_de_luz(texs[k], th)
            peso_b = 1 + 0.8 * math.tanh(cima / 6.0)          # para cima: a faixa de cima (0) clareia mais
            d = (self.phi_m - thl + math.pi) % (2 * math.pi) - math.pi
            g = np.exp(-d ** 2 / (2 * self.REFLEXO_ABRE ** 2)) * np.where(self.banda_m == 0, peso_b, 2 - peso_b)
            tot[self.ys_m, self.xs_m] += (cor * self.REFLEXO_FORCA)[None] * (g * self.metal_m)[:, None]
        return tot * self.lf, tot * (1 - self.lf)

    @staticmethod
    def juntar(I, fundo, tras, a, metal, olhos):
        atras = I + fundo[..., None] * tras            # trás: atrás da cabeça, luz sobre o fundo escuro
        # frente: o metal cobre o que está atrás dele (cabelo incluído); a luz dos olhos da frente entra como LUZ
        # (soma suave): sobre o fundo escuro é igual a somar, sobre o cabelo claro não estoura num borrão branco
        return luz_suave(np.clip((1 - a) * atras + metal, 0, 255), olhos)

    def sobre(self, I, fundo, giro):
        """o aro sobre uma imagem I; fundo = 1 onde a imagem é fundo (a metade de trás só aparece ali)."""
        return self.juntar(I, fundo, *self.partes(giro))


def fonte_de_luz(tex, th):
    """de onde sai a luz de um olho neste quadro: da ÍRIS (ela é o que brilha), não do centro do olho — quando o olho
    olha para um lado, a luz vai junto. Devolve: o ângulo do aro onde a luz está, o quanto ela está para cima
    (px, + = para cima), a cor/força média e o ponto na tela."""
    L = tex.mean(2) ** 2; tot = L.sum() + 1e-6; h, w = L.shape
    yy, xx = np.mgrid[0:h, 0:w]
    du = float((L * xx).sum() / tot - (w - 1) / 2); dv = float((L * yy).sum() / tot - (h - 1) / 2)
    s = math.sin(th)
    dth = du / GEO['R'] * (1 if s < 0 else -1)        # andar na textura = andar pela faixa (frente e trás invertem)
    x, y = tela(th)
    # a COR da luz é a do olho: o tom vem do brilho em volta dele (o halo, onde a cor é pura — a média do olho todo
    # mistura o branco da íris e fica acinzentada, e a luz no metal saía branca); a força vem da luz total do olho
    Lm = tex.mean(2); mx = Lm.max() + 1e-6; halo = (Lm > 0.08 * mx) & (Lm < 0.45 * mx)
    tom = tex[halo].mean(0) if halo.any() else tex.reshape(-1, 3).mean(0)
    tom = tom.mean() + (tom - tom.mean()) * 1.6                       # um pouco mais de cor: luz colorida, não cinza
    tom = np.clip(tom, 0, None) / max(tom.mean(), 1e-6)
    return th + dth, -dv, tom * tex.mean(), (x + du * abs(s), y + dv)


def luz_suave(base, luz):
    """soma luz sem estourar: no escuro é quase igual a somar; no claro, a luz quase não clareia mais
    ('tela', como duas lanternas no mesmo ponto). Uma regra só para toda luz dos olhos (no aro e no cabelo)."""
    luz = np.clip(luz, 0, 255)
    return 255 - (255 - np.clip(base, 0, 255)) * (255 - luz) / 255


def montar(metal, olho, _sem_uso, giro):
    aro = Aro(metal, olho); fundo = np.full(metal.shape[:2], np.float32(1))
    return aro.sobre(np.broadcast_to(aro.base, metal.shape).astype(np.float32).copy(), fundo, giro)


def ler():
    # o metal LIMPO (sem a luz dos olhos que o Flow deixou pintada — limpar_metal.py); sem ele, o do Flow
    mt = SAIDA / 'metal_limpo.png' if (SAIDA / 'metal_limpo.png').exists() else SAIDA / 'metal.png'
    return (np.asarray(Image.open(mt).convert('RGB')).astype(np.float32),
            np.asarray(Image.open(SAIDA / 'olho.png')).astype(np.float32), None)


def descanso():
    metal, olho, frente = ler(); a = carregar()
    m = montar(metal, olho, frente, 0)
    Image.fromarray(m.astype(np.uint8)).save(SAIDA / 'montado_descanso.png')
    A, M = Image.fromarray(a.astype(np.uint8)), Image.fromarray(m.astype(np.uint8))
    painel([(A, 'APROVADO · foto do Flow'), (M, 'PROPOSTA · metal + olhos montados'), (Image.blend(A, M, .5), 'OS DOIS SOBREPOSTOS (50%)')],
           (300, 90, 980, 390), SAIDA / 'comparacao_camadas.jpg')


RETRATO = AQUI.parent / 'mesa-stella/retratos/169/argus-sem-aro.jpg'
RET_DESC = AQUI.parent / 'mesa-stella/retratos/169/argus-descanso.jpg'


def fundo_vazio():
    return np.asarray(Image.open(SAIDA / 'fundo_flow.png').convert('RGB')).astype(np.float32)


def mascara(I, B=None):
    """o quanto de cada ponto de uma imagem do Argus é fundo (1) ou Argus (0): a imagem comparada com o fundo
    vazio (01/12). Um lugar só: o retrato parado e cada quadro dos vídeos do rosto usam esta. Nos vídeos, B é o
    fundo do PRÓPRIO vídeo (a luz atrás da cabeça muda de vídeo para vídeo), medido em rosto.fundo_do_video."""
    if B is None: B = fundo_vazio()
    dif = nd.gaussian_filter(np.abs(I - B).max(2), 1.0)
    fundo = np.clip(1 - (dif - 6) / 16, 0, 1)
    # dentro da silhueta (o Argus inteiro, buracos fechados) é sempre Argus: cabelo escuro perto da cor do fundo
    # não deixa o aro aparecer através. Só a borda fica suave, para o cabelo continuar natural.
    corpo = nd.binary_erosion(nd.binary_fill_holes(nd.binary_closing(dif > 12, iterations=4)), iterations=3)
    fundo[corpo] = 0
    return fundo


def cabeca():
    """o retrato sem aro e a máscara dele. O aro passa todo atrás da cabeça, como no design original."""
    I = np.asarray(Image.open(RETRATO).convert('RGB')).astype(np.float32)
    return I, mascara(I)


def no_retrato(aro, I, fundo, giro):
    return aro.sobre(I, fundo, giro)


def retrato():
    metal, olho, _ = ler(); I, fundo = cabeca(); aro = Aro(metal, olho)
    Image.fromarray((fundo * 255).astype(np.uint8)).save(SAIDA / 'cabeca_mascara.png')
    r = no_retrato(aro, I, fundo, 0)
    Image.fromarray(r.astype(np.uint8)).save(SAIDA / 'retrato_descanso.png')
    A = Image.open(RET_DESC).convert('RGB'); R = Image.fromarray(r.astype(np.uint8))
    painel([(A, 'APROVADO · retrato de descanso'), (R, 'PROPOSTA · aro em camadas atrás da cabeça')], (240, 40, 1040, 480), SAIDA / 'comparacao_retrato.jpg')


def giro_retrato(N, S):
    metal, olho, _ = ler(); I, fundo = cabeca(); aro = Aro(metal, olho); d = SAIDA / 'quadros_retrato'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i in range(N * S):
        Image.fromarray(no_retrato(aro, I, fundo, i * 45 / N).astype(np.uint8)).save(d / f'{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / 'giro_retrato.mp4')], check=True)
    print(SAIDA / 'giro_retrato.mp4')


def calmo(pausas=(6, 9, 5, 11, 1), passo_s=2.0, qps=24):
    """o comportamento CALMO (dono 01/12): parado na posição de descanso e, de vez em quando, um passo de 1/8 de
    volta (45°) que sai devagar e chega devagar; como os 8 olhos são iguais, cada parada é um descanso perfeito."""
    metal, olho, _ = ler(); I, fundo = cabeca(); aro = Aro(metal, olho); d = SAIDA / 'quadros_calmo'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    giros = []; base = 0.0
    for k, p in enumerate(pausas):
        giros += [base] * round(p * qps)
        if k < len(pausas) - 1:
            n = round(passo_s * qps)
            giros += [base + 45 * (1 - math.cos(math.pi * i / n)) / 2 for i in range(1, n + 1)]   # sai e chega devagar
            base += 45
    feitos = {}
    for i, g in enumerate(giros):
        if g not in feitos:
            feitos[g] = d / f'{i:05d}.png'
            Image.fromarray(no_retrato(aro, I, fundo, g).astype(np.uint8)).save(feitos[g])
        else:
            (d / f'{i:05d}.png').write_bytes(feitos[g].read_bytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%05d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / 'calmo_40s.mp4')], check=True)
    print(SAIDA / 'calmo_40s.mp4', len(giros) / qps, 's')


def giro(N, S):
    metal, olho, frente = ler(); d = SAIDA / 'quadros_camadas'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i in range(N * S):
        Image.fromarray(montar(metal, olho, frente, i * 45 / N).astype(np.uint8)).save(d / f'{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(SAIDA / 'giro_camadas.mp4')], check=True)
    print(SAIDA / 'giro_camadas.mp4')


def painel(itens, cx, destino):
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 22)
    ims = [(im.convert('RGB').crop(cx), t) for im, t in itens]; W, H = ims[0][0].size
    o = Image.new('RGB', (W, len(ims) * (H + 40)), (245, 242, 240)); d = ImageDraw.Draw(o)
    for i, (im, t) in enumerate(ims):
        y = i * (H + 40); d.text((10, y + 8), t, font=f, fill=(144, 61, 111) if 'PROPOSTA' in t or 'CAMADA' in t else (60, 60, 60)); o.paste(im, (0, y + 40))
    o.save(destino, quality=92); print(destino)


if __name__ == '__main__':
    {'separar': separar, 'descanso': descanso, 'retrato': retrato, 'calmo': calmo, 'giro_retrato': lambda: giro_retrato(int(sys.argv[2]), int(sys.argv[3])), 'giro': lambda: giro(int(sys.argv[2]), int(sys.argv[3]))}[sys.argv[1]]()
