"""RÉGUA DA ANIMAÇÃO (ESBOCO 03/12, dono 15:35: "rico em animações, sem deformações, sem serrilhados, com riqueza de detalhes quase no
nível do Google Flow"). Mede um vídeo de gesto com NÚMEROS — o mesmo jeito para a ferramenta da casa e para o Flow — e compara:
  deformação  · o rosto muda de forma? Os pontos firmes do rosto (contorno, testa, nariz) alinhados ao retrato a cada quadro;
                sobra = quanto a forma mudou, em % da distância entre os olhos (0 = forma igual; a boca e os olhos não contam).
  tremido     · os pontos firmes andam aos pulos? (aceleração quadro a quadro, % da distância entre os olhos)
  detalhe     · a textura fina do rosto (variância do Laplaciano dentro do rosto) ÷ a do retrato aprovado (1,0 = tão rico quanto)
  serrilhado  · energia de "escadinha" nos contornos: a parte de cima do espectro ÷ a do meio, ÷ a mesma conta no retrato (1,0 = igual)
  boca        · nitidez da boca (variância do Laplaciano) ÷ a do retrato
Uso: python3 regua.py retrato.jpg video.mp4 [outro.mp4 …]   → uma linha por vídeo e o JSON em regua.json ao lado do 1º vídeo.
Pontos do rosto: MediaPipe Face Landmarker (licença Apache 2.0); o modelo face_landmarker.task fica ao lado (ou ARGUS_FACE_MODELO)."""
import sys, os, json
import numpy as np, cv2
AQUI = os.path.dirname(os.path.abspath(__file__))
MODELO = os.environ.get('ARGUS_FACE_MODELO') or os.path.join(AQUI, 'face_landmarker.task')
# pontos que NÃO mexem com a expressão: contorno do rosto, testa, ponte e ponta do nariz (MediaPipe 478)
FIRMES = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234,
          127, 162, 21, 54, 103, 67, 109, 6, 197, 195, 5, 4, 168, 8, 9]
OVAL = FIRMES[:36]
BOCA = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
OLHOS = (33, 263)

def _detector():
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    return mp, vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=MODELO), num_faces=1))

def pontos(det, img):
    mp, d = det
    r = d.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: return None
    h, w = img.shape[:2]
    return np.array([[p.x * w, p.y * h] for p in r.face_landmarks[0]], np.float64)

def alinha(a, b):
    """semelhança (escala, giro, translação) que leva a para b; devolve a alinhado"""
    ma, mb = a.mean(0), b.mean(0); A, B = a - ma, b - mb
    U, S, Vt = np.linalg.svd(A.T @ B); R = U @ Vt
    if np.linalg.det(R) < 0: U[:, -1] *= -1; R = U @ Vt
    s = S.sum() / (A ** 2).sum()
    return s * A @ R + mb

def mascara(shape, pts, idx):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [cv2.convexHull(pts[idx].astype(np.int32))], 1); return m.astype(bool)

def detalhe(cinza, m): return float(cv2.Laplacian(cinza, cv2.CV_64F)[m].var())

def escadinha(cinza, m):
    """energia na faixa mais alta do espectro ÷ faixa do meio, só no retângulo do rosto"""
    ys, xs = np.where(m); c = cinza[ys.min():ys.max(), xs.min():xs.max()].astype(np.float64)
    if c.size < 400: return 0.0
    F = np.abs(np.fft.fftshift(np.fft.fft2(c * np.outer(np.hanning(c.shape[0]), np.hanning(c.shape[1])))))
    yy, xx = np.indices(F.shape); r = np.hypot((yy - F.shape[0] / 2) / (F.shape[0] / 2), (xx - F.shape[1] / 2) / (F.shape[1] / 2))
    return float(F[(r > .75) & (r <= 1)].mean() / max(1e-9, F[(r > .25) & (r <= .5)].mean()))

def base_retrato(det, retrato):
    img = cv2.imread(retrato); p = pontos(det, img); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    if p is None: raise SystemExit('não achei o rosto no retrato')
    return {'p': p, 'det': detalhe(g, mascara(g.shape, p, OVAL)), 'esc': escadinha(g, mascara(g.shape, p, OVAL)), 'boca': detalhe(g, mascara(g.shape, p, BOCA)),
            'olhos': np.linalg.norm(p[OLHOS[0]] - p[OLHOS[1]])}

def mede(det, base, video, passo=2):
    cap = cv2.VideoCapture(video); k = 0; D, T, DET, ESC, BOC, prev = [], [], [], [], [], []
    while True:
        ok, f = cap.read()
        if not ok: break
        k += 1
        if k % passo: continue
        p = pontos(det, f)
        if p is None: continue
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); io = np.linalg.norm(p[OLHOS[0]] - p[OLHOS[1]])
        al = alinha(p[FIRMES], base['p'][FIRMES])
        D.append(100 * np.sqrt(((al - base['p'][FIRMES]) ** 2).sum(1).mean()) / base['olhos'])
        prev.append(p[FIRMES] / io)
        if len(prev) >= 3: T.append(100 * np.abs(prev[-1] - 2 * prev[-2] + prev[-3]).mean())
        # a mesma escala do retrato: o rosto do quadro redimensionado para a distância entre olhos do retrato
        e = base['olhos'] / io; gs = cv2.resize(g, None, fx=e, fy=e, interpolation=cv2.INTER_AREA if e < 1 else cv2.INTER_CUBIC); ps = p * e
        mo = mascara(gs.shape, ps, OVAL); DET.append(detalhe(gs, mo) / base['det']); ESC.append(escadinha(gs, mo) / max(1e-9, base['esc']))
        BOC.append(detalhe(gs, mascara(gs.shape, ps, BOCA)) / base['boca'])
    if not D: return {'video': video, 'erro': 'nenhum rosto achado'}
    q = lambda L, x: round(float(np.percentile(L, x)), 3) if L else None
    return {'video': os.path.basename(video), 'quadros': len(D), 'deformacao_med': q(D, 50), 'deformacao_pior': q(D, 95), 'tremido': q(T, 50),
            'detalhe': q(DET, 50), 'serrilhado': q(ESC, 50), 'boca': q(BOC, 50)}

if __name__ == '__main__':
    det = _detector(); base = base_retrato(det, sys.argv[1]); R = [mede(det, base, v) for v in sys.argv[2:]]
    for r in R: print(json.dumps(r, ensure_ascii=False))
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'regua.json'), 'w'), ensure_ascii=False, indent=1)
