"""COMO SOOU: a conferência de falas que já estão prontas. Oito juízes, um atrás do outro, e todos dizem o que acharam; um juiz que falha vira um problema, e a fala não passa.

    o que foi dito (voz/conferencia/dito) → o ritmo → a melodia → as pontas e o volume → é a voz do robô? → os tempos, som por som → soa humano? → o robótico, palavra por palavra
    → o padrão que o dono ensinou → ◇ ninguém achou problema? SELO DADO

Pedido: {"audios": [{"arquivo": "x.wav", "texto": "…", "lingua": "pt"}]}; se quiser: "esperado" (os sons), "voz" (de quem é), "referencia" (uma fala aprovada da mesma frase).
O que gente de verdade faz está nos espelhos (voz/verdade): em português, um locutor de rádio; em espanhol, homens do Paraguai."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'voz')); import lugares

_le = lambda f: json.load(open(os.path.join(lugares.VERDADE, f), encoding='utf-8'))
ESPELHOS = {'pt': _le('espelho.json'), 'es': _le('espelho_es_py.json')}
ACABAMENTO = {'silencio_comeco_ms': (0, 60), 'silencio_fim_ms': (30, 250), 'pico': (0.30, 0.60), 'lufs': (-20.5, -17.5)}
SEMELHANCA_MIN = 0.85
_sons_de = lambda pasta: {f[:-4]: os.path.join(pasta, f) for f in sorted(os.listdir(pasta)) if f.endswith('.wav')} if os.path.isdir(pasta) else {}
VOZES = _sons_de(os.path.join(lugares.VERDADE, 'vozes'))        # as de referência; e a de cada robô, na pasta dele
for _r in lugares.casa.ROBOS: VOZES.update(_sons_de(lugares.casa.robo_voz(_r)))
_ENC = {}


def faixa(lingua='pt'):
    """o que gente de verdade faz nesta língua (de 10 a 90 de cada 100), com uma folga"""
    E = ESPELHOS.get(lingua, ESPELHOS['pt']); longa = E['pausa_longa_ms']
    return {'silabas_por_s': (E['silabas_por_s'][0], E['silabas_por_s'][2] + 0.1), 'pausa_longa_ms': (longa[0] - 30, longa[2] + 40), 'pausa_curta_ms': (E['pausa_curta_ms'][0], E['pausa_curta_ms'][2]),
            's_ms_max': E['s_ms'][2] + 30, 'pergunta': E.get('pergunta')}


def pedido(p, saida, base):
    """O SELO: só se todas as falas passaram em tudo"""
    F = todas(p['audios'], base); selo = bool(F) and all(f['ok'] for f in F)
    return {'faixa': faixa('pt'), 'espelho': ESPELHOS['pt']['fonte'], 'falas': F, 'selo': selo, 'estado': 'SELO DADO' if selo else 'SEM SELO'}


def todas(itens, base):
    F = []
    for it in itens:
        try: F.append(confere(it, base))
        except Exception as e: F.append({'arquivo': it.get('arquivo'), 'ok': False, 'problemas': ['não ouviu: %s: %s' % (type(e).__name__, e)]})
    return F


def confere(item, base):
    """uma fala pronta → a ficha dela (r): o que cada juiz mediu, os problemas, e ok"""
    import dito, librosa, natural, o_que_o_dono_julgou, ritmo, voz_medidas
    no = lambda a: a if os.path.isabs(a) else os.path.join(base, a); arq = no(item['arquivo']); texto, lingua, F = item.get('texto', ''), item.get('lingua', 'pt'), faixa(item.get('lingua', 'pt'))
    r = {'arquivo': os.path.basename(arq), 'problemas': []}; d = dito.confere(item, base); r.update({k: d[k] for k in ('palavras', 'sons', 'nota_texto')}); r['problemas'] += d['problemas']
    y, _ = librosa.load(arq, sr=ritmo.SR); ritmo.julga(r, y, texto, F); ritmo.julga_melodia(r, y, texto, F)
    _tenta(r, 'acabamento não medido: %s', acabamento, arq, y)
    if item.get('voz') in VOZES: _tenta(r, 'semelhança não medida: %s', voz_certa, arq, item['voz'])
    if item.get('referencia'): _tenta(r, 'tempo de cada som não medido: %s', tempos, arq, no(item['referencia']), texto, lingua)
    _tenta(r, 'naturalidade não medida: %s', natural.julga, arq)
    if texto: _tenta(r, 'medidas por palavra não feitas: %s: %s', voz_medidas.julga, arq, texto, lingua); _tenta(r, 'o julgar aprendido não julgou: %s', o_que_o_dono_julgou.julga, arq, texto, lingua)
    r['ok'] = not r['problemas']; return r


def _tenta(r, falhou, juiz, *a):
    """um juiz escreve na ficha (r) o que mediu e os problemas; não conseguiu medir: isso é um problema"""
    try: juiz(r, *a)
    except Exception as e: r['problemas'].append(falhou % ((type(e).__name__, str(e)[:100]) if falhou.count('%s') > 1 else type(e).__name__))


def acabamento(r, arq, y):
    """AS PONTAS, O VOLUME E O PICO"""
    import numpy as np, perfil, ritmo
    s = perfil.curvas(arq)[0]; fala = np.where(np.abs(y) > 0.02 * np.max(np.abs(y)))[0]
    ac = {'silencio_comeco_ms': round(1000 * fala[0] / ritmo.SR), 'silencio_fim_ms': round(1000 * (len(y) - fala[-1]) / ritmo.SR)}; ac['lufs'], ac['pico'] = perfil.lufs(s); r['acabamento'] = ac
    r['problemas'] += ['acabamento: %s %s (perfil %s–%s)' % (k.replace('_', ' '), ac[k], lo, hi) for k, (lo, hi) in ACABAMENTO.items() if not lo <= ac[k] <= hi]


def voz_certa(r, arq, voz):
    """É A VOZ DO ROBÔ? quanto a fala se parece com a voz aprovada (0 = outra pessoa, 1 = a mesma), pelo codificador do próprio Chatterbox"""
    import librosa
    if 'e' not in _ENC:
        from chatterbox.models.voice_encoder import VoiceEncoder
        from huggingface_hub import hf_hub_download
        from safetensors.torch import load_file
        e = VoiceEncoder(); e.load_state_dict(load_file(hf_hub_download('ResembleAI/chatterbox', 've.safetensors'))); _ENC['e'] = e.eval()
    e = _ENC['e']; sr = e.hp.sample_rate; a, b = (e.embeds_from_wavs([librosa.load(f, sr=sr)[0]], sr, as_spk=True) for f in (arq, VOZES[voz]))
    r['semelhanca'] = round(float(e.voice_similarity(a, b)), 3)
    if r['semelhanca'] < SEMELHANCA_MIN: r['problemas'].append('voz diferente: semelhança %.2f com a voz aprovada (mínimo %.2f)' % (r['semelhanca'], SEMELHANCA_MIN))


def tempos(r, arq, ref, texto, lingua):
    """OS TEMPOS, SOM POR SOM, ao lado de uma fala aprovada da mesma frase (o último som fica de fora)"""
    import como_se_diz, librosa
    sa, sr_ = (como_se_diz.alinha(librosa.load(f, sr=16000)[0], texto, lingua)[1][:-1] for f in (arq, ref)); ta, tr = (sum(x['ms'] for x in s) or 1 for s in (sa, sr_)); fora = []
    for x, z in zip(sa, sr_):
        alvo = z['ms'] * ta / tr
        if abs(x['ms'] - alvo) > 40 and not 0.5 <= x['ms'] / max(alvo, 1) <= 2: fora.append('%s de "%s" %d ms (referência %d)' % (x['som'], x['palavra'], x['ms'], alvo))
    r['tempos_fora'] = fora; r['problemas'] += ['tempo: ' + f for f in fora]
