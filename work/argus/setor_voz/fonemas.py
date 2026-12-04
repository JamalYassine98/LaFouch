"""FONEMAS (dono 03/12 15:41–15:43): a voz fala a partir dos SONS do português do Brasil, não do texto. "Você" é vo-SÊ (/voˈse/):
cada palavra tem os seus fonemas e a sílaba forte já estudados. Este passo, para UMA frase de teste:
  1. o DICIONÁRIO diz como cada palavra soa: o eSpeak NG no português do Brasil (pt-br, a referência aberta de fonemas) + as
     correções do dono em dicionario_fonemas.json (a correção dele sempre vence);
  2. gera a frase do jeito de hoje (a voz lê o texto sozinha) e do jeito novo (a voz recebe os fonemas do dicionário) — Kokoro,
     a mesma voz;
  3. a RÉGUA (porta.confere: Whisper + wav2vec2 fonético) ouve cada uma e diz, palavra por palavra, esperado × ouvido.
Roda no python das vozes do PC (plantão, pedido de voz com "fonemas"). Pedido: {"setor": "voz", "id": "...",
"fonemas": {"frase": "Você pode conferir o caixa agora?", "voz": "pm_santa", "velocidade": 1.0}}."""
import os, json, re, time
AQUI = os.path.dirname(os.path.abspath(__file__))
DIC = os.path.join(AQUI, 'dicionario_fonemas.json')          # português do Brasil
LINGUAS = {   # cada língua: o dicionário dela, a língua da voz (Kokoro) e a do eSpeak (a régua)  — espanhol: dono 03/12 19:11
    'pt': {'dic': DIC, 'kokoro': 'p', 'espeak': 'pt-br', 'voz': 'pm_santa', 'base': 'voz'},
    # base = de onde vêm os fonemas da frase inteira: 'voz' = a leitura da própria voz (o Kokoro já lê pt-br); 'espeak' = o eSpeak da
    # língua certa (o Kokoro lê o espanhol da Espanha — "esfuerθo"; o latino é es-419, dono 03/12 19:15). O dicionário vence nos dois.
    'es': {'dic': os.path.join(AQUI, 'dicionario_fonemas_es.json'), 'kokoro': 'e', 'espeak': 'es-419', 'voz': 'em_santa', 'base': 'espeak', 'dialeto': 'py'},
}

def regua():
    """a porta da VOZ (porta.py desta pasta), carregada pelo caminho: há outras porta.py no Argus (setor_app, setor_site, setor_gesto)
    e, conforme quem chamou, "import porta" achava a errada (escolhe 03/12 21:4x: 'porta' sem faixa)"""
    import importlib.util, sys
    if 'porta_voz' not in sys.modules:
        m = sys.modules.get('__main__')
        if m is not None and getattr(m, '__file__', '') and os.path.abspath(m.__file__) == os.path.join(AQUI, 'porta.py'): sys.modules['porta_voz'] = m
        else:
            sp = importlib.util.spec_from_file_location('porta_voz', os.path.join(AQUI, 'porta.py')); mod = importlib.util.module_from_spec(sp)
            sys.modules['porta_voz'] = mod; sp.loader.exec_module(mod)
    return sys.modules['porta_voz']


def dicionario(lingua='pt'):
    try: return {k: v for k, v in json.load(open(LINGUAS[lingua]['dic'], encoding='utf-8')).items() if not k.startswith('_')}
    except Exception: return {}

def palavras(frase): return re.findall(r"[\wÀ-ÿ]+|[.,?!;:¿¡]", frase)

# O alfabeto da voz (Kokoro/misaki) não é o IPA puro: ditongos viram uma letra só (aj → I), dʒ/tʃ viram ʤ/ʧ e a marca
# da sílaba forte fica ANTES DA VOGAL forte (kˈIʃæ), não no começo da sílaba. Uma função só traduz o dicionário.
DITONGOS = (('aj', 'I'), ('aw', 'W'), ('ej', 'A'), ('ow', 'O'), ('oj', 'Y'))
VOGAIS = set('aeiouɐɛɔəæɪʊIWAOYãẽĩõũ')

