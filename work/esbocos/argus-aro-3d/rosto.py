"""Rostos do Argus (dono 01/12 21:53): os vídeos do Flow da cabeça SEM aro, e o aro 3D aprovado montado em cima.
A corrente aprovada: cabeça -> aro -> olho -> luz. O movimento da cabeça é medido em cada quadro do próprio vídeo
(a pose do rosto e o contorno da cabeça, em relação ao quadro 0, que é o retrato aprovado); o aro, os olhos dentro dele e a
luz no cabelo vão juntos, no mesmo quadro, sem atraso. A máscara de cada quadro sai do próprio quadro
(camadas.mascara), então o aro passa atrás do cabelo de verdade, mesmo quando a cabeça vira.
O que o aro faz por dentro é o calmo aprovado (vida.roteiro_calmo): giros e piscadas sorteados.
python3 rosto.py ouvindo   -> saida/rosto_ouvindo.mp4 + saida/rosto_ouvindo_lado.mp4 (Flow x com aro)
A cabeça vem do Flow (flow/rostos/<nome>-flow.mp4) ou do setor gesto (flow/rostos/<nome>-gesto.mp4: o retrato aprovado
animado pelo LivePortrait; o calmo vivo, dono 12/12 23:39 "quando está calmo está literalmente parado")."""
import sys, math, json, pathlib, subprocess, cv2, numpy as np
from PIL import Image
from scipy import ndimage as nd
import camadas as C, olho as O, vida as V

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'; ROSTOS = AQUI / 'flow' / 'rostos'
# MediaPipe Face Landmarker (pose da cabeça): o da nuvem ou o baixado ao lado (modelos/, fora do git), no PC
MODELO_ROSTO = next((p for p in (pathlib.Path('/home/claude/modelos/face_landmarker.task'), AQUI / 'modelos' / 'face_landmarker.task')
                     if p.exists()), AQUI / 'modelos' / 'face_landmarker.task')
# o HOJE do lado a lado: o que está em uso hoje. Os rostos do Flow: o vídeo sem aro; o calmo: o retrato parado com o aro (vida.py)
HOJE = {'calmo': SAIDA / 'vida_calmo_20s.mp4'}


def entrada(nome):
    """a cabeça sem aro: do Flow, ou do setor gesto (o retrato aprovado animado)."""
    return next((p for p in (ROSTOS / f'{nome}-flow.mp4', ROSTOS / f'{nome}-gesto.mp4') if p.exists()), ROSTOS / f'{nome}-flow.mp4')


def quadros(nome):
    cap = cv2.VideoCapture(str(entrada(nome))); fs = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fs.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    return fs


RIGIDOS = [10, 151, 9, 8, 168, 6, 197, 195, 5, 4, 1, 127, 356, 234, 454, 93, 323, 132, 361]
# pontos do rosto que não mexem com a expressão (testa, nariz, têmporas, lados do rosto): sobrancelha, olhos e boca
# ficam fora, senão um sorriso ou uma testa franzida "movem" a cabeça.
EIXO = 0.68   # o eixo do crânio (onde o aro é preso) fica 0,68 da largura do crânio atrás da testa; medido UMA vez nas
              # viradas do Negando e do Virando (01/12: 0,69 e 0,67, erro médio 2 px) — é da cabeça, vale para todo vídeo


def contorno(f):
    """o alto da cabeça (y), o centro do crânio (x) e a largura do crânio, pela silhueta contra o fundo. Usado só no
    quadro 0 (o retrato aprovado, cabeça reta), para marcar onde o aro é preso no crânio."""
    m = C.mascara(f.astype(np.float32)) < 0.5
    lab, n = nd.label(m)
    if n > 1: m = lab == 1 + int(np.argmax(nd.sum(m, lab, range(1, n + 1))))       # só a cabeça (a maior peça)
    topo = np.nonzero(m.sum(1) > 40)[0][0]
    bordas = np.array([np.nonzero(m[y])[0][[0, -1]] for y in range(topo + 30, topo + 150, 4)])
    return float(np.median(bordas.mean(1))), float(topo), float(np.median(bordas[:, 1] - bordas[:, 0]))


