# Monta o filme Hoje × Proposta da câmera da Central Stella (o piscar): as fotos do filma.py lado a lado.
# No "Hoje", depois de cada troca de cena entra o quadro cinza do celular do dono (recortado da foto dele, 16/12 22:05) por PISCA quadros:
# o simulador não mostra esse quadro (é do celular); a duração dele é ESTIMATIVA.
import cv2, numpy as np, subprocess, json
from PIL import Image, ImageDraw, ImageFont
fn = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F = ImageFont.truetype(fn, 28); f2 = ImageFont.truetype(fn.replace('-Bold', ''), 19)
def faixa(w, t, sub, cor):
    im = Image.new('RGB', (w, 96), (17, 20, 26)); d = ImageDraw.Draw(im); d.text((18, 10), t, font=F, fill=cor); d.text((18, 54), sub, font=f2, fill=(160, 166, 180))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
FPS, PISCA = 24, 8
CAM = (36, 216, 538, 370)   # a câmera na foto do simulador (24,144,359,247 × 1,5)
foto = cv2.imread('/mnt/user-data/uploads/8cc4f172-image.jpg'); cinza = cv2.resize(foto[520:1222, 68:1090], (CAM[2], CAM[3]), interpolation=cv2.INTER_AREA)
masc = np.zeros((CAM[3], CAM[2]), np.uint8); cv2.rectangle(masc, (18, 0), (CAM[2] - 18, CAM[3]), 255, -1); cv2.rectangle(masc, (0, 18), (CAM[2], CAM[3] - 18), 255, -1)
for cx, cy in ((18, 18), (CAM[2] - 18, 18), (18, CAM[3] - 18), (CAM[2] - 18, CAM[3] - 18)): cv2.circle(masc, (cx, cy), 18, 255, -1)
T = json.load(open('f_hoje/roteiro.json'))['trocas']; n = json.load(open('f_hoje/roteiro.json'))['n']
h0 = cv2.imread('f_hoje/q0000.jpg'); Hh, Ww = 1010, h0.shape[1]   # só a parte da tela que tem conteúdo (o resto é vazio até a caixa do chat)
fa = faixa(Ww, 'Hoje (v736)', '2 trocas de cena por pergunta · cinza = a sua foto', (255, 170, 150))
fb = faixa(Ww, 'Proposta', 'uma cena só na aula · sem quadro cinza', (160, 230, 180))
W = Ww * 2 + 12; W += W % 2; H = Hh + 96; H += H % 2
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'tmp.mp4'], stdin=subprocess.PIPE)
quadros = list(range(n)) + [n - 1] * 12
for volta in (0, 1):   # passa duas vezes, para dar tempo de comparar
    for k in quadros:
        a = cv2.imread('f_hoje/q%04d.jpg' % k)[:Hh].copy(); b = cv2.imread('f_prop/q%04d.jpg' % k)[:Hh]
        if any(0 <= k - t < PISCA for t in T):
            reg = a[CAM[1]:CAM[1] + CAM[3], CAM[0]:CAM[0] + CAM[2]]; reg[masc > 0] = cinza[masc > 0]
        fr = np.zeros((H, W, 3), np.uint8); fr[:] = (26, 20, 17)
        fr[:96, :Ww] = fa; fr[96:96 + Hh, :Ww] = a; fr[:96, Ww + 12:Ww + 12 + Ww] = fb; fr[96:96 + Hh, Ww + 12:Ww + 12 + Ww] = b
        p.stdin.write(fr.tobytes())
        if volta == 0 and k in (60, 116, 121): cv2.imwrite('ver_%d.jpg' % k, fr)
p.stdin.close(); p.wait()
import os; os.replace('tmp.mp4', 'camera-da-stella-hoje-x-proposta.mp4'); print(W, H, len(quadros) * 2 / FPS, 's')
