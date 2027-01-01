"""APRENDE COM O OUVIDO DO DONO: ele diz se a fala ficou boa ou ruim e, se quiser, em que palavra e por quê.

    guarda   o som e o juízo, no banco de erros do PC (fora do projeto) → e a nota no placar da escola
    aprende  mede todas as falas julgadas, as do projeto e as do PC, só na língua daquela → o limite de cada número (voz_medidas): o que mais concorda com ele
    treina   e o padrão que não cabe num número: a impressão que cada palavra deixa no ouvido. Dorme até ter exemplos
    julga    o que ele aprendeu, numa fala nova. Nunca reprova o que o dono aprovou

Pedidos: {"ensina": {"arquivo", "texto", "lingua": "es", "fala": "ruim", "palavras": {"esfuerzo": "ruim"}, "motivo": "soa robótico"}} · {"aprende": {"lingua": "es"}}"""
import glob, json, os, shutil, time
import numpy as np
import lugares

NUMEROS = ['s_centro_hz', 'hnr', 'micro_melodia', 'jitter', 'shimmer', 'h1h2', 'inclinacao', 'agudos_lisura', 'sopro_tom', 'troca_max']
CORTES = [(1, 99), (2, 98), (3, 97), (5, 95)]        # onde cortar, na gente de verdade: quantos de cada 100 ficam de fora, embaixo e em cima
MIN_RUINS, MIN_BOAS = 20, 100
_no_pc = lambda *a: os.path.join(lugares.BANCO_PC, *a)
_le = lambda f: json.load(open(f, encoding='utf-8'))
_ruins = lambda c: {p for p, x in (c.get('palavras') or {}).items() if x == 'ruim'}


def pedido(p, saida, base):
    r = {'falas': []}; fala = {'arquivo': 'banco', 'ok': True, 'problemas': []}
    try:
        if p.get('ensina'): r['ensinou'] = guarda(p['ensina'])
        r['aprendeu'] = aprende((p.get('ensina') or p['aprende']).get('lingua', 'es'))
    except Exception as e: fala = {'arquivo': 'banco', 'ok': False, 'problemas': ['não aprendeu: %s: %s' % (type(e).__name__, str(e)[:200])]}
    r['falas'].append(fala); return r