def rigido(A, B):
    """o movimento rígido (giro + deslocamento, SEM mudar de tamanho) que leva os pontos A nos pontos B (Kabsch)."""
    a, b = A.mean(0), B.mean(0); U, _, Vt = np.linalg.svd((A - a).T @ (B - b))
    d = np.sign(np.linalg.det(Vt.T @ U.T)); Rm = Vt.T @ np.diag([1, 1, d]) @ U.T
    return Rm, b - Rm @ a


def pose(fs, qps=24):
    """A corrente aprovada, começando pela cabeça (cabeça -> aro -> olho -> luz): o aro é FILHO da cabeça. No quadro 0
    (o retrato aprovado) ele é preso num ponto do crânio — no alto, no eixo da cabeça —; em cada quadro a cabeça faz
    UM movimento rígido em 3D (medido pelos pontos firmes do rosto) e o aro vai junto: não sai do centro do crânio
    quando a cabeça inclina ou vira, e não muda de tamanho (é rígido). Como o olho no aro.
    Volta (mov, vira): mov = inclinação (graus), escala (sempre 1), tx, ty por quadro; vira = quanto a cabeça vira
    (graus, positivo = para a direita da tela), que soma no giro do aro. O assentir (para frente e para trás) leva o
    aro para cima e para baixo; a abertura do aro não muda com ele: medido pelo rosto ele pula até 4° de um quadro
    para o outro com a cabeça parada (01/12), e o aro "respiraria"."""
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    op = vision.FaceLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path=str(MODELO_ROSTO)), num_faces=1,
                                      running_mode=vision.RunningMode.VIDEO)
    lm = vision.FaceLandmarker.create_from_options(op); i = 0

    def mede(f):
        nonlocal i
        L = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)), i * 1000 // qps).face_landmarks; i += 1
        return np.array([[L[0][k].x * 1280, L[0][k].y * 720, L[0][k].z * 1280] for k in RIGIDOS]) if L else None
    # o rastreio leva ~6 medidas para assentar (12/12: na 2ª medida do mesmo quadro 0 ainda faltavam 3 px, e o aro dava um pulo
    # no começo de todo rosto e ficava 3 px acima no resto): o quadro 0 é medido até parar de mudar, e essa é a referência
    ant, P0 = None, mede(fs[0])
    while ant is None or (np.abs(P0 - ant)[:, :2].mean() > 0.02 and i < 40): ant, P0 = P0, mede(fs[0])
    P = [P0] + [mede(f) for f in fs[1:]]
    lm.close()
    cx, topo, larg = contorno(fs[0])
    A0 = np.array([cx, topo, P[0][:, 2].min() + EIXO * larg])          # onde o aro é preso no crânio
    ult = (np.eye(3), np.zeros(3)); v = []
    for p in P:
        Rm, t = ult = rigido(P[0], p) if p is not None else ult
        A = Rm @ A0 + t
        v.append((math.degrees(math.atan2(Rm[1, 0], Rm[0, 0])), -math.degrees(math.atan2(Rm[0, 2], Rm[2, 2])), A[0], A[1]))
    v = nd.gaussian_filter1d(np.array(v), 1.5, axis=0, mode='nearest')
    mov = []
    for ang, _, x, y in v:                                  # gira em volta do ponto do aro e o leva ao lugar dele no quadro
        M = matriz(ang, 1.0, 0, 0)[:, :2]; t = np.array([x, y]) - M @ A0[:2]
        mov.append((ang, 1.0, t[0], t[1]))
    return np.array(mov), v[:, 1] - v[0, 1]


