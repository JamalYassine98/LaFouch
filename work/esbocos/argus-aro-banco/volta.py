"""Volta do aro montada pelo ritmo exato. As imagens são todas do Flow (aro-girando.mp4); aqui só se escolhe
qual quadro entra e em que ordem.

Régua: o trecho de referência R (quadros 46..96, onde 96 é igual a 46 um passo de olho depois).
Cada quadro do vídeo inteiro é colocado na régua comparando a posição dos SEUS OLHOS com a dos quadros de R
(sem somar passos, então sem erro acumulado). Depois escolhe-se, para cada momento da volta, o quadro
mais perto da posição exata. Prova: os olhos da saída têm de andar o mesmo tanto a cada quadro.
python3 volta.py N  -> N quadros por passo de olho; a volta inteira = 8·N quadros."""
import sys, json, glob, pathlib, subprocess, numpy as np
from PIL import Image
from scipy import ndimage

AQUI = pathlib.Path(__file__).resolve().parent
VID = AQUI.parent.parent / 'stella/robos/argus/identidade/videos/16x9/aro-girando.mp4'
TMP = pathlib.Path('/tmp/eb/volta')
CX, CY = 640, 240
R0, R1 = 46, 96            # régua: 1 passo de olho (R1 é o quadro igual a R0)


def quadros():
    q = TMP / 'q'
    if not q.exists():
        q.mkdir(parents=True)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(VID), str(q / '%03d.png')], check=True)
    return sorted(glob.glob(str(q / '*.png')))


def olhos(a):
    """olhos longe das pontas; na faixa de trás andam para a direita, na da frente para a esquerda (sinal)"""
    g = ndimage.gaussian_filter(a, 6); mx = ndimage.maximum_filter(g, size=41)
    ys, xs = np.nonzero((g == mx) & (g > 120))
    out = []
    for x, y in zip(xs, ys):
        if abs(y - CY) <= 20 or abs(x - CX) >= 230: continue
        w = g[y - 8:y + 9, x - 8:x + 9]; w = np.clip(w - w.min(), 0, None)   # centro com fração de pixel
        yy, xx = np.mgrid[-8:9, -8:9]
        out.append((x + (w * xx).sum() / w.sum(), y + (w * yy).sum() / w.sum(), 1 if y < CY else -1))
    return np.array(out, float).reshape(-1, 3)


def deslocamento(A, B):
    """quanto os olhos de A teriam de andar (px, para a direita) para chegar em B: mediana e espalhamento"""
    d = []
    for x, y, sg in A:
        if len(B) == 0: break
        j = np.argmin(np.hypot(B[:, 0] - x, B[:, 1] - y))
        if np.hypot(B[j, 0] - x, B[j, 1] - y) < 30 and B[j, 2] == sg: d.append((B[j, 0] - x) * sg)
    if len(d) < 3: return None, None
    d = np.array(d); m = np.median(d)
    return float(m), float(np.median(np.abs(d - m)))


def montar(N):
    fs = quadros()
    E = [olhos(np.array(Image.open(f).convert('L')).astype(float)) for f in fs]
    st = [deslocamento(E[k], E[k + 1])[0] for k in range(R0, R1)]
    cum = np.concatenate([[0], np.cumsum(st)]); passo_px = cum[-1]
    regua = {R0 + i: cum[i] / passo_px for i in range(len(cum))}
    pos, esp = {}, {}
    for k in range(len(fs)):
        melhor = None
        for r in range(R0, R1):
            d, s = deslocamento(E[r], E[k])
            if d is None or abs(d) > passo_px * 0.15: continue
            if melhor is None or abs(d) < abs(melhor[1]): melhor = (r, d, s)
        if melhor:
            r, d, s = melhor
            pos[k] = (regua[r] + d / passo_px) % 1.0; esp[k] = s
    lim = np.percentile(list(esp.values()), 75)
    bons = [k for k in pos if esp[k] <= lim]
    print('régua %d..%d = %.1f px por passo · quadros medidos %d · bons %d (olhos concordando ≤ %.2f px)'
          % (R0, R1, passo_px, len(pos), len(bons), lim))
    alvo = [i / N for i in range(N)]
    esc, prev = [], None
    for t in alvo:
        def dist(k): return abs(((pos[k] - t + 0.5) % 1) - 0.5)
        def custo(k): return dist(k) + (0 if prev is None or 0 < k - prev <= 2 else 0.25 / N)
        k = min(sorted(bons, key=dist)[:12], key=custo); esc.append(k); prev = k
    err = [abs(((pos[k] - t + 0.5) % 1) - 0.5) * 45 for k, t in zip(esc, alvo)]
    print('alvo %.3f° por quadro · erro de posição máx %.3f° médio %.3f° · quadros:' % (45 / N, max(err), np.mean(err)), esc)
    d = TMP / f'saida{N}'; d.mkdir(exist_ok=True)
    for p in d.glob('*.png'): p.unlink()
    seq = esc * 16
    for i, k in enumerate(seq): (d / f'{i:04d}.png').symlink_to(fs[k])
    out = AQUI / f'volta_{N}q-por-olho.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', str(d / '%04d.png'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', str(out)], check=True)
    S = [E[k] for k in esc] + [E[esc[0]]]
    ps = [deslocamento(a, b)[0] for a, b in zip(S, S[1:])]
    alvo_px = passo_px / N
    pior = int(np.argmax(np.abs(np.array(ps) - alvo_px)))
    print('PROVA · olhos andam por quadro: alvo %.2f px · mín %.2f · máx %.2f · desvio %.2f · emenda %.2f px · pior: saída %d (%.2f px)'
          % (alvo_px, min(ps), max(ps), np.std(ps), ps[-1], pior, ps[pior]))
    json.dump({'N': N, 'quadros': esc, 'prova_px': ps, 'alvo_px': alvo_px}, open(AQUI / f'volta_{N}.json', 'w'), indent=0)
    print(out, '·', round(len(seq) / 24, 1), 's · volta inteira =', round(8 * N / 24, 1), 's')


if __name__ == '__main__':
    montar(int(sys.argv[1]))