def guarda(d):
    """UMA FALA JULGADA → o nome dela no banco. Sem o placar, segue: o banco já guardou"""
    os.makedirs(_no_pc('audios'), exist_ok=True); j = _no_pc('casos.json'); nome = time.strftime('%Y%m%d-%H%M%S-') + os.path.basename(d['arquivo']); lingua = d.get('lingua', 'es')
    C = _le(j) if os.path.exists(j) else {'sobre': 'banco de erros do PC (o ouvido do dono, o_que_o_dono_julgou.py)', 'casos': []}; shutil.copy(d['arquivo'], _no_pc('audios', nome))
    C['casos'].append({'arquivo': nome, 'texto': d['texto'], 'lingua': lingua, 'fala': d['fala'], 'palavras': d.get('palavras', {}), 'dono': d.get('motivo', ''), 'quando': time.strftime('%d/%m %H:%M')}); json.dump(C, open(j, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try: import placar; placar.anota('voz', d.get('robo') or 'stella', {'fala': d['fala'], 'lingua': lingua, 'arquivo': nome, 'ruins': sorted(_ruins(d))[:20]})
    except Exception: pass
    return nome


def casos(lingua):
    """as falas julgadas nesta língua, as do projeto e as do PC → [(o som, a fala)]"""
    return [(os.path.join(b, 'audios', c['arquivo']), c) for b in (os.path.join(lugares.JULGA, 'erros'), lugares.BANCO_PC) if os.path.exists(os.path.join(b, 'casos.json')) for c in _le(os.path.join(b, 'casos.json'))['casos'] if c.get('lingua', 'es') == lingua]


def medidas_do_banco(lingua):
    """→ [(a fala, os números de cada palavra)]; cada fala é medida uma vez só (v2: muda quando voz_medidas muda)"""
    import voz_medidas
    os.makedirs(lugares.BANCO_PC, exist_ok=True); g = _no_pc('medidas_cache.json'); ja = _le(g) if os.path.exists(g) else {}; R = []
    for f, c in casos(lingua):
        k = 'v2|%s|%d' % (f, os.path.getsize(f))
        if k not in ja: ja[k] = voz_medidas.mede(f, c['texto'], lingua)['palavras']
        R.append((c, ja[k]))
    json.dump(ja, open(g, 'w', encoding='utf-8'), ensure_ascii=False); return R


def aprende(lingua='es'):
    """O LIMITE DE CADA NÚMERO → limites_humanos_<língua>.json, que o juiz do robótico usa. Só entra o número que mais acerta do que erra"""
    gente = sorted(glob.glob(os.path.join(lugares.CAIXA, 'resultados', 'medidas-humanos-*', 'resultado.json')), key=lambda f: int(f.split('medidas-humanos-')[1].split(os.sep)[0]))[-1]        # a medição de gente mais nova
    G = [w for m in _le(gente)['voz']['medidas'] for w in m['palavras']]; C = medidas_do_banco(lingua)
    LIM = {'fonte': 'humanos: %d palavras de paraguaios; cortes escolhidos pelo banco de erros (%d falas julgadas pelo dono)' % (len(G), len(C)), 'escolha': {}}
    for k in NUMEROS:
        v = np.array([w[k] for w in G if isinstance(w.get(k), (int, float))])
        if len(v) < 100: continue
        nota, corte, a, b, acerto, erro = max((_concorda(k, v, c, C) for c in CORTES), key=lambda x: x[0])
        if nota > 0: LIM[k] = [round(a, 3), round(b, 3)]; LIM['escolha'][k] = {'corte': 'p%d–p%d' % corte, 'acertos': acerto, 'falsos_alarmes': erro}
    json.dump(LIM, open(_no_pc('limites_humanos_%s.json' % lingua), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try: LIM['aprendido'] = treina(lingua)
    except Exception as e: LIM['aprendido'] = {'ativo': False, 'motivo': 'não treinou: %s: %s' % (type(e).__name__, str(e)[:120])}
    return LIM


def _concorda(k, v, corte, C):
    """com este corte, quanto o número concorda com o dono: acerta a fala ruim; e reprovar uma que ele aprovou pesa o dobro → (a nota, o corte, os dois limites, os acertos, os erros)"""
    a, b = (float(np.percentile(v, c)) for c in corte); acerto = erro = 0
    for c, palavras in C:
        fora = {w['palavra'] for w in palavras if isinstance(w.get(k), (int, float)) and not a <= w[k] <= b}; ruins = _ruins(c)
        if ruins: acerto += bool(fora & ruins)
        elif c['fala'] == 'ruim': acerto += bool(fora)
        erro += c['fala'] == 'bom' and bool(fora - ruins)
    return acerto - 2 * erro, corte, a, b, acerto, erro


# ── o padrão que não cabe num número ──────────────────────────────────────────────────────────────────

def impressao(arq, texto, lingua):
    """a impressão que cada palavra deixa no ouvido de sons (a última camada dele, a média do tempo dela) → [(palavra, vetor)]"""
    import como_se_diz, librosa, sons, torch
    y = librosa.load(arq, sr=16000, mono=True)[0]; _, seg = como_se_diz.alinha(y, texto, lingua); o = sons.ouvidos(); P = {}
    with torch.no_grad(): H = o['m'](o['fe'](y, sampling_rate=16000, return_tensors='pt').input_values, output_hidden_states=True).hidden_states[-1][0].numpy()
    for s in seg: a = int(s['ini_s'] / 0.02); b = max(a + 1, int((s['ini_s'] + s['ms'] / 1000) / 0.02)); P.setdefault(s['i'], (s['palavra'], []))[1].extend(range(a, min(b, len(H))))
    return [(w, H[q].mean(0)) for w, q in P.values() if q]


def treina(lingua='es'):
    """separa as palavras que ele chamou de ruins das falas que aprovou → o resumo. Só acorda com exemplos que cheguem, e o corte não reprova nenhuma palavra aprovada"""
    X, Y = _exemplos(lingua); ruins, boas = sum(Y), len(Y) - sum(Y); r = {'palavras_ruins': ruins, 'palavras_boas': boas, 'ativo': False}
    if ruins < 2 or boas < 2: return dict(r, motivo='poucos exemplos')
    X, Y = np.array(X, dtype=np.float64), np.array(Y, dtype=np.float64); mu, sd = X.mean(0), X.std(0) + 1e-6; Z = (X - mu) / sd; w, b = np.zeros(Z.shape[1]), 0.0; peso = np.where(Y == 1, boas / max(ruins, 1), 1.0)
    for _ in range(600): g = (_certeza(Z, w, b) - Y) * peso; w -= 0.05 * (Z.T @ g / len(Y) + 0.01 * w); b -= 0.05 * g.mean()        # as ruins pesam como as boas
    p = _certeza(Z, w, b); corte = float(p[Y == 0].max()) + 1e-6; acertos = int((p[Y == 1] > corte).sum()); r.update(corte=round(corte, 4), acertos=acertos, ativo=ruins >= MIN_RUINS and boas >= MIN_BOAS and acertos > 0)
    if not r['ativo']: r['motivo'] = 'dormindo: precisa de %d palavras ruins e %d boas (tem %d e %d)' % (MIN_RUINS, MIN_BOAS, ruins, boas)
    np.savez(_no_pc('aprendido_%s.npz' % lingua), w=w, b=b, mu=mu, sd=sd, corte=corte, ativo=r['ativo']); return r


def _certeza(Z, w, b): return 1 / (1 + np.exp(-(Z @ w + b)))


def _exemplos(lingua):
    """→ (as impressões, 1 = ruim e 0 = boa). Numa fala ruim, as palavras que ele não marcou ficam de fora: não se sabe"""
    os.makedirs(lugares.BANCO_PC, exist_ok=True); g = _no_pc('aprendido_cache_%s.npz' % lingua); ja = dict(np.load(g, allow_pickle=True)['c'].item()) if os.path.exists(g) else {}; X, Y = [], []
    for f, c in casos(lingua):
        k = '%s|%d' % (f, os.path.getsize(f)); ruins = {p.lower() for p in _ruins(c)}
        if k not in ja: ja[k] = impressao(f, c['texto'], lingua)
        for w, v in ja[k]:
            if w.lower() in ruins or c['fala'] == 'bom': X.append(v); Y.append(int(w.lower() in ruins))
    np.savez(g, c=np.array(ja, dtype=object)); return X, Y


def julga(r, arq, texto, lingua):
    """escreve na ficha da fala (r) as palavras que o dono acharia robóticas; enquanto dorme, nada"""
    f = _no_pc('aprendido_%s.npz' % lingua); m = np.load(f) if os.path.exists(f) else None
    if m is None or not bool(m['ativo']): return
    for w, v in impressao(arq, texto, lingua):
        p = _certeza((v - m['mu']) / m['sd'], m['w'], float(m['b']))
        if p > float(m['corte']): r['problemas'].append('robótico em "%s": o Intelecto aprendeu com o dono (%.2f)' % (w, round(float(p), 3)))