def fundo_do_video(fs):
    """o fundo vazio DESTE vídeo: em cada ponto, a mediana dos quadros em que aquele ponto é fundo no próprio quadro.
    Onde a cabeça nunca sai, fica o fundo vazio do Flow."""
    ids = range(0, len(fs), 2)
    livres = [nd.binary_erosion(C.mascara(fs[i].astype(np.float32)) > 0.995, iterations=8) for i in ids]
    B = np.full((720, 1280, 3), np.nan, np.float32)
    for y in range(0, 720, 60):                                        # em faixas, para caber na memória
        pilha = np.stack([np.where(l[y:y + 60, :, None], fs[i][y:y + 60], np.nan).astype(np.float16) for i, l in zip(ids, livres)])
        with np.errstate(all='ignore'): B[y:y + 60] = np.nanmedian(pilha.astype(np.float32), 0)
    vazio = np.isnan(B[..., 0]); B[vazio] = C.fundo_vazio()[vazio]
    return nd.gaussian_filter(B, (6, 6, 0))                            # o fundo é liso: tira o grão do vídeo


def matriz(ang, esc, tx, ty):
    r = math.radians(ang)
    return np.array([[esc * math.cos(r), -esc * math.sin(r), tx], [esc * math.sin(r), esc * math.cos(r), ty]], np.float32)


def rodar(nome, qps=24, semente=157):
    fs = quadros(nome); n = len(fs)
    mov, vira = pose(fs, qps)
    metal, olho_aro, _ = C.ler(); aro = C.Aro(metal, olho_aro)
    tex = V.Textura(); pisc = [tex(q) for q in O.piscada(O.Olho())]
    giros, piscadas, passos = V.roteiro_calmo(n / qps, qps, len(pisc) / qps, semente)
    giros = [g + v for g, v in zip(giros, vira)]                                   # o aro vira com a cabeça
    um = np.ones((720, 1280), np.float32); B = fundo_do_video(fs)
    d = SAIDA / f'quadros_{nome}'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i in range(n):
        M = matriz(*mov[i]); w = lambda im: cv2.warpAffine(im, M, (1280, 720), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        I = fs[i].astype(np.float32); fundo = C.mascara(I, B); cab = 1 - fundo
        texs = V.texturas_no_quadro(i / qps, qps, piscadas, olho_aro, pisc)
        tras, a, metal_f, olhos_f = aro.partes(giros[i], texs)
        tras, a, metal_f, olhos_f = w(tras), w(a[..., 0])[..., None], w(metal_f), w(olhos_f)     # o aro vai com a cabeça
        luz = w(V.luz_na_cabeca(texs, giros[i], um)) * cab[..., None]                          # a luz também
        out = C.Aro.juntar(C.luz_suave(I, luz), fundo, tras, a, metal_f, olhos_f)
        Image.fromarray(out.astype(np.uint8)).save(d / f'{i:04d}.png')
    destino = SAIDA / f'rosto_{nome}.mp4'
    ff = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(qps), '-i', str(d / '%04d.png')]
    subprocess.run(ff + ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(destino)], check=True)
    lado = SAIDA / f'rosto_{nome}_lado.mp4'                            # o Hoje ao lado do montado
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(HOJE.get(nome, entrada(nome))), '-i', str(destino), '-filter_complex',
                    '[0:v]scale=960:540[a];[1:v]scale=960:540[b];[a][b]hstack', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
                    '-preset', 'veryfast', str(lado)], check=True)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir()
    (SAIDA / f'rosto_{nome}_movimento.json').write_text(json.dumps(mov.round(3).tolist()))
    print(destino, 'virada %.0f° a %.0f° · inclinação máx %.1f° · escala %.3f–%.3f · deslocamento máx %.1f px' % (
        vira.min(), vira.max(), abs(mov[:, 0]).max(), mov[:, 1].min(), mov[:, 1].max(), np.hypot(mov[:, 2], mov[:, 3]).max()))


if __name__ == '__main__':
    rodar(sys.argv[1])
