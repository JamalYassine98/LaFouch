"""Banco de posições do aro: mede, em cada quadro do vídeo do Flow, quanto o aro girou
(fase dentro de 1 passo de olho = 45°), marca os quadros ruins e remonta o giro com o ritmo que quisermos.
python3 banco.py medir   -> banco.json  ·  python3 banco.py laço SEG  -> laco.mp4 (1 passo em SEG segundos)"""
import sys, json, glob, pathlib, subprocess, numpy as np
from PIL import Image
from scipy import ndimage
AQUI = pathlib.Path(__file__).resolve().parent
VID = AQUI.parent.parent / 'stella/robos/argus/identidade/videos/16x9/aro-girando.mp4'
TMP = pathlib.Path('/tmp/eb/banco'); CX, RX, PASSO = 640, 297, 45.0

def quadros():
    if not (TMP / 'q').exists():
        (TMP / 'q').mkdir(parents=True)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(VID), str(TMP / 'q/%03d.png')], check=True)
    return sorted(glob.glob(str(TMP / 'q/*.png')))

def olhos(a):
    m = a > 215; m[:120] = 0; m[215:] = 0
    lab, n = ndimage.label(m)
    cs = ndimage.center_of_mass(m, lab, range(1, n + 1)); ss = ndimage.sum(m, lab, range(1, n + 1))
    return [c[1] for c, s in zip(cs, ss) if s > 15]

def medir():
    fs = quadros(); X = [olhos(np.array(Image.open(f).convert('L')).astype(float)) for f in fs]
    todos = np.concatenate([np.round(x) for x in X]); val, cnt = np.unique(todos, return_counts=True)
    fixos = [v for v, c in zip(val, cnt) if c > len(fs) * 0.5]          # brilho parado na faixa: não é olho
    out = []
    for k, xs in enumerate(X):
        ph = []
        for x in xs:
            if any(abs(x - v) < 3 for v in fixos): continue
            u = (x - CX) / RX
            if abs(u) < 0.8: ph.append(np.degrees(np.arccos(np.clip(u, -1, 1))) % PASSO)
        if not ph: out.append({'q': k, 'fase': None}); continue
        z = np.exp(1j * np.radians(np.array(ph) * 360 / PASSO)); m = np.angle(z.mean()) * PASSO / 360 / (np.pi / 180) / 1
        fase = (np.degrees(np.angle(z.mean())) * PASSO / 360) % PASSO
        disp = float(np.degrees(np.sqrt(-2 * np.log(max(abs(z.mean()), 1e-9)))) * PASSO / 360)
        out.append({'q': k, 'fase': round(float(fase), 3), 'disp': round(disp, 3), 'n': len(ph)})
    # giro acumulado (desembrulha) e passo entre quadros
    acc, prev, tot = [], None, 0.0
    for o in out:
        if o['fase'] is None: acc.append(None); continue
        if prev is not None:
            d = (prev - o['fase'] + PASSO / 2) % PASSO - PASSO / 2      # o aro gira no sentido em que a fase cai
            tot += d
        prev = o['fase']; acc.append(round(tot, 3))
    for o, a in zip(out, acc): o['giro'] = a
    passos = [None] + [None if (a is None or b is None) else round(b - a, 3) for a, b in zip(acc[:-1], acc[1:])]
    for o, p in zip(out, passos): o['passo'] = p
    med = np.median([p for p in passos if p])
    for o in out:  # ruim: olhos discordam entre si, ou o passo foge muito do vizinho
        o['ruim'] = bool(o['fase'] is None or o['disp'] > 1.2 or (o['passo'] is not None and (o['passo'] < -0.2 or o['passo'] > 3 * med)))
    json.dump({'fixos': fixos, 'quadros': out}, open(AQUI / 'banco.json', 'w'), indent=0)
    bons = [o for o in out if not o['ruim']]
    print('quadros', len(out), 'bons', len(bons), 'giro total %.1f°' % acc[-1], 'passo mediano %.3f°' % med)
    print('ruins:', [o['q'] for o in out if o['ruim']])

def laco(seg, fps=24):
    B = json.load(open(AQUI / 'banco.json'))['quadros']; fs = quadros()
    bons = [o for o in B if not o['ruim']]
    n = int(round(seg * fps)); alvo = [(PASSO - i * PASSO / n) % PASSO for i in range(n)]
    esc = []
    for f in alvo:
        o = min(bons, key=lambda o: abs((o['fase'] - f + PASSO / 2) % PASSO - PASSO / 2)); esc.append(o)
    err = [abs((o['fase'] - f + PASSO / 2) % PASSO - PASSO / 2) for o, f in zip(esc, alvo)]
    rep = sum(1 for a, b in zip(esc, esc[1:] + esc[:1]) if a['q'] == b['q'])
    d = TMP / 'laco'; d.mkdir(exist_ok=True)
    for p in d.glob('*.png'): p.unlink()
    for i, o in enumerate(esc): (d / f'{i:04d}.png').symlink_to(fs[o['q']])
    out = AQUI / f'laco_{seg:g}s.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '3', '-framerate', str(fps), '-i', str(d / '%04d.png'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', str(out)], check=True)
    print(out, 'quadros', n, 'erro máx de posição %.2f°' % max(err), 'médio %.2f°' % np.mean(err), 'repetidos', rep)

if __name__ == '__main__':
    if sys.argv[1] == 'medir': medir()
    else: laco(float(sys.argv[2]))
