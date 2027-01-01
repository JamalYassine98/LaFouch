"""COMO SE DIZ CADA PALAVRA, nas duas línguas: os sons dela, com a sílaba forte marcada. A correção do dono (dicionario_fonemas*.json) vence; o resto vem do eSpeak da língua. E em que
hora cada som aparece numa gravação (alinha). Quem confere, quem estuda e quem fala a partir dos sons perguntam aqui."""
import json, os, re
import lugares

LINGUAS = {'pt': {'dic': 'dicionario_fonemas.json', 'espeak': 'pt-br'}, 'es': {'dic': 'dicionario_fonemas_es.json', 'espeak': 'es-419', 'dialeto': 'py'}}
PONTOS = '.,?!;:¿¡'
_LLY = re.compile(r'll|y(?=[aeiouáéíóú])', re.I); _SOM_Y = re.compile(r'ʝ|jj')        # o eSpeak escreve esse som de dois jeitos: no começo da palavra, e no meio
_ESPEAK = {}


def pedacos(texto): return re.findall(r"[\wÀ-ÿ]+|[.,?!;:¿¡]", texto)         # as palavras e os sinais, na ordem
def palavras(texto): return [p for p in pedacos(texto) if p not in PONTOS]


def dicionario(lingua='pt'):
    """as correções do dono: {palavra: os sons}"""
    try: return {k: v for k, v in json.load(open(os.path.join(lugares.VERDADE, LINGUAS[lingua]['dic']), encoding='utf-8')).items() if not k.startswith('_')}
    except Exception: return {}


def esperado(texto, lingua='pt'):
    """os sons de cada palavra do texto, na ordem"""
    corr = dicionario(lingua); return [corr[p.lower()] if p.lower() in corr else dialeto(p, _espeak(lingua).phonemize([p], strip=True)[0], lingua) for p in palavras(texto)]


def a_frase(texto, lingua):
    """a frase inteira em sons, com a pontuação: a vírgula e o "?" dão a pausa e a melodia"""
    return _espeak(lingua, True).phonemize([texto], strip=True)[0]


def _espeak(lingua, pontos=False):
    """o eSpeak da língua, aberto uma vez (o que vem no pacote da voz, se ele está aqui)"""
    from phonemizer.backend import EspeakBackend
    try:
        import espeakng_loader
        from phonemizer.backend.espeak.wrapper import EspeakWrapper
        EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
    except ImportError: pass
    if (lingua, pontos) not in _ESPEAK: _ESPEAK[lingua, pontos] = EspeakBackend(LINGUAS[lingua]['espeak'], with_stress=True, preserve_punctuation=pontos)
    return _ESPEAK[lingua, pontos]


def dialeto(palavra, ipa, lingua):
    """O ESPANHOL DO PARAGUAI: o "ll" e o "y" são dois sons, e o eSpeak os junta num só. Cada um, na ordem, vira o da letra que o fez; não deu para casar letra e som, fica como estava"""
    if LINGUAS.get(lingua, {}).get('dialeto') != 'py': return ipa
    letras, partes = [m.group(0).lower() for m in _LLY.finditer(palavra)], _SOM_Y.split(ipa)
    return partes[0] + ''.join(('ʎ' if l == 'll' else 'ɟʝ') + p for l, p in zip(letras, partes[1:])) if len(partes) - 1 == len(letras) else ipa


def alinha(y16, texto, lingua):
    """A HORA DE CADA SOM: o ouvido de sons, obrigado a seguir os que a frase TEM → (as palavras, [{palavra, i: a ordem dela, som, ini_s, ms, certeza}])"""
    import dito, sons, torch, torchaudio
    o = sons.ouvidos(); voc = {v: k for k, v in o['v'].items()}; pal = palavras(texto); alvo, de = [], []
    for i, ipa in enumerate(esperado(texto, lingua)):
        for x in dito.sons(ipa)[0]:
            for c in ([x] if x in voc else [c for c in x if c in voc]): alvo.append(voc[c]); de.append((i, c))        # um som que o ouvido não tem inteiro: as letras dele
    with torch.no_grad(): lg = o['m'](o['fe'](y16, sampling_rate=16000, return_tensors='pt').input_values).logits
    al, sc = torchaudio.functional.forced_align(torch.log_softmax(lg, -1), torch.tensor([alvo], dtype=torch.int32), blank=voc.get('<pad>', 0))
    S = torchaudio.functional.merge_tokens(al[0], sc[0].exp()); fim = [s.start for s in S[1:]] + [s.end for s in S[-1:]]        # um som vai até o começo do próximo: o ouvido só marca o pico
    return pal, [{'palavra': pal[i], 'i': i, 'som': som, 'ini_s': round(s.start * 0.02, 2), 'ms': round(20 * (f - s.start)), 'certeza': round(float(s.score), 2)} for s, f, (i, som) in zip(S, fim, de)]
