"""O EXAME DO LEITOR: quanto ele acerta nas frases que nunca estudou, e quando ele deve dizer que está em dúvida.

    a prova de sempre (de_sempre: qual ficha é a desta frase?) · a prova do material (do_material) · A RÉGUA DA DÚVIDA (regua): as notas (as_notas) → escolhe numa metade das frases → mede na outra
    (julga) → guarda ao lado do leitor: a conversa só o usa com ela

Quem chama: treina, treino_outros. A régua é o fim da página "treino_entrega" do circuito."""
import json, os, random, zlib
import numpy as np
import treino_fichas, leitor
from leitor import frase as cl, sentido; from indice_do_sentido import notas, gavetas

ERRO_MAXIMO = 5      # %: com a régua, ele erra no máximo isto


def de_sempre(modelo, tr, G, prova, n=4000, diz=''):
    """A PROVA DE SEMPRE: frases nunca vistas; vale qualquer ficha que diz o mesmo → a nota, em %. diz = o começo da linha que conta a nota; sem ele, calado"""
    P = random.Random(7).sample(prova, min(n, len(prova))); V = gavetas(modelo, tr); nomes = list(V['nomes'])
    certo = sum(nomes[int(np.argmax(notas(V, q, robo, 'dono')))] in _servem(G, g) for q, (g, robo, _) in zip(sentido(modelo, [cl(j) for _, _, j in P]), P)); nota = 100 * certo / len(P)
    if diz: print('%s exame: %.1f%% (%d frases nunca vistas)' % (diz, nota, len(P)))
    return nota


def _servem(G, g): return {g, *(G.get(g) or {}).get('certas', [])}      # a ficha da frase, e as irmãs dela


def do_material(modelo, A):
    """A PROVA DO MATERIAL: em quantas aulas (das que ele nunca estudou) o que a frase quer dizer fica mais perto dela do que o que parece, mas não é → %"""
    if not A: return 0.0
    quer, engana = perto(modelo, A); return 100.0 * float(np.mean(quer > engana))


def perto(modelo, A):
    """de cada aula: o quanto a frase fica perto do que ela quer dizer, e o quanto fica perto do que só parece"""
    T = sorted({t for x in A for t in x}); ix = {t: i for i, t in enumerate(T)}
    E = modelo.encode(T, batch_size=128, normalize_embeddings=True, show_progress_bar=False, convert_to_numpy=True).astype(np.float32)
    return [np.array([E[ix[x[0]]] @ E[ix[x[k]]] for x in A], dtype=np.float32) for k in (1, 2)]


# ── A RÉGUA DA DÚVIDA ─────────────────────────────────────────────────────────────────────────────

def regua():
    """de cada língua, a nota mínima e a margem que fazem o leitor do cérebro responder só quando sabe → {língua: {minimo, margem, certo, errado, duvida, sempre: o certo sem a régua}}"""
    pasta, m = leitor.carrega(); R = {}
    for lg in sorted(x[len('gavetas-'):-len('.npz')] for x in os.listdir(pasta) if x.startswith('gavetas-') and x.endswith('.npz')):
        A, B = as_notas(pasta, m, lg); mn, mg = escolhe(A); c, e, d = julga(B, mn, mg); sc, se, _ = julga(B, -9, -9)
        R[lg] = {'minimo': round(mn, 4), 'margem': mg, 'certo': round(float(c), 1), 'errado': round(float(e), 1), 'duvida': round(float(d), 1), 'sempre': round(float(sc), 1)}
        print('%s · %d frases nunca vistas (escolhe %d · mede %d) · régua: nota mínima %.3f, margem %.3f → CERTO %.1f%% · ERRADO %.1f%% · DÚVIDA %.1f%%  (sem a régua: certo %.1f%% · errado %.1f%%)'
              % (lg, len(A) + len(B), len(A), len(B), mn, mg, c, e, d, sc, se))
    t = os.path.join(pasta, 'regua.json.novo'); json.dump(R, open(t, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(t, os.path.join(pasta, 'regua.json'))
    return R


def as_notas(pasta, m, lg):
    """o leitor lê as frases nunca vistas, com as fichas que estão no cérebro → (a nota da melhor, o quanto ela ganha da segunda, acertou?) de cada frase: as que escolhem a régua, e as que a medem"""
    z = np.load(os.path.join(pasta, 'gavetas-%s.npz' % lg)); V = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}
    nomes = list(V['nomes']); _, G, prova = treino_fichas.le(lg); M = ([], [])
    for q, (g, robo, j) in zip(sentido(m, [cl(j) for _, _, j in prova]), prova):
        s = notas(V, q, robo, 'dono'); i = np.argsort(-s)[:2]
        M[zlib.crc32(j.encode()) % 2].append((float(s[i[0]]), float(s[i[0]] - s[i[1]]), nomes[i[0]] in _servem(G, g)))
    return tuple(map(np.array, M))


def escolhe(A):
    """a régua que mais acerta sem errar demais → (a nota mínima, a margem). Nenhuma serve: a que nunca deixa responder"""
    melhor = None
    for mn in np.quantile(A[:, 0], np.linspace(0, 0.95, 40)):
        for mg in (0, .002, .005, .01, .015, .02, .03, .05, .08):
            c, e, _ = julga(A, mn, mg)
            if e <= ERRO_MAXIMO and (not melhor or c > melhor[0]): melhor = (c, float(mn), mg)
    return melhor[1:] if melhor else (1.0, 1.0)


def julga(X, mn, mg):
    """com esta régua, de cada cem frases: quantas ele acerta, quantas erra, e em quantas diz que está em dúvida"""
    r = (X[:, 0] >= mn) & (X[:, 1] >= mg); t = len(X) or 1
    return 100 * (r & (X[:, 2] == 1)).sum() / t, 100 * (r & (X[:, 2] == 0)).sum() / t, 100 * (~r).sum() / t