_ESP = {}
def _espeak():
    """o eSpeak NG que vem no pacote espeakng_loader (o mesmo que a voz usa por dentro): ligado aqui, num lugar só, para o estudo e a
    régua também acharem o eSpeak sem a voz carregada"""
    try:
        import espeakng_loader
        from phonemizer.backend.espeak.wrapper import EspeakWrapper
        EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
    except ImportError: pass
# O ESPANHOL DO PARAGUAI (dono 03/12 19:35): sem yeísmo — o "ll" é [ʎ] e o "y" (antes de vogal) é [ɟʝ]; o eSpeak latino junta os dois em [ʝ].
# Uma regra só, pela ESCRITA da palavra: cada [ʝ] do eSpeak, na ordem, vira o som da letra que o fez. O voseo já vem do texto.
_LLY = re.compile(r'll|y(?=[aeiouáéíóú])', re.I)
_SOM_Y = re.compile(r'ʝ|jj')
def dialeto(palavra, ipa, lingua):
    if LINGUAS.get(lingua, {}).get('dialeto') != 'py': return ipa
    fontes = [m.group(0).lower() for m in _LLY.finditer(palavra)]
    partes = _SOM_Y.split(ipa)   # o eSpeak escreve esse som como [ʝ] no começo e [jj] no meio ("kajjˈo")
    if len(partes) - 1 != len(fontes): return ipa   # não deu para casar letra e som: fica como o eSpeak disse
    return partes[0] + ''.join(('ʎ' if f == 'll' else 'ɟʝ') + p for f, p in zip(fontes, partes[1:]))
def fonemas_ipa(p, corr, lingua='pt'):
    """o esperado da régua (IPA): a correção do dicionário, senão o eSpeak NG da língua"""
    if p.lower() in corr: return corr[p.lower()]
    from phonemizer.backend import EspeakBackend
    _espeak()
    if lingua not in _ESP: _ESP[lingua] = EspeakBackend(LINGUAS[lingua]['espeak'], with_stress=True, preserve_punctuation=False)
    return dialeto(p, _ESP[lingua].phonemize([p], strip=True)[0], lingua)

def para_kokoro(ipa):
    k = ipa.replace('dʒ', 'ʤ').replace('tʃ', 'ʧ')
    for de, para in DITONGOS: k = k.replace(de, para)
    sai, forte = '', ''
    for c in k:
        if c in 'ˈˌ': forte = c; continue
        if forte and c in VOGAIS: sai += forte; forte = ''
        sai += c
    return sai

