"""Os comportamentos do aro (dono 01/12, elaborados; testes de graça com as peças aprovadas):
conferindo · selo · atencao · alerta · olhar · varias  ->  saida/comp_<nome>.mp4
Regras (dono 01/12, 18:05): um aviso acende nos olhos que JÁ ESTÃO NA FRENTE, o mais no meio primeiro (saber qual
olho é qual parte é difícil; a parte é dita em outro lugar); enquanto houver aviso o aro fica quieto, para o olho
aceso não sumir atrás da cabeça; cada aviso fica no olho onde nasceu (um olho, uma história; o novo acende no
próximo olho da frente livre); cada olho aceso olha para o seu problema
e os azuis olham para o mais grave; quando é o Argus inteiro (selo, alerta grave) os 8 trocam JUNTOS, no mesmo
instante. O aro gira sempre da esquerda para a direita, QUANTO gira é sorteado também nos comportamentos (nunca
para exatamente onde começou) e o descanso é onde ele parou. Olho colorido ou olhando para
algo não pisca (está atento)."""
import sys, math, pathlib, subprocess, numpy as np
from PIL import Image
import camadas as C, olho as O, vida as V

AQUI = pathlib.Path(__file__).resolve().parent; SAIDA = AQUI / 'saida'
PARTES = ['App', 'Site', 'Nuvem', 'Pedidos', 'Mercadoria', 'Pagamentos', 'Segurança', 'Equipe']
QPS = 24
FUNDO_OLHO = 300.0      # quão "longe" o olho imagina o ponto (px): define o ângulo do olhar até ele


def suave(t):
    t = min(max(t, 0.0), 1.0); return (1 - math.cos(math.pi * t)) / 2


class Pecas:
    """o que é igual em todos os quadros: retrato, metal, olhos de cada cor (com cache por olhar), piscada."""
    def __init__(self):
        metal, self.olho_aro, _ = C.ler(); self.I, self.fundo = C.cabeca(); self.aro = C.Aro(metal, self.olho_aro)
        self.cab = 1 - self.fundo; self.tex = V.Textura(); self.olhos = {}; self.cache = {}
        self.pisc = [self.tex(q) for q in O.piscada(O.Olho())]

    def textura(self, cor, yaw=0.0, pitch=0.0):
        """o olho no tamanho do aro, olhando exatamente para (yaw, pitch) — sem arredondar o ângulo: o olhar anda
        liso quadro a quadro (antes eram degraus de 2°, e a íris andava aos trancos)."""
        yaw = float(np.clip(yaw, -28, 28)); pitch = float(np.clip(pitch, -25, 25))
        if cor == 'azul' and abs(yaw) < 1e-3 and abs(pitch) < 1e-3: return self.olho_aro
        if cor not in self.olhos:
            e = np.asarray(Image.open(O.F / O.ARQ[cor][0]).convert('RGB')).astype(np.float32)
            self.olhos[cor] = O.Olho(cor).pequeno(self.tex.caixa, self.tex.tam, V.Textura._fundo(e))
        return self.olhos[cor].imagem(yaw, pitch).astype(np.float32)


def theta(k, giro):
    return math.radians(C.GEO['fase0'] + 45 * k + giro)


def olhos_da_frente(giro):
    """os olhos à mostra na frente (por cima do cabelo), do mais no meio para o mais de lado."""
    fr = [k for k in range(8) if C.e_frente(theta(k, giro))]
    return sorted(fr, key=lambda k: abs(C.tela(theta(k, giro))[0] - C.GEO['cx']))


def giro_para_frente(k, giro_atual):
    """quanto girar (sempre para a frente) para o olho k ficar na frente e no meio (θ = 270°, por cima do cabelo)."""
    alvo = 270 - C.GEO['fase0'] - 45 * k
    d = (alvo - giro_atual) % 360
    return 0.0 if d > 355 else d                     # já está na frente: não dá uma volta inteira à toa


def olhar_para(k, giro, px, py):
    x, y = C.tela(theta(k, giro))
    return math.degrees(math.atan2(x - px, FUNDO_OLHO)), math.degrees(math.atan2(y - py, FUNDO_OLHO))


def luz_rapida(texs, giro, cab):
    """a luz dos olhos no cabelo (a mesma conta do vida.py), só perto de cada olho, para ir mais rápido."""
    luz = np.zeros((720, 1280, 3), np.float32); R = V.LUZ_RAIO; w = int(3 * R)
    for k in range(8):
        th = theta(k, giro); _, _, cor, (x, y) = C.fonte_de_luz(texs[k], th)   # a luz sai da íris
        peso = V.LUZ_FORCA * (1.0 if C.e_frente(th) else V.LUZ_TRAS)
        x0, x1, y0, y1 = max(int(x) - w, 0), min(int(x) + w, 1280), max(int(y) - w, 0), min(int(y) + w, 720)
        if x0 >= x1 or y0 >= y1: continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        luz[y0:y1, x0:x1] += peso * cor * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * R * R))[..., None]
    return luz * cab[..., None]


