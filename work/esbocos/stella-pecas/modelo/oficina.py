"""A pagina ao vivo (dono 23/12 11:54: "eu quero ver o seu trabalho AO vivo"): junta a colecao, o ultimo resultado e o diario em oficina/ (o artifact "Oficina da Stella").
   python3 oficina.py "o que faco agora" "legenda da imagem" [imagem] [linha para o diario]"""
import sys, json, base64, pathlib, time, cv2, numpy as np, os
A = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(A)); O_ = A / 'oficina'; import colecao as CO; from dela import LADOS
os.environ['TZ'] = 'America/Asuncion'; time.tzset(); hora = time.strftime('%H:%M')
NOME = dict(frente='de frente', frente34='meio de frente, lado esquerdo', esquerda='lado esquerdo', costas34='meio de costas, lado esquerdo', costas='de costas', costas34d='meio de costas, lado direito', direita='lado direito', direita34='meio de frente, lado direito')
SEC = [('Cabeça e cabelo', ['cabeca']), ('Tronco', ['tronco']), ('Braço (do ombro ao cotovelo)', ['bracoE', 'bracoD']), ('Antebraço (do cotovelo ao pulso)', ['antebracoE', 'antebracoD']), ('Mão', ['maoE', 'maoD']), ('Saia', ['saia']), ('Coxa', ['coxaE', 'coxaD']), ('Canela', ['canelaE', 'canelaD']), ('Pé', ['peE', 'peD'])]
NOVAS = dict(cabeca=('Cabeça, sem o cabelo comprido', []), cabelo=('Cabelo comprido', ['Cabeça e cabelo']), tronco=('Blusa sem as mangas', ['Tronco']), braco=('Braço inteiro, do ombro ao punho', ['Braço (do ombro ao cotovelo)', 'Antebraço (do cotovelo ao pulso)']), mao=('Mão', ['Mão']), saia=('Saia', ['Saia']), perna=('Perna inteira, da coxa ao tornozelo', ['Coxa', 'Canela']))   # a folha do pe saiu (dono 18:52): misturava o pe esquerdo com o direito   # a parte inteira do Flow e quais recortes ela tira da pagina
NOTAS = json.loads((A / 'pecas/notas.json').read_text()) if (A / 'pecas/notas.json').exists() else {}   # parte -> o que conferi e o que ainda nao esta bom
def novas():
    o, sai = [], []
    for n, (nome, tira) in NOVAS.items():
        f = A / 'pecas' / (n + '.npz')
        if not f.exists(): continue
        z = np.load(f); alto = max(z[l].shape[0] for l in LADOS if l in z); t = []
        for l in LADOS:
            if l not in z: continue
            q = z[l]; k = 300 / alto; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); t.append(dict(lado=NOME[l], falta=False, txt='inteira', img='data:image/webp;base64,' + base64.b64encode(cv2.imencode('.webp', q, [cv2.IMWRITE_WEBP_QUALITY, 90])[1]).decode()))
        o.append(dict(nome=nome, tiras=[t], nota=NOTAS.get(n, ''), nova=True)); sai += tira
    return o, sai
def main():
    V = np.load(A / 'lados.npz'); c = np.load(A / 'colecao.npz'); vis = json.loads(str(c['vistas'])); f = O_ / 'dados.json'; d = json.loads(f.read_text()) if f.exists() else dict(diario=[], mostra='', legenda=''); P = []
    N, sai = novas()
    for nome, ps in SEC:
        if nome in sai: continue
        T = []
        for p in ps:
            t = []
            for n in LADOS:
                m = c['r.' + n] == CO.PARTES.index(p) + 1; v = int(vis[n][p] * 100); img = ''
                if m.sum() > 60:
                    ys, xs = np.where(m); s = np.s_[max(ys.min() - 3, 0):ys.max() + 4, max(xs.min() - 3, 0):xs.max() + 4]; q = V[n][s].copy(); q[..., 3] = np.minimum(q[..., 3], cv2.GaussianBlur((m[s] * 255).astype(np.uint8), (0, 0), .7)); img = 'data:image/webp;base64,' + base64.b64encode(cv2.imencode('.webp', q, [cv2.IMWRITE_WEBP_QUALITY, 88])[1]).decode()
                t.append(dict(lado=NOME[n], img=img, falta=v < 60, txt=('à vista' if v >= 85 else f'{v}% à vista') if v >= 10 else 'escondida'))
            T.append(t)
        n_ = sum(q['falta'] for t in T for q in t); P.append(dict(nome=nome, tiras=T, nota='esquerdo em cima, direito embaixo' if len(ps) > 1 else ''))
    a = sys.argv; tot = sum(len(t) for s in P for t in s['tiras']); fal = sum(q['falta'] for s in P for t in s['tiras'] for q in t)
    if len(a) > 3 and a[3]: im = cv2.imread(a[3]); k = min(1, 1600 / im.shape[1]); d['mostra'] = 'mostra.jpg?' + time.strftime('%H%M%S'); cv2.imwrite(str(O_ / 'mostra.jpg'), cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), [1, 88])
    d.update(agora=a[1], legenda=a[2] or d['legenda'], hora=hora, novas=N, partes=P, resumo='REPROVADO: estes recortes são borrados e cortados errado (o senhor viu 12:02). Ficam só para mostrar o que cada parte precisa; cada um sai daqui quando entrar a parte inteira, pintada.')
    if len(a) > 4 and a[4]: d['diario'].insert(0, [hora, a[4]])
    f.write_text(json.dumps(d, ensure_ascii=False, indent=0))
if __name__ == '__main__': main()
