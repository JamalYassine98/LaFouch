"""Estudo (01/12): nos vídeos antigos do Argus feitos pelo Flow, o aro acompanha a cabeça? Quanto e com atraso?
cabeça = transformação euclidiana (dx, dy, ângulo) do rosto (olhos/óculos/nariz) em relação ao quadro 0 (ECC);
aro = centro, largura e inclinação medidos pelas duas pontas do aro (pixels claros fora da cabeça)."""
import sys, json, cv2, numpy as np
def medir(caminho):
    cap = cv2.VideoCapture(caminho); qs = []
    while True:
        ok, f = cap.read()
        if not ok: break
        qs.append(f)
    g0 = cv2.cvtColor(qs[0], cv2.COLOR_BGR2GRAY).astype(np.float32)
    roi = (slice(330, 560), slice(470, 810))
    W = np.eye(2, 3, dtype=np.float32); out = []
    for f in qs:
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
        try:
            _, W = cv2.findTransformECC(g0[roi], g[roi], W, cv2.MOTION_EUCLIDEAN,
                                        (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
        except cv2.error: pass
        ang = float(np.degrees(np.arctan2(W[1, 0], W[0, 0])))
        # aro: nas faixas de linha 120-360, pixels claros; ponta esquerda e direita = extremos em x
        L = g[120:360]; ys, xs = np.nonzero(L > 120)
        esq, dir_ = xs.min(), xs.max()
        ye = ys[xs <= esq + 6].mean() + 120; yd = ys[xs >= dir_ - 6].mean() + 120
        out.append(dict(dx=float(W[0, 2]), dy=float(W[1, 2]), ang=ang, aro_cx=(esq + dir_) / 2, aro_larg=float(dir_ - esq),
                        aro_incl=float(np.degrees(np.arctan2(yd - ye, dir_ - esq)))))
    return out
for c in sys.argv[1:]:
    m = medir(c); a = {k: np.array([q[k] for q in m]) for k in m[0]}
    cab = a['dx']; aro = a['aro_cx'] - a['aro_cx'][0]
    print(c, len(m), 'quadros')
    print('  cabeça dx: %.1f..%.1f  dy: %.1f..%.1f  ângulo: %.2f..%.2f°' % (cab.min(), cab.max(), a['dy'].min(), a['dy'].max(), a['ang'].min(), a['ang'].max()))
    print('  aro centro dx: %.1f..%.1f  largura: %.0f..%.0f  inclinação: %.2f..%.2f°' % (aro.min(), aro.max(), a['aro_larg'].min(), a['aro_larg'].max(), a['aro_incl'].min(), a['aro_incl'].max()))
    for lag in (0, 2, 4, 6, 8):
        if lag < len(cab) - 5:
            r = np.corrcoef(cab[:len(cab) - lag], aro[lag:])[0, 1]; print(f'  correlação cabeça→aro com atraso {lag} quadros: {r:.3f}')
    print('  amostra (q, cab dx, aro dx, cab ang, aro incl):', [(i, round(cab[i], 1), round(aro[i], 1), round(a['ang'][i], 2), round(a['aro_incl'][i], 2)) for i in range(0, len(cab), 24)])
    json.dump(m, open(c.split('/')[-1] + '.cabeca_aro.json', 'w'))
