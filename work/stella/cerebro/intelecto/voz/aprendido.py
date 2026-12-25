"""O INTELECTO APRENDE A JULGAR A VOZ (dono 04/12 00:28–00:29; até 14/12 "o ouvido aprendido", ouvido.py — os nomes do circuito): em vez de um número pensado por alguém, a ferramenta aprende DIRETO
dos exemplos do banco de erros. Cada palavra vira a "impressão digital" do som (a camada de dentro do mesmo Ouvido fonético,
wav2vec2 — sons.ouvidos —, a média dos quadros da palavra pelo alinhamento forçado). Com as palavras que o dono marcou "ruim" e as das
falas que ele aprovou, um separador simples (regressão logística, numpy) aprende o padrão que o ouvido dele ouve — mesmo o que ninguém
soube descrever em número.
DORME até ter exemplos: só passa a reprovar com pelo menos MIN_RUINS palavras ruins e MIN_BOAS boas, e o corte é o que NÃO reprova
nenhuma palavra que o dono aprovou (o Intelecto nunca reprova o que ele aprovou). Guardado em <banco do PC>/aprendido_<lingua>.npz."""
import os, json
import numpy as np
import lugares

MIN_RUINS, MIN_BOAS = 20, 100


def vetores(arq, texto, lingua):
    """[(palavra, vetor)] — a impressão digital de cada palavra da fala"""
    import torch, librosa, sons, estudo
    y16 = librosa.load(arq, sr=16000, mono=True)[0]
    pal, seg = estudo.alinha(y16, texto, lingua)
    o = sons.ouvidos()
    with torch.no_grad():
        H = o['m'](o['fe'](y16, sampling_rate=16000, return_tensors='pt').input_values, output_hidden_states=True).hidden_states[-1][0].numpy()
    por = {}
    for s in seg:
        a = int(s['ini_s'] / 0.02); b = max(a + 1, int((s['ini_s'] + s['ms'] / 1000) / 0.02))
        por.setdefault(s.get('i', s['palavra']), [s['palavra'], []])[1].extend(range(a, min(b, len(H))))
    return [(w, H[q].mean(0)) for w, q in por.values() if q]


def treina(lingua='es'):
    """monta o exemplo de cada palavra do banco (cache por arquivo) e treina; devolve o resumo"""
    import aprende
    os.makedirs(lugares.BANCO_PC, exist_ok=True)
    cf = os.path.join(lugares.BANCO_PC, 'aprendido_cache_%s.npz' % lingua)
    cache = dict(np.load(cf, allow_pickle=True)['c'].item()) if os.path.exists(cf) else {}
    X, Y, quem = [], [], []
    for pasta, c in aprende.bancos():
        if c.get('lingua', 'es') != lingua: continue
        f = os.path.join(pasta, c['arquivo']); k = '%s|%d' % (f, os.path.getsize(f))
        if k not in cache: cache[k] = vetores(f, c['texto'], lingua)
        ruins = {p.lower() for p, x in (c.get('palavras') or {}).items() if x == 'ruim'}
        for w, v in cache[k]:
            if w.lower() in ruins: X.append(v); Y.append(1); quem.append(w)
            elif c['fala'] == 'bom': X.append(v); Y.append(0); quem.append(w)   # palavra de fala aprovada = boa; as não marcadas de fala ruim ficam de fora (incertas)
    np.savez(cf, c=np.array(cache, dtype=object))
    nr, nb = sum(Y), len(Y) - sum(Y)
    res = {'palavras_ruins': nr, 'palavras_boas': nb, 'ativo': False}
    if nr < 2 or nb < 2: res['motivo'] = 'poucos exemplos'; return res
    X = np.array(X, dtype=np.float64); Y = np.array(Y, dtype=np.float64)
    mu, sd = X.mean(0), X.std(0) + 1e-6; Z = (X - mu) / sd
    w = np.zeros(Z.shape[1]); b = 0.0; peso = np.where(Y == 1, nb / max(nr, 1), 1.0)
    for _ in range(600):   # regressão logística com L2 (as ruins pesam como as boas)
        p = 1 / (1 + np.exp(-(Z @ w + b))); g = (p - Y) * peso
        w -= 0.05 * (Z.T @ g / len(Y) + 0.01 * w); b -= 0.05 * g.mean()
    p = 1 / (1 + np.exp(-(Z @ w + b)))
    corte = float(p[Y == 0].max()) + 1e-6 if nb else 0.5   # nenhuma palavra aprovada é reprovada
    acertos = int((p[Y == 1] > corte).sum())
    res.update({'corte': round(corte, 4), 'acertos': acertos, 'ativo': nr >= MIN_RUINS and nb >= MIN_BOAS and acertos > 0})
    if not res['ativo']: res['motivo'] = 'dormindo: precisa de %d palavras ruins e %d boas (tem %d e %d)' % (MIN_RUINS, MIN_BOAS, nr, nb)
    np.savez(os.path.join(lugares.BANCO_PC, 'aprendido_%s.npz' % lingua), w=w, b=b, mu=mu, sd=sd, corte=corte, ativo=res['ativo'])
    return res


def soou(arq, frase, lingua):
    """A ENTONAÇÃO QUE A ESCOLA ENSINOU (escola/voz/estuda_voz.py, dono 24/12): a fala soou afirmação, pergunta ou exclamação? → (o que soou, o que a frase
    pede), ou None: a matéria ainda não passou da trava (99% do que ela responde), a frase tem mais de um tipo, ou ela não tem certeza."""
    import sys, pickle; casa = lugares.casa; f = casa.pc_escola('materia', 'entonacao-%s.pkl' % lingua, materia='voz')
    if not os.path.exists(f): return None
    d = pickle.load(open(f, 'rb'))
    if not d['ativo']: return None
    sys.path.insert(0, casa.escola('voz', 'estudos')); import librosa, entonacao_escola, entonacao_lugar, estudo_ouvidos_base
    pede = entonacao_escola.tipo(frase)
    if pede is None: return None
    a = librosa.effects.trim(librosa.load(arq, sr=16000)[0], top_db=35)[0]; m = entonacao_lugar.melodia_lugar(frase, a, lingua=lingua)
    if m is None: return None
    p = d['ouvido'].predict_proba([np.concatenate([m, estudo_ouvidos_base.whisper(a, lingua)[0]])])[0]
    return (d['tipos'][int(d['ouvido'].classes_[p.argmax()])], pede) if p.max() >= d['corte'] else None


def julga(arq, texto, lingua):
    """as palavras que o Intelecto aprendeu a achar robóticas (vazio se ele ainda dorme)"""
    f = os.path.join(lugares.BANCO_PC, 'aprendido_%s.npz' % lingua)
    if not os.path.exists(f): return []
    m = np.load(f)
    if not bool(m['ativo']): return []
    out = []
    for w, v in vetores(arq, texto, lingua):
        p = 1 / (1 + np.exp(-(((v - m['mu']) / m['sd']) @ m['w'] + float(m['b']))))
        if p > float(m['corte']): out.append((w, round(float(p), 3)))
    return out