class Olhos:
    """o estado de cada olho num quadro: cor (com troca suave), para onde olha, e piscada."""
    def __init__(self):
        self.cor = ['azul'] * 8; self.cor_antes = ['azul'] * 8; self.troca_t0 = [-9.0] * 8
        self.alvo = [None] * 8                # None = olha para a frente; ou (px, py)
        self.olhar = None                      # o olhar de cada olho agora (yaw, pitch): ele SEGUE o alvo, não pula
        self.t_antes = None
        self.pisca = {}                        # k -> (t0, vel)

    def mudar_cor(self, k, cor, t):
        if self.cor[k] != cor: self.cor_antes[k], self.cor[k], self.troca_t0[k] = self.cor[k], cor, t

    SEGUE = 0.2           # quão rápido o olho alcança para onde deve olhar (s): sem pulo, um pouco mais calmo (dono)

    def texturas(self, P, t, giro):
        out = []
        alvos = [(0.0, 0.0) if self.alvo[k] is None else olhar_para(k, giro, *self.alvo[k]) for k in range(8)]
        if self.olhar is None: self.olhar = list(alvos)
        f = 1 - math.exp(-(t - self.t_antes) / self.SEGUE) if self.t_antes is not None else 1.0
        self.olhar = [(a + (b - a) * f, c + (d - c) * f) for (a, c), (b, d) in zip(self.olhar, alvos)]; self.t_antes = t
        for k in range(8):
            yaw, pitch = self.olhar[k]
            m = suave((t - self.troca_t0[k]) / 0.5)
            tx = P.textura(self.cor[k], yaw, pitch)
            if m < 1: tx = P.textura(self.cor_antes[k], yaw, pitch) * (1 - m) + tx * m
            if k in self.pisca and self.cor[k] == 'azul' and self.alvo[k] is None and m >= 1 and abs(yaw) + abs(pitch) < 1:
                t0, vel = self.pisca[k]; j = int(round((t - t0) * QPS * vel))
                if 0 <= j < len(P.pisc): tx = P.pisc[j]
            out.append(tx)
        return out


def gravar(nome, quadros_fn, segundos, P):
    d = SAIDA / f'quadros_{nome}'; d.mkdir(exist_ok=True)
    for f in d.glob('*.png'): f.unlink()
    for i in range(int(segundos * QPS)):
        giro, texs = quadros_fn(i / QPS)
        q = C.Aro.juntar(C.luz_suave(P.I, luz_rapida(texs, giro, P.cab)), P.fundo, *P.aro.partes(giro, texs))
        Image.fromarray(q.astype(np.uint8)).save(d / f'{i:04d}.png')
    destino = SAIDA / f'comp_{nome}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(QPS), '-i', str(d / '%04d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'veryfast', str(destino)], check=True)
    for f in d.glob('*.png'): f.unlink()
    d.rmdir(); print(destino)


class Giro:
    """o ângulo do aro: uma lista de movimentos (início, graus, duração), sempre para a frente, saindo e chegando
    devagar; ou um trecho contínuo (conferindo)."""
    def __init__(self, inicio=0.0):
        self.base = inicio; self.mov = []

    def passo(self, t0, graus, dur): self.mov.append(('passo', t0, graus, dur))

    def continuo(self, t0, acelera, vel, dura, freia): self.mov.append(('cont', t0, acelera, vel, dura, freia))

    def __call__(self, t):
        g = self.base
        for m in self.mov:
            if m[0] == 'passo':
                _, t0, graus, dur = m
                if t >= t0 + dur: g += graus
                elif t >= t0: g += graus * suave((t - t0) / dur)
            else:
                _, t0, a, v, d, f = m; tt = t - t0
                if tt <= 0: continue
                # velocidade sobe de 0 a v em a s (suave), fica d s, desce a 0 em f s: o ângulo é a área
                def area(x):
                    if x <= a: return v * (x - a / math.pi * math.sin(math.pi * x / a)) / 2
                    s = v * a / 2
                    if x <= a + d: return s + v * (x - a)
                    s += v * d; y = min(x - a - d, f)
                    return s + v * (y + f / math.pi * math.sin(math.pi * y / f)) / 2
                g += area(tt)
        return g


def conferindo(P):
    """sai de onde parou, acelera em 1,5 s, gira contínuo 9 s (tarefa grande: 120°/s), freia em 2,5 s e para onde
    parar — esse ponto vira o descanso. Piscadas soltas continuam (ele está trabalhando, não em alerta)."""
    G = Giro(31.0); G.continuo(1.5, 1.5, 120.0, 9.0, 2.5); E = Olhos(); E.pisca = {2: (4.0, 1.1), 6: (9.3, 1.0)}
    return gravar('conferindo', lambda t: (G(t), E.texturas(P, t, G(t))), 16, P)


