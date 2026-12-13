"""DETALHE do setor gesto (dono 03/12 12:14–12:17: "quero que a ferramenta faça isso"): a ferramenta acerta o movimento mas desenha o
rosto numa resolução menor e perde o detalhe fino (pele, linhas dos olhos, armação). Este passo roda SOZINHO depois dela, em todo pedido:
mede, quadro a quadro, como ela moveu o rosto (fluxo óptico) e move o RETRATO APROVADO do mesmo jeito; o movimento e a luz vêm da
ferramenta (frequências baixas), o detalhe fino vem do retrato (frequências altas). Nada é inventado. Onde o retrato não tem como
acompanhar (a pálpebra fechada numa piscada), o detalhe do retrato sai e fica o da ferramenta (peso pela diferença entre os dois).
Uso: detalhe.py retrato.jpg ferramenta.mp4 saida.mp4"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import sys, subprocess
import numpy as np, cv2

SIGMA = 2.2        # onde termina o "movimento e luz" e começa o "detalhe" (px)
TOLERA = 40.0      # diferença de forma (0–255) a partir da qual o retrato deixa de valer; 40 = só onde o retrato não tem como acompanhar (pálpebra)

def ffmpeg():
    """o mesmo ffmpeg do mundo fixo (motor/mundo.py) — um lugar só"""
    import sys, os
    sys.path.insert(0, casa.robo('argus', 'motor'))
    import mundo; return mundo.ffmpeg()

def roda(retrato, video, saida, ancora=0.0):
    """ancora (segundos, o laço do porta.py): nas duas pontas o vídeo passa devagar (cosseno) ao retrato aprovado EXATO, então o
    primeiro e o último quadro são o retrato, pixel por pixel; 0 = sem âncora."""
    cap = cv2.VideoCapture(video); fps = cap.get(cv2.CAP_PROP_FPS) or 25; total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    ok, f0 = cap.read()
    if not ok: raise SystemExit('vídeo vazio: ' + video)
    h, w = f0.shape[:2]
    S = cv2.imread(retrato)
    if S.shape[:2] != (h, w): S = cv2.resize(S, (w, h), interpolation=cv2.INTER_AREA)
    Sf = S.astype(np.float32); S_alta = Sf - cv2.GaussianBlur(Sf, (0, 0), SIGMA)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setPatchSize(6); dis.setPatchStride(2); dis.setFinestScale(0)   # fino o bastante para a boca
    g0 = cv2.cvtColor(f0, cv2.COLOR_BGR2GRAY)
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    enc = subprocess.Popen([ffmpeg(), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (w, h), '-r', str(fps), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', saida], stdin=subprocess.PIPE)
    f = f0; n = 0
    while ok:
        F = f.astype(np.float32); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        fl = dis.calc(g, g0, None)                       # para cada ponto deste quadro: onde ele estava no 1º (= no retrato)
        mx, my = gx + fl[..., 0], gy + fl[..., 1]
        alta = cv2.remap(S_alta, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)   # cúbico: não amacia o detalhe ao mover
        Sw_baixa = cv2.GaussianBlur(cv2.remap(Sf, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), (0, 0), SIGMA)
        F_baixa = cv2.GaussianBlur(F, (0, 0), SIGMA)
        # a ferramenta muda um pouco a luz do rosto todo: compara as FORMAS (cada um sem a própria luz média local), não o brilho
        nS = Sw_baixa - cv2.GaussianBlur(Sw_baixa, (0, 0), 12); nF = F_baixa - cv2.GaussianBlur(F_baixa, (0, 0), 12)
        dif = np.abs(nS - nF).mean(axis=2, keepdims=True)
        peso = np.exp(-(dif / TOLERA) ** 2)              # o retrato só vale onde ele e a ferramenta concordam
        F_alta = F - F_baixa
        out = F_baixa + peso * alta + (1 - peso) * F_alta
        if ancora > 0:
            d = min(n, total - 1 - n) / fps                 # segundos até a ponta mais perto
            if d < ancora: a = (1 + np.cos(np.pi * d / ancora)) / 2; out = a * Sf + (1 - a) * out
        enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
        ok, f = cap.read()
    enc.stdin.close(); enc.wait()
    return n

if __name__ == '__main__':
    print(roda(*sys.argv[1:4]), 'quadros')
