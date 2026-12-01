"""Tira do metal do Flow a luz dos olhos que ficou pintada nele (dono 01/12: "o reflexo fica parado em vez de
acompanhar o olho"). O Flow tirou os olhos mas deixou a faixa mais clara nos 8 lugares onde eles estavam; como o metal
fica parado e os olhos andam, esse reflexo ficava para trás. Aqui: em cada faixa, o brilho ao longo do aro = a luz
geral do metal (lenta, da lâmpada) + calombos nos lugares dos olhos; os calombos são medidos e tirados, e a medida
deles (força e largura) vira a medida do reflexo que anda com cada olho (camadas.Aro.reflexo).
python3 limpar_metal.py  -> saida/metal_limpo.png + saida/reflexo_medida.json + saida/metal_limpo_comparacao.jpg"""
import json, math, numpy as np
from PIL import Image
import camadas as C

S = C.SAIDA
metal = np.asarray(Image.open(S / 'metal.png').convert('RGB')).astype(np.float32)
base = np.median(metal[:60, :200].reshape(-1, 3), 0); luz = np.clip(metal - base, 0, 255)
yy, xx = np.mgrid[0:720, 0:1280].astype(np.float64)
olhos = np.radians(C.GEO['fase0'] + 45 * np.arange(8))
medidas = []
banda_de = np.argmin(np.stack([C.dist_faixa(xx, yy, yc) for yc in C.FAIXAS]), 0)
ang = np.arange(360)
def perfil(L, b):
    phi, rho = C.polar(xx, yy, C.FAIXAS[b]); deg = np.degrees(phi) % 360
    nucleo = (C.dist_faixa(xx, yy, C.FAIXAS[b]) < 2.2) & (banda_de == b) & (L > 20)
    p = np.array([L[nucleo & (np.abs((deg - a + 180) % 360 - 180) < 1.0)].mean() if (nucleo & (np.abs((deg - a + 180) % 360 - 180) < 1.0)).any() else np.nan for a in ang])
    return np.where(np.isnan(p), np.nanmean(p), p), deg
def sinos(sg):
    return np.stack([np.exp(-(((np.radians(ang) - o + math.pi) % (2 * math.pi) - math.pi) ** 2) / (2 * sg * sg)) for o in olhos], 1)
# o brilho ao longo da faixa = luz lenta (um polinômio de senos/cossenos até 3 voltas: a lâmpada) + 8 calombos de
# sino nos lugares dos olhos (largura comum, força de cada um) — tudo ajustado JUNTO, para a luz lenta não engolir
# os calombos
fator = np.ones((720, 1280), np.float32)
for b in range(2):
    prof, deg = perfil(luz.mean(2), b); r = np.radians(ang)
    lenta = np.stack([np.ones(360)] + [f(n * r) for n in (1, 2, 3) for f in (np.cos, np.sin)], 1)
    melhor = None
    for sg in np.radians(np.arange(2.5, 10.1, 0.5)):
        X = np.c_[sinos(sg), lenta]; A, *_ = np.linalg.lstsq(X, prof, rcond=None); err = ((X @ A - prof) ** 2).sum()
        if melhor is None or err < melhor[0]: melhor = (err, sg, A)
    _, sg, A = melhor
    calombo = sinos(sg) @ np.clip(A[:8], 0, None)
    medidas.append({'faixa': b, 'largura_graus': round(math.degrees(sg), 1), 'forca_por_olho': [round(float(a), 1) for a in A[:8]],
                    'forca_media': round(float(np.clip(A[:8], 0, None).mean()), 1)})
    alvo = np.clip(prof - calombo, 1, None) / np.clip(prof, 1, None)
    sel = banda_de == b; fator[sel] = alvo[np.round(deg).astype(int)[sel] % 360]
limpo = np.clip(base + luz * fator[..., None], 0, 255)
Image.fromarray(limpo.round().astype(np.uint8)).save(S / 'metal_limpo.png')
sg_med = float(np.mean([m['largura_graus'] for m in medidas])); f_med = float(np.mean([m['forca_media'] for m in medidas]))
json.dump({'faixas': medidas, 'largura_graus': round(sg_med, 1), 'forca_media': round(f_med, 1)}, open(S / 'reflexo_medida.json', 'w'), indent=1)
print(json.dumps({'largura_graus': round(sg_med, 1), 'forca_media': round(f_med, 1), 'faixas': medidas}, ensure_ascii=False))
C.painel([(Image.fromarray(metal.astype(np.uint8)), 'METAL DO FLOW · com a luz dos olhos pintada'),
          (Image.fromarray(limpo.round().astype(np.uint8)), 'METAL LIMPO · a luz dos olhos tirada')], (300, 90, 980, 390), S / 'metal_limpo_comparacao.jpg')