def selo(P):
    """uma volta rápida e decidida — de tamanho sorteado (300° a 420°), para não parar onde começou — e os 8 ficam
    VERDES juntos, no mesmo instante; seguram; e voltam ao azul juntos. A luz verde passa pelo cabelo junto."""
    rng = np.random.default_rng(5); volta = rng.uniform(300.0, 420.0)
    G = Giro(17.0); G.passo(0.8, volta, 1.6 * volta / 360); E = Olhos()
    def f(t):
        if t >= 2.6:
            for k in range(8): E.mudar_cor(k, 'verde', 2.6)
        if t >= 5.2:
            for k in range(8): E.mudar_cor(k, 'azul', 5.2)
        return G(t), E.texturas(P, t, G(t))
    return gravar('selo', f, 8, P)


def atencao(P):
    """um problema (ex.: nos Pagamentos): o olho da frente mais no meio fica AMARELO, o aro fica quieto e todos olham
    para onde está o problema (aqui: um botão embaixo, à direita da tela)."""
    g0 = 150.0; G = Giro(g0); E = Olhos(); prob = (1150.0, 650.0); k = olhos_da_frente(g0)[0]
    def f(t):
        if t >= 0.6: E.mudar_cor(k, 'amarelo', 0.6)
        if t >= 1.4:
            for j in range(8): E.alvo[j] = prob
        return G(t), E.texturas(P, t, G(t))
    return gravar('atencao', f, 8, P)


def alerta(P):
    """alerta grave (do Argus inteiro, ex.: site fora do ar): os 8 ficam VERMELHOS juntos, no mesmo instante; o aro
    fica quieto e fica assim até alguém olhar. Os 8 olham para a frente, para quem está vendo."""
    G = Giro(52.0); E = Olhos()
    def f(t):
        if t >= 0.8:
            for k in range(8): E.mudar_cor(k, 'vermelho', 0.8)
        return G(t), E.texturas(P, t, G(t))
    return gravar('alerta', f, 7, P)


def olhar(P):
    """os 8 olham juntos para o mesmo ponto, e cada um calcula o seu ângulo: o ponto passeia pela tela (canto de
    cima à esquerda → embaixo à direita → embaixo à esquerda → centro). O aro segue no calmo."""
    G = Giro(8.0); G.passo(6.0, 55.0, 2.2); E = Olhos()
    rota = [(0.0, (640, 330)), (1.8, (120, 80)), (4.9, (1180, 660)), (8.6, (120, 660)), (11.6, (640, 330)), (13.0, (640, 330))]
    def ponto(t):
        for (t0, a), (t1, b) in zip(rota, rota[1:]):
            if t <= t1:
                s = suave((t - t0) / (t1 - t0)); return (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s)
        return rota[-1][1]
    def f(t):
        p = ponto(t)
        for j in range(8): E.alvo[j] = p if 1.0 <= t <= 12.0 else None
        return G(t), E.texturas(P, t, G(t))
    return gravar('olhar', f, 13, P)


def varias(P):
    """várias coisas ao mesmo tempo: primeiro um aviso (amarelo, ex.: Pagamentos) no olho da frente mais no meio;
    depois um alerta (vermelho, ex.: Site) no próximo olho da frente livre — cada aviso fica onde nasceu. Com aviso,
    o aro fica quieto. Cada aceso olha para o seu problema; os azuis olham para o mais grave. Resolvido o vermelho,
    os azuis passam a olhar o amarelo; resolvido tudo, os 8 ficam verdes juntos (selo) e o aro volta ao calmo com um
    giro sorteado."""
    g0 = 40.0; G = Giro(g0); E = Olhos(); fr = olhos_da_frente(g0); am, ve = fr[0], fr[1]
    prob_site, prob_pag = (180.0, 120.0), (1150.0, 650.0)
    rng = np.random.default_rng(8); graus = rng.uniform(20.0, 110.0); vel = rng.triangular(15.0, 32.0, 60.0)
    G.passo(15.5, graus, float(np.clip(graus / vel, 0.8, 4.0)))      # tudo resolvido: volta ao calmo
    def f(t):
        if t >= 1.0 and t < 12.5: E.mudar_cor(am, 'amarelo', 1.0); E.alvo[am] = prob_pag
        if 3.0 <= t < 9.0:                                          # chega o vermelho, no próximo olho da frente
            E.mudar_cor(ve, 'vermelho', 3.0); E.alvo[ve] = prob_site
            for j in range(8):
                if j not in (am, ve): E.alvo[j] = prob_site         # os azuis olham para o mais grave
        if 9.0 <= t < 12.5:                                         # resolvido o vermelho
            E.mudar_cor(ve, 'azul', 9.0)
            for j in range(8):
                if j != am: E.alvo[j] = prob_pag
        if t >= 12.5:
            for j in range(8): E.alvo[j] = None
            E.mudar_cor(am, 'azul', 12.5)
            if t >= 13.2:
                for k in range(8): E.mudar_cor(k, 'verde', 13.2)
            if t >= 14.8:
                for k in range(8): E.mudar_cor(k, 'azul', 14.8)
        return G(t), E.texturas(P, t, G(t))
    return gravar('varias', f, 18, P)


if __name__ == '__main__':
    P = Pecas()
    for nome in sys.argv[1:]: globals()[nome](P)