def roda(pedido, saida):
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    porta = regua()
    f = pedido['fonemas']; frase = f['frase']; lingua = f.get('lingua', 'pt'); L = LINGUAS[lingua]
    voz = f.get('voz', L['voz']); vel = float(f.get('velocidade', 1.0))
    os.makedirs(saida, exist_ok=True); t = time.time(); corr = dicionario(lingua)
    pal = [p for p in palavras(frase) if p not in '.,?!;:¿¡']
    pipe = KPipeline(lang_code=L['kokoro'])
    # A · hoje: a voz lê o texto sozinha
    ps_a, au = [], []
    for _, ps, a in pipe(frase, voice=voz, speed=vel): ps_a.append(ps); au.append(np.asarray(a))
    sf.write(os.path.join(saida, 'A-texto.wav'), np.concatenate(au), 24000)
    # B · A + fonemas travados: parte da MESMA leitura da voz e só troca as palavras que o dicionário corrige
    leu = ' '.join(ps_a).strip()
    if L['base'] == 'espeak':   # a frase inteira no eSpeak da língua (com a pontuação: a vírgula e o "?" dão a pausa e a melodia)
        from phonemizer.backend import EspeakBackend
        _espeak()
        fala = EspeakBackend(L['espeak'], with_stress=True, preserve_punctuation=True).phonemize([frase], strip=True)[0]
    else: fala = leu
    PONT = '¿¡.,?!;:'
    toks = fala.split()
    nuas = [tk.strip(PONT) for tk in toks]
    if len([t for t in nuas if t]) != len(pal): raise SystemExit('a fala juntou/separou palavras: %d sons para %d palavras' % (len([t for t in nuas if t]), len(pal)))
    trocou = {p: para_kokoro(corr[p.lower()]) for p in pal if p.lower() in corr}
    b_toks, i = [], 0
    for tk in toks:   # troca só o miolo da palavra; a pontuação grudada fica
        nu = tk.strip(PONT)
        if not nu: b_toks.append(tk); continue
        p = pal[i]; i += 1
        b_toks.append(tk.replace(nu, trocou[p]) if p in trocou else tk.replace(nu, dialeto(p, nu, lingua)))
    fim = ''
    # A ÚLTIMA VOGAL DA PERGUNTA (estudo da Mochi, 03/12 20:10): na pergunta, a subida mora na última vogal ("esfuerz-O" sobe até +9),
    # e ela é longa e com voz. Sozinha, a voz encolhe e tira a voz dessa vogal (sem voz não há tom para subir). Uma regra: na frase que
    # termina em "?", a última vogal ganha o "longo" (ː).
    if f.get('ultima_longa', True) and b_toks and b_toks[-1].endswith('?'):
        tk = b_toks[-1]; k = max(tk.rfind(v) for v in 'aeiouɛɔ')
        if k >= 0 and 'ː' not in tk[k:k + 2]: b_toks[-1] = tk[:k + 1] + 'ː' + tk[k + 1:]
    vocab = getattr(pipe.model, 'vocab', {}) or {}
    fora = sorted({c for tk in b_toks for c in tk if vocab and c not in vocab})
    pack = pipe.load_voice(voz)
    # uma FRASE por vez (a voz junta tudo numa fala só e some a pausa do ponto): cada frase sai sozinha e entre elas entra a pausa
    # de fim de frase do espelho da língua (o começo da faixa nativa, porta.faixa)
    frases, cur = [], []
    for tk in b_toks:
        cur.append(tk)
        if tk.endswith(('.', '?', '!')): frases.append(cur); cur = []
    if cur: frases.append(cur)
    pausa = np.zeros(int(24000 * (porta.faixa(lingua)['pausa_longa_ms'][0] + 60) / 1000), dtype=np.float32)
    au = []
    for i, fr in enumerate(frases):
        if i: au.append(pausa)
        au.append(np.asarray(KPipeline.infer(pipe.model, ' '.join(fr).replace('¿', '').replace('¡', ''), pack, vel).audio, dtype=np.float32))
    sf.write(os.path.join(saida, 'B-fonemas.wav'), np.concatenate(au), 24000)
    if f.get('so_gerar'): return {'b': os.path.join(saida, 'B-fonemas.wav'), 'mandou': ' '.join(b_toks)}   # a ESCOLHA mede depois (escolhe.py)
    # C · B + MELODIA (dono 03/12 19:21): a pergunta sobe e não despenca no fim, como no espelho da língua (melodia.py)
    import melodia
    mel = melodia.ajusta(os.path.join(saida, 'B-fonemas.wav'), os.path.join(saida, 'C-melodia.wav'), lingua, frase)
    esperado = ' '.join(fonemas_ipa(p, corr, lingua) for p in pal)
    res = {'setor': 'voz', 'fonemas': {'frase': frase, 'voz': voz, 'esperado': esperado, 'kokoro_leu': leu, 'b_mandou': ' '.join(b_toks) + fim, 'base': L['base'], 'simbolos_fora_da_voz': fora,
           'trocadas': trocou, 'melodia': mel}, 'falas': []}
    for arq in ('A-texto.wav', 'B-fonemas.wav', 'C-melodia.wav'):
        try: res['falas'].append(porta.confere({'arquivo': arq, 'texto': frase, 'esperado': esperado, 'lingua': lingua}, saida))
        except Exception as e: res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não ouviu: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
