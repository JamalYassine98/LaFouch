"""FALA A PARTIR DOS SONS. PARADO: uma frase dita de três jeitos, e os três conferidos, lado a lado.

    A-texto.wav     a voz (Kokoro) lê o texto sozinha
    B-fonemas.wav   ela recebe os sons de cada palavra, com as correções do dicionário (como_se_diz)
    C-melodia.wav   B, com a pergunta que sobe no fim (melodia)
Pedido: {"fonemas": {"frase": "…", "lingua": "pt", "voz": "pm_santa", "velocidade": 1.0}}"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares        # (os cômodos da voz no caminho)
import como_se_diz

VOZ = {'pt': {'kokoro': 'p', 'voz': 'pm_santa', 'base': 'voz'},         # base = de onde vêm os sons da frase inteira: a leitura da própria voz, que já lê o português do Brasil
       'es': {'kokoro': 'e', 'voz': 'em_santa', 'base': 'espeak'}}      # … ou o eSpeak da língua: a voz lê o espanhol da Espanha
DITONGOS = (('aj', 'I'), ('aw', 'W'), ('ej', 'A'), ('ow', 'O'), ('oj', 'Y'))        # o alfabeto da voz: cada ditongo é uma letra só
VOGAIS = set('aeiouɐɛɔəæɪʊIWAOYãẽĩõũ')
PONTOS = '¿¡.,?!;:'
SR = 24000


def pedido(p, saida, base): return gera(p['fonemas'], saida)


def gera(f, saida):
    import como_soou, melodia, numpy as np, soundfile as sf
    from kokoro import KPipeline
    frase, lingua = f['frase'], f.get('lingua', 'pt'); V = VOZ[lingua]; voz, vel = f.get('voz', V['voz']), float(f.get('velocidade', 1.0)); pipe = KPipeline(lang_code=V['kokoro']); no = lambda a: os.path.join(saida, a)
    lidas = list(pipe(frase, voice=voz, speed=vel)); sf.write(no('A-texto.wav'), np.concatenate([np.asarray(a) for _, _, a in lidas]), SR)
    leu = ' '.join(ps for _, ps, _ in lidas).strip(); sons, trocou = _os_sons(frase, lingua, leu if V['base'] == 'voz' else None); vocab = getattr(pipe.model, 'vocab', {}) or {}
    sf.write(no('B-fonemas.wav'), _uma_frase_por_vez(KPipeline, pipe, sons, pipe.load_voice(voz), vel, como_soou.faixa(lingua)['pausa_longa_ms'][0] + 60), SR)
    mel = melodia.ajusta(no('B-fonemas.wav'), no('C-melodia.wav'), lingua, frase); esperado = ' '.join(como_se_diz.esperado(frase, lingua))
    return {'fonemas': {'frase': frase, 'voz': voz, 'esperado': esperado, 'kokoro_leu': leu, 'b_mandou': ' '.join(sons), 'base': V['base'], 'simbolos_fora_da_voz': sorted({c for s in sons for c in s if vocab and c not in vocab}),
                        'trocadas': trocou, 'melodia': mel},
            'falas': como_soou.todas([{'arquivo': a, 'texto': frase, 'esperado': esperado, 'lingua': lingua} for a in ('A-texto.wav', 'B-fonemas.wav', 'C-melodia.wav')], saida)}


def _os_sons(frase, lingua, leu):
    """os sons da frase inteira (leu = como a voz a leu; None: o eSpeak da língua), e só as palavras que o dicionário corrige são trocadas: a pontuação grudada fica → (os sons de cada palavra, as trocadas)"""
    corr, pal = como_se_diz.dicionario(lingua), como_se_diz.palavras(frase); sons = (como_se_diz.a_frase(frase, lingua) if leu is None else leu).split(); n = len([1 for s in sons if s.strip(PONTOS)])
    if n != len(pal): raise SystemExit('a fala juntou/separou palavras: %d sons para %d palavras' % (n, len(pal)))
    trocou = {p: para_a_voz(corr[p.lower()]) for p in pal if p.lower() in corr}; S, fila = [], iter(pal)
    for s in sons:
        nu = s.strip(PONTOS)
        if nu: p = next(fila); s = s.replace(nu, trocou[p] if p in trocou else como_se_diz.dialeto(p, nu, lingua))
        S.append(s)
    return _pergunta_longa(S), trocou


def _pergunta_longa(S):
    """na pergunta, a subida mora na última vogal: ela ganha o "longo" (ː), senão a voz a encolhe e não há tom para subir"""
    if not S or not S[-1].endswith('?'): return S
    s = S[-1]; k = max(s.rfind(v) for v in 'aeiouɛɔ')
    return S[:-1] + [s[:k + 1] + 'ː' + s[k + 1:]] if k >= 0 and 'ː' not in s[k:k + 2] else S


def para_a_voz(ipa):
    """os sons do dicionário, no alfabeto da voz: a marca da sílaba forte fica antes da vogal, e não no começo da sílaba"""
    k = ipa.replace('dʒ', 'ʤ').replace('tʃ', 'ʧ')
    for de, para in DITONGOS: k = k.replace(de, para)
    sai, forte = '', ''
    for c in k:
        if c in 'ˈˌ': forte = c; continue
        if forte and c in VOGAIS: sai += forte; forte = ''
        sai += c
    return sai


def _uma_frase_por_vez(KPipeline, pipe, sons, pack, vel, pausa_ms):
    """a voz junta tudo numa fala só, e a pausa do ponto some: cada frase sai sozinha, e entre elas entra a pausa de gente de verdade"""
    import numpy as np
    frases, esta = [], []
    for s in sons:
        esta.append(s)
        if s.endswith(('.', '?', '!')): frases.append(esta); esta = []
    if esta: frases.append(esta)
    pausa = np.zeros(int(SR * pausa_ms / 1000), dtype=np.float32); S = []
    for i, f in enumerate(frases): S += [pausa] * bool(i) + [np.asarray(KPipeline.infer(pipe.model, ' '.join(f).replace('¿', '').replace('¡', ''), pack, vel).audio, dtype=np.float32)]
    return np.concatenate(S)
