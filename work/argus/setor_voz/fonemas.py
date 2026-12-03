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
DIC = os.path.join(AQUI, 'dicionario_fonemas.json')

def dicionario():
    try: return json.load(open(DIC, encoding='utf-8'))
    except Exception: return {}

def palavras(frase): return re.findall(r"[\wÀ-ÿ]+|[.,?!;:]", frase)

def fonemas_da_palavra(p, corr):
    """os fonemas de uma palavra: a correção do dono, senão o eSpeak NG pt-br (com a marca ˈ da sílaba forte)"""
    if p.lower() in corr: return corr[p.lower()]
    from phonemizer.backend import EspeakBackend
    global _ESP
    try: _ESP
    except NameError: _ESP = EspeakBackend('pt-br', with_stress=True, preserve_punctuation=False)
    return _ESP.phonemize([p], strip=True)[0]

def roda(pedido, saida):
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    import porta
    f = pedido['fonemas']; frase = f['frase']; voz = f.get('voz', 'pm_santa'); vel = float(f.get('velocidade', 1.0))
    os.makedirs(saida, exist_ok=True); t = time.time(); corr = dicionario()
    pal = [p for p in palavras(frase) if p not in '.,?!;:']
    esperado = ' '.join(fonemas_da_palavra(p, corr) for p in pal)
    pipe = KPipeline(lang_code='p')   # português do Brasil (o mesmo G2P eSpeak pt-br por dentro)
    # A · hoje: a voz lê o texto e adivinha os sons
    ps_a, au = [], []
    for _, ps, a in pipe(frase, voice=voz, speed=vel): ps_a.append(ps); au.append(np.asarray(a))
    sf.write(os.path.join(saida, 'A-texto.wav'), np.concatenate(au), 24000)
    # B · novo: a voz recebe os fonemas do dicionário (com a pontuação da frase, para a entonação)
    fim = frase.strip()[-1] if frase.strip()[-1] in '.?!' else '.'
    pack = pipe.load_voice(voz); au = []
    for r in KPipeline.infer(pipe.model, esperado + fim, pack, vel): au.append(np.asarray(r.audio))
    sf.write(os.path.join(saida, 'B-fonemas.wav'), np.concatenate(au), 24000)
    res = {'setor': 'voz', 'fonemas': {'frase': frase, 'voz': voz, 'esperado': esperado, 'kokoro_leu': ' '.join(ps_a),
           'correcoes_do_dono': {p: corr[p.lower()] for p in pal if p.lower() in corr}}, 'falas': []}
    for arq in ('A-texto.wav', 'B-fonemas.wav'):
        try: res['falas'].append(porta.confere({'arquivo': arq, 'texto': frase, 'esperado': esperado, 'lingua': 'pt'}, saida))
        except Exception as e: res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não ouviu: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
