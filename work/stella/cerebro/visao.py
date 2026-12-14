# A VISÃO DA STELLA · ACHA O QUE DEU ERRADO NA TELA (a peça Visão do circuito, dono 14/12 16:20; até 14/12 "o olho da tela" do Argus) (a sua tela ao vivo, parte (d), aprovada pelo dono 13/12 15:25/16:16;
# esboço work/esbocos/tela-ao-vivo/ESBOCO.md). Lê o VÍDEO da tela (os 20 s do anel do LfTelaPlugin, ou um vídeo que o dono gravou à mão)
# e marca, SEM IA, os momentos que importam:
#   piscou  uma mudança grande que VOLTA em menos de 0,3 s (o bug que dura 1–2 quadros e passa entre duas fotos);
#   travou  a tela parada mais de 3 s depois de um toque (só quando se sabe onde houve toque: --toques);
#   apagou  um quadro todo preto ou todo branco.
# Só esses pedaços vão à IA para olhar, com o momento exato (as fotos de antes, do momento e de depois) — o resto não gasta nada.
# Uso: python3 work/stella/cerebro/visao.py <video.mp4> [--toques 1.2,5.0] [--saida <pasta das fotos>]
import json, os, sys
import cv2

LARGURA = 180          # o quadro é olhado pequeno (o que pisca muda a tela inteira ou um bloco grande; o pequeno basta e é leve)
MUDOU = 0.08           # fração dos pontos que mudaram para contar como "mudança grande"
PONTO = 24             # quanto um ponto muda (0–255) para contar como mudado
VOLTA = 0.3            # segundos: a mudança que volta antes disso é "piscou"
PARADA = 3.0           # segundos: a tela parada depois de um toque é "travou"


def _pequeno(q):
    h, w = q.shape[:2]
    return cv2.cvtColor(cv2.resize(q, (LARGURA, max(1, h * LARGURA // w)), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)


def _mudanca(a, b):   # a fração dos pontos que mudaram de um quadro para o outro
    return float((cv2.absdiff(a, b) > PONTO).mean())


def _apagado(g):   # o quadro inteiro de uma cor só, escuro ou claro
    m, d = cv2.meanStdDev(g)
    return float(d[0][0]) < 4 and (float(m[0][0]) < 16 or float(m[0][0]) > 240)


def quadros(video):
    """o vídeo → [(segundo, quadro pequeno, quadro inteiro)]."""
    c = cv2.VideoCapture(video); fps = c.get(cv2.CAP_PROP_FPS) or 30.0; out = []; i = 0
    while True:
        ok, q = c.read()
        if not ok: break
        t = c.get(cv2.CAP_PROP_POS_MSEC) / 1000.0 or i / fps
        out.append((t, _pequeno(q), q)); i += 1
    c.release()
    return out


def olha(Q, toques=()):
    """os quadros [(segundo, pequeno, inteiro)] → os momentos [{o, em, ate?, i}], na ordem do tempo."""
    M = []; apagado = False
    for i, (t, g, _) in enumerate(Q):
        a = _apagado(g)
        if a and not apagado: M.append({'o': 'apagou', 'em': round(t, 3), 'i': i})
        apagado = a
        if a or i == 0 or _mudanca(Q[i - 1][1], g) < MUDOU: continue   # o quadro apagado já é o momento (não conta também como piscou)
        antes = Q[i - 1][1]   # mudou muito: se volta ao de antes em menos de VOLTA, piscou
        for j in range(i + 1, len(Q)):
            if Q[j][0] - t > VOLTA: break
            if _mudanca(antes, Q[j][1]) < MUDOU / 4:
                M.append({'o': 'piscou', 'em': round(t, 3), 'ate': round(Q[j][0], 3), 'i': i}); break
    for tq in toques:   # travou: depois do toque, nenhum quadro muda por mais de PARADA segundos
        L = [(t, g) for t, g, _ in Q if t >= tq]
        if len(L) < 2 or L[-1][0] - tq < PARADA: continue
        primeiro = next((t for (t0, a), (t, b) in zip(L, L[1:]) if _mudanca(a, b) >= MUDOU / 4), None)
        if primeiro is None or primeiro - tq > PARADA:
            M.append({'o': 'travou', 'em': round(tq, 3), 'i': next(i for i, (t, _, _) in enumerate(Q) if t >= tq)})
    return sorted(M, key=lambda m: m['em'])


def fotos(Q, M, pasta):
    """as fotos de cada momento (antes · o momento · depois), para a IA olhar só isso."""
    os.makedirs(pasta, exist_ok=True)
    for n, m in enumerate(M):
        for nome, k in (('antes', m['i'] - 1), ('momento', m['i']), ('depois', min(len(Q) - 1, m['i'] + 3))):
            if 0 <= k < len(Q):
                f = os.path.join(pasta, '%02d-%s-%s.jpg' % (n + 1, m['o'], nome)); cv2.imwrite(f, Q[k][2], [cv2.IMWRITE_JPEG_QUALITY, 80])
                m.setdefault('fotos', []).append(f)
    return M


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__ or 'uso: visao.py <video.mp4> [--toques 1.2,5.0] [--saida <pasta>]'); sys.exit(1)
    toques = [float(x) for x in a[a.index('--toques') + 1].split(',')] if '--toques' in a else []
    Q = quadros(a[0]); M = olha(Q, toques)
    if '--saida' in a: fotos(Q, M, a[a.index('--saida') + 1])
    print(json.dumps({'quadros': len(Q), 'segundos': round(Q[-1][0], 2) if Q else 0,
                      'momentos': [{k: v for k, v in m.items() if k != 'i'} for m in M]}, ensure_ascii=False))
