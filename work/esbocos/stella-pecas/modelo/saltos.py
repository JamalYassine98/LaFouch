"""Mede se um video de volta TROCA de desenho no caminho: leva cada quadro ate o seguinte pelo movimento e ve o que sobra. Usar SEMPRE antes de aproveitar um video (dono 23/12 14:35).      python3 saltos.py video.mp4 [folha.jpg]"""
import sys, cv2, numpy as np
v, F = cv2.VideoCapture(sys.argv[1]), []
while 1:
    ok, q = v.read()
    if not ok: break
    F.append(q)
fps = v.get(cv2.CAP_PROP_FPS) or 24; g = [cv2.resize(cv2.cvtColor(q, cv2.COLOR_BGR2GRAY), None, fx=.5, fy=.5) for q in F]; d = []; p = np.mgrid[0:g[0].shape[0], 0:g[0].shape[1]].astype(np.float32)
for a, b in zip(g, g[1:]): f = cv2.calcOpticalFlowFarneback(a, b, None, .5, 3, 21, 3, 5, 1.2, 0); d.append(float(cv2.absdiff(a, cv2.remap(b, p[1] + f[..., 0], p[0] + f[..., 1], 1)).mean()))
d = np.array(d); m = np.median(d); print(len(F), 'quadros; normal', round(m, 2), '| maiores:', [(f'{(i + 1) / fps:.2f}s', round(d[i] / m, 1)) for i in np.argsort(d)[::-1][:8]], '| SALTOS (3x ou mais):', [f'{(i + 1) / fps:.2f}s' for i in np.where(d > 3 * m)[0]])
if len(sys.argv) > 2:
    o = []
    for i in np.linspace(0, len(F) - 1, 32).astype(int): q = F[i].copy(); cv2.putText(q, f'{i / fps:.2f}', (10, 70), 0, 2, (0, 0, 200), 5); o.append(cv2.resize(q[150:1130], None, fx=.34, fy=.34, interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(o[k:k + 8]) for k in range(0, 32, 8)]))
