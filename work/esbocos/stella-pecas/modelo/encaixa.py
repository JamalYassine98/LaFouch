"""O ENCAIXADOR (dono 23/12 17:17: "pq não testa ferramentas que encaixem ela? Para ver se monta corretamente?").
   Abre a propria Oficina, mostra UMA peca de cada vez nos 8 lados e a poe em cima da mesma parte do desenho aprovado (colecao.npz). Nota = o que bate / (o que bate + o que falta + o que sobra).
   O que esta escondido atras de outra parte nao conta contra. Depois mexe sozinho no tamanho e no lugar da peca, um pouquinho de cada vez, e fica com o que bate mais.
   python3 encaixa.py [mede|ajusta] [pecas]   -> grava em oficina/montada.json (encaixe) e a prova em telas/encaixe.jpg"""
import sys, json, pathlib, base64, http.server, threading, functools, cv2, numpy as np
from playwright.sync_api import sync_playwright
A = pathlib.Path(__file__).resolve().parent; O = A / 'oficina'; L = ['frente', 'frente34', 'esquerda', 'costas34', 'costas', 'costas34d', 'direita', 'direita34']; z = np.load(A / 'colecao.npz')
# peca: [rotulos dela no desenho], [rotulos que podem esconde-la], medidas que o encaixador pode mexer [caminho, passo]
P = dict(cabeca=([1], [2, 3, 4, 5, 6], [('cabeca.s', .01), ('cabeca.y', .006), ('cabeca.z', .006)]),
    blusa=([2], [1, 3, 4, 5, 6, 7, 8], [('blusa.y', .006), ('blusa.z', .006), ('blusa.l', .03), ('blusa.f', .03), ('blusa.h', .02)]),
    saia=([9], [2, 3, 4, 5, 6, 7, 8], [('saia.s', .012), ('saia.y', .006), ('saia.z', .006)]),
    bracoE=([3, 5], [1, 2, 4, 6, 9, 7], [('braco.ombro.0', .006), ('braco.ombro.1', .006), ('braco.ombro.2', .006), ('braco.pulso.0', .008), ('braco.pulso.2', .008), ('braco.s', .02)]),
    maoE=([7], [9, 2, 3, 4, 5, 6, 8], [('mao.s', .03), ('mao.abre', .05), ('mao.frente', .05)]))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else 'mede'; quais = sys.argv[2:] or list(P); h = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=str(O))); threading.Thread(target=h.serve_forever, daemon=True).start(); u = f'http://127.0.0.1:{h.server_port}'
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); g = b.new_page(viewport=dict(width=400, height=850)); g.on('pageerror', lambda e: print('E', e)); g.route('**/*', lambda r: r.continue_() if u in r.request.url or r.request.url.startswith('data:') else r.abort()); g.add_init_script('window.PARADA=1'); g.goto(u + '/index.html'); g.wait_for_function('window.VIVOS&&VIVOS.ela', timeout=60000)
        g.evaluate("""async (R) => { const V = VIVOS.ela, T = V.T, N = 2; T.cv.width = 600 / N; T.cv.height = 1000 / N; window.ROT = R.map(s => Uint8Array.from(atob(s), c => c.charCodeAt(0)));   /* os rotulos do desenho, na metade do tamanho */
          window.poe = E => { for (const k in E) T.d.encaixe[k] = E[k] }; window.ANG = R.map((_, i) => i * 45); window.olha = (p, i) => { V.M.a = T.corpo.a = ANG[i] * Math.PI / 180; V.P.cint = { ...V.P.cint, a: T.corpo.a }; T.so = p; const e = .6345, W = 600 / e, H = 1000 / e; T.desenha(W / 2, 35.8 / e, W, H); return T.k.getImageData(0, 0, 300, 500).data };
          window.saias = []; window.cabs = []; window.vira = i => { { const s = V.Q; s.cint = { ...s.cint, x: 0, y: 0, a: ANG[i] * Math.PI / 180 }; s.ant = { ...s.cint }; for (let k = 0; k < s.n; k++) { const m = s.mundo(s.r[3 * k], s.r[3 * k + 1], s.r[3 * k + 2]); s.p[3 * k] = m[0]; s.p[3 * k + 1] = m[1]; s.p[3 * k + 2] = m[2] } saias[i] = s.p.slice() }
          const c = V.P, a = ANG[i] * Math.PI / 180; c.cint = { ...c.cint, a }; cabs[i] = c.F.map(f => { const o = f.rep.slice(); for (let k = 0; k < f.n; k++) { const m = c.mundo(f.rep[3 * k], f.rep[3 * k + 1], f.rep[3 * k + 2]); o[3 * k] = m[0]; o[3 * k + 1] = m[1]; o[3 * k + 2] = m[2] } return o }) }; for (let i = 0; i < 8; i++) vira(i);
          const antes = window.olha; window.olha = (p, i) => { V.Q.p.set(saias[i]); V.Q.cint.a = ANG[i] * Math.PI / 180; V.P.F.forEach((f, k) => f.p.set(cabs[i][k])); return antes(p, i) };
          window.nota = (p, dela, esconde, so = -1) => { const r = []; for (let i = so < 0 ? 0 : so; i < (so < 0 ? 8 : so + 1); i++) { const D = olha(p, i), L = ROT[i]; let bate = 0, falta = 0, sobra = 0; for (let k = 0; k < 150000; k++) { const s = D[4 * k + 3] > 127, m = dela.includes(L[k]); if (m) { if (s) bate++; else falta++ } else if (s && !esconde.includes(L[k])) sobra++ } r.push([bate, falta, sobra]) } return r } }""",
          [base64.b64encode(cv2.resize(z['r.' + l], (300, 500), interpolation=cv2.INTER_NEAREST).tobytes()).decode() for l in L])
        d = json.loads((O / 'montada.json').read_text()); E = d['encaixe']
        def pega(c): v = E; [v := v[int(k) if k.isdigit() else k] for k in c.split('.')]; return v
        def muda(c, x):
            v = E; ks = [int(k) if k.isdigit() else k for k in c.split('.')]
            for k in ks[:-1]: v = v[k]
            v[ks[-1]] = x
        def nota(p): g.evaluate('E=>poe(E)', E); r = np.array(g.evaluate('([p,a,b])=>nota(p,a,b)', [p, P[p][0], P[p][1]]), float); return r.sum(0)[0] / r.sum(), r
        g.evaluate('E=>poe(E)', E); ang = [45. * i for i in range(8)]   # em que angulo cada lado do desenho esta de verdade (o "3/4" pintado raramente e 45): o que faz todas as pecas baterem juntas
        def junto(i, a): g.evaluate('([i,a])=>{ANG[i]=a;vira(i)}', [i, a]); r = np.array([g.evaluate('([p,a,b,i])=>nota(p,a,b,i)[0]', [p, P[p][0], P[p][1], i]) for p in ('cabeca', 'blusa', 'saia', 'bracoE')] + [g.evaluate('([a,b,i])=>nota("bracoD",a,b,i)[0]', [[4, 6], [1, 2, 3, 5, 9, 8], i])], float); return r[:, 0].sum() / r.sum()
        def angulos():
            for i in (1, 3, 5, 7):   # frente, costas e lados puros sao puros
                t = {}
                for passo, meio in ((7, None), (2, 1)):
                    m0 = 45. * i if meio is None else max(t, key=t.get)
                    for k in range(-4, 5) if meio is None else (-2, -1, 1, 2): t.setdefault(m0 + k * passo, junto(i, m0 + k * passo))
                ang[i] = max(t, key=t.get); junto(i, ang[i])
            print('angulo de cada lado do desenho', ang, flush=True)
        angulos()
        for p in quais:
            n0, r = nota(p); n = n0
            if modo == 'ajusta':
                ps = [s for _, s in P[p][2]]; reg = {c: pega(c) for c, _ in P[p][2]}; lim = lambda c, x, s: abs(x - reg[c]) <= 9 * s
                for volta in range(14):
                    melhorou = False
                    for i, (c, s) in enumerate(P[p][2]):
                        for sinal in (1, -1):
                            v = pega(c); muda(c, round(v + sinal * ps[i], 5))
                            if lim(c, pega(c), s) and (q := nota(p)[0]) > n + 2e-5: n = q; melhorou = True; break
                            muda(c, v)
                    if not melhorou:
                        ps = [x / 2 for x in ps]
                        if ps[0] < P[p][2][0][1] / 5: break
            r = nota(p)[1]; print(f'{p:8s} {n0 * 100:5.1f} -> {n * 100:5.1f}', '| por lado', (r[:, 0] / r.sum(1).clip(1) * 100).round().astype(int).tolist(), {c: round(pega(c), 4) for c, _ in P[p][2]}, flush=True)
        if modo == 'ajusta': d['lados'] = ang; (O / 'montada.json').write_text(json.dumps(d))
        V = np.load(A / 'lados.npz'); g.evaluate('()=>{VIVOS.ela.T.cv.width=600;VIVOS.ela.T.cv.height=1000}'); f = []
        for i, l in enumerate(L):
            s = g.evaluate("i=>{const e=.6345;olha(null,i);return VIVOS.ela.T.cv.toDataURL('image/png')}", i); m = cv2.imdecode(np.frombuffer(base64.b64decode(s.split(',')[1]), np.uint8), -1).astype(np.float32); ap = V[l].astype(np.float32); poe = lambda q: q[..., :3] * (q[..., 3:] / 255) + 207 * (1 - q[..., 3:] / 255); c = cv2.Canny(cv2.GaussianBlur((ap[..., 3] > 128).astype(np.uint8) * 255, (3, 3), 0), 50, 150); j = poe(m).copy()
            lb = z['r.' + l]; bo = (cv2.morphologyEx(lb, cv2.MORPH_GRADIENT, np.ones((2, 2))) > 0) & (np.arange(1000)[:, None] < 700); j[bo] = (255, 60, 0); f.append(np.vstack([q[20:690, 100:500] for q in (poe(ap), poe(m), j)]))
        cv2.imwrite(str(A / '../telas/encaixe.jpg'), np.hstack(f), [1, 88]); b.close()
if __name__ == '__main__': main()
