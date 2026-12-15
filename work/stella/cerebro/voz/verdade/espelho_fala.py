"""O ESPELHO de uma fala aprovada (dono 03/12 19:15: "ajustar a régua para os tempos, fonemas e sotaque"): o mesmo ritmo.medir do Intelecto,
agora por LÍNGUA e por VOZ, a partir de falas que o dono já aprovou de ouvido — espanhol latino = as falas da Mochi ES (aprovadas 11/11);
o Guardião = as falas dele que o dono aprovar. Guarda p10/p50/p90 (como o espelho.json do português) + a MELODIA:
  pergunta = quanto a voz sobe na última sílaba forte e quanto cai no fim (em semitons, igual para voz de homem e de mulher).
Uso: python3 espelho_fala.py <pasta com .mp3/.wav> <lista.json do site ou -> <saida.json> "<fonte>" """
import sys, os, glob, json, numpy as np, librosa
import sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares, ritmo

def melodia(y, sr=ritmo.SR):
    """o contorno em semitons (relativo à mediana da própria fala): sobe = do meio ao pico do fim; cai = do pico ao último som"""
    f0, vz, _ = librosa.pyin(y, fmin=65, fmax=450, sr=sr, hop_length=160)
    st = 12 * np.log2(f0[vz] / np.nanmedian(f0[vz])) if vz.sum() > 10 else None
    if st is None or len(st) < 20: return None
    n = len(st); meio = np.median(st[int(n * .3):int(n * .6)]); fim = st[int(n * .6):]
    pico = float(np.max(fim)); ult = float(np.median(st[-max(3, n // 20):]))
    return {'sobe_st': round(pico - float(meio), 1), 'cai_st': round(pico - ult, 1), 'faixa_st': round(float(np.percentile(st, 95) - np.percentile(st, 5)), 1)}

def q3(a): return [round(float(np.percentile(a, p)), 2) for p in (10, 50, 90)] if len(a) else []

def mede(itens, fonte):
    """itens = [(arquivo, texto)] → o espelho (p10/p50/p90 + melodia de pergunta e de afirmação). Um lugar só para todas as réguas."""
    S, PC, PL, SM, PERG, AFIRM = [], [], [], [], [], []
    for fn, t in itens:
        try: y, _ = librosa.load(fn, sr=ritmo.SR)
        except Exception: continue
        d = ritmo.medir(y)
        if not d: continue
        S.append(d['sil_s']); PC += [p for p in d['pausas'] if p < 250]; PL += [p for p in d['pausas'] if p >= 250]; SM += d['s_ms']
        m = melodia(y)
        if m: (PERG if t.strip().endswith('?') else AFIRM).append(m)
    return {'fonte': fonte, 'falas': len(S), 'silabas_por_s': q3(S), 'pausa_curta_ms': q3(PC), 'pausa_longa_ms': q3(PL), 's_ms': q3(SM),
            'pergunta': {k: q3([m[k] for m in PERG]) for k in ('sobe_st', 'cai_st', 'faixa_st')} | {'falas': len(PERG)},
            'afirmacao': {k: q3([m[k] for m in AFIRM]) for k in ('sobe_st', 'cai_st', 'faixa_st')} | {'falas': len(AFIRM)}}


def roda(pedido, saida, base='.'):
    """Pedido de ESPELHO a partir da separação do sotaque: {"espelho": {"sotaque": "<id do resultado do sotaque.py>", "pasta": "...",
    "ate_sh": 0.2, "nome": "espelho_es_py", "fonte": "..."}} — mede as falas das pessoas que ficaram e grava o espelho."""
    import csv
    d = pedido['espelho']; os.makedirs(saida, exist_ok=True)
    pasta = d['pasta'] if os.path.isabs(d['pasta']) else os.path.normpath(os.path.join(base, d['pasta']))
    sot = json.load(open(os.path.normpath(os.path.join(base, d['sotaque'])), encoding='utf-8'))
    sot = sot.get('voz', sot)
    ficam = {p['id'] for p in sot['pessoas'] if p['parte_sh'] <= float(d.get('ate_sh', 0.2))}
    R = []
    for f in ('train.tsv', 'dev.tsv', 'test.tsv'):
        p = os.path.join(pasta, f)
        if os.path.exists(p): R += list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
    itens = [(os.path.join(pasta, 'clips', r['path']), r['sentence']) for r in R if r['client_id'] in ficam]
    e = mede(itens, d.get('fonte', '') + ' — %d pessoas' % len(ficam))
    json.dump(e, open(os.path.join(saida, d.get('nome', 'espelho') + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    res = {'setor': 'voz', 'espelho': e, 'falas': [{'arquivo': d.get('nome', 'espelho') + '.json', 'ok': True, 'problemas': []}], 'selo': False, 'estado': 'TESTE'}
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res


if __name__ == '__main__':
    pasta, lista, saida, fonte = sys.argv[1:5]
    texto = {}
    if lista != '-':
        for t, a in json.load(open(lista, encoding='utf-8')).items(): texto[a] = t
    arqs = sorted(glob.glob(pasta + '/*.mp3') + glob.glob(pasta + '/*.wav'))
    r = mede([(fn, texto.get(os.path.basename(fn), '')) for fn in arqs], fonte)
    json.dump(r, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(r, ensure_ascii=False))
