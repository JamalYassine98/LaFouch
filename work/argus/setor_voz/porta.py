"""SETOR VOZ do Argus (aprovado 30/11 01:22 + dono 03/12 06:10): a porta de qualidade de toda fala dos robôs.
Uma régua só, a mesma no PC do dono e na nuvem. Dois ouvidos (IA) e um veredito por regra fixa:
  1. SONS  (sons.py): Whisper ouve as palavras; o leitor de fonemas (wav2vec2) ouve os sons de cada palavra
     e compara com a pronúncia esperada (português neutro do Brasil / espanhol paraguaio).
  2. RITMO (ritmo.py): pausas, velocidade e o som de 's', comparados com o ESPELHO NATIVO (espelho.json:
     locutores da Rádio Câmara, CC BY), na mesma medida.
Uso:  python porta.py pedido.json pasta_saida
  pedido = {"audios": [{"arquivo": "x.wav", "texto": "Conferido. Selo dado.", "esperado": "kõfeˈɾidu ˈselu ˈdadu", "lingua": "pt"}]}
  (arquivo relativo = relativo à pasta do pedido)
Sai: pasta_saida/resultado.json  ·  selo = todas as falas passaram em tudo."""
import os, sys, json, re, unicodedata, difflib, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
if os.name == 'nt' and not os.environ.get('HF_HOME') and os.path.isdir('D:\\huggingface'):
    os.environ['HF_HOME'] = 'D:\\huggingface'   # os modelos já baixados no PC do dono
ESP = json.load(open(os.path.join(AQUI, 'espelho.json'), encoding='utf-8'))
# um espelho por LÍNGUA (dono 03/12 19:15: "ajustar a régua para os tempos, fonemas e sotaque"): o português = locutor nativo (Rádio Câmara);
# o espanhol latino = as 187 falas da Mochi ES aprovadas pelo dono (espelho_fala.py, com a MELODIA de pergunta e de afirmação)
ESPELHOS = {'pt': ESP}
if os.path.exists(os.path.join(AQUI, 'espelho_es.json')): ESPELHOS['es'] = json.load(open(os.path.join(AQUI, 'espelho_es.json'), encoding='utf-8'))
def faixa(lingua='pt'):
    """A FAIXA: o que a fala de referência faz (10%–90% do espelho), com folga onde a régua ainda é jovem."""
    E = ESPELHOS.get(lingua, ESP)
    return {'silabas_por_s': (E['silabas_por_s'][0], E['silabas_por_s'][2] + 0.1),
            'pausa_longa_ms': (E['pausa_longa_ms'][0] - 30, E['pausa_longa_ms'][2] + 40),
            'pausa_curta_ms': (E['pausa_curta_ms'][0], E['pausa_curta_ms'][2]),
            's_ms_max': E['s_ms'][2] + 30,          # nenhum 's' esticado (o defeito de 03/12: 's' final com 200 ms)
            'pergunta': E.get('pergunta')}
FAIXA = faixa('pt')
NATURAL_MIN = 4.0   # SOA HUMANO? (UTMOS, natural.py) — o dono 03/12 21:32: "o UTMOS tá certo, chiado não conta, tem que ser gravação
                    # limpa mesmo". Calibrado pelo ouvido dele: es-6 (a evolução) 4,04 · es-5 3,94 · es-8 (robótico) 3,85.
NOTA_SOM = 0.75      # por palavra (a mesma da régua de 30/11)
NOTA_TEXTO = 0.80    # letras ouvidas × texto pedido


def _norm(t):
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return [w for w in re.findall(r"[a-z0-9]+", t)]


def texto_ok(pedido, ouvido):
    """Letra por letra (o Whisper junta palavras, 'seludado', e escreve números com algarismos, '12'): os algarismos
    ouvidos saem da conta, e a nota é a parecença das letras."""
    a = ''.join(_norm(pedido)); b = ''.join(w for w in _norm(ouvido) if not w.isdigit())
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def marcas(rel):
    """As marcas do sotaque brasileiro neutro que a régua de 03/12 mostrou (A0 aprovado × v2 recusado):
    o 'u'/'i' átono do fim da palavra não some ('conferidU'), 'é' aberto não fecha ('tÉlas'), 'r' leve fica leve ('feRido')."""
    out = []
    for w in rel:
        e, o = w['esperado'].split(), w['ouvido'].split()
        if not o: continue
        if e and e[-1] in ('u', 'i') and o[-1] not in ('u', 'i', 'ʊ', 'ɪ'): out.append('"%s": o "%s" do fim sumiu' % (w['palavra'], e[-1]))
        if 'ɛ' in e and 'ɛ' not in o: out.append('"%s": o "é" aberto fechou' % w['palavra'])
        if 'ɾ' in e and 'ɾ' not in o and 'r' in o: out.append('"%s": o "r" leve ficou forte' % w['palavra'])
    return out


def confere(item, base):
    import librosa, sons, ritmo
    arq = item['arquivo'] if os.path.isabs(item['arquivo']) else os.path.join(base, item['arquivo'])
    r = {'arquivo': os.path.basename(arq), 'problemas': []}
    # 1. sons
    palavras, rel = sons.medir(arq, item['esperado'], item.get('lingua', 'pt'), item.get('texto'))
    r['palavras'] = palavras; r['sons'] = rel
    r['nota_texto'] = round(texto_ok(item.get('texto', ''), palavras), 2) if item.get('texto') else None
    if r['nota_texto'] is not None and r['nota_texto'] < NOTA_TEXTO: r['problemas'].append('palavras: ouviu "%s"' % palavras)
    if item.get('lingua', 'pt') == 'pt': r['problemas'] += marcas(rel)   # as marcas do sotaque brasileiro só valem no português
    F = faixa(item.get('lingua', 'pt'))
    for w in rel:
        if w['nota'] < NOTA_SOM: r['problemas'].append('som de "%s": esperado [%s], ouvido [%s]' % (w['palavra'], w['esperado'], w['ouvido']))
    # 2. ritmo (mesma medida do espelho)
    y, _ = librosa.load(arq, sr=ritmo.SR); d = ritmo.medir(y)
    longas = [p for p in d['pausas'] if p >= 250]; curtas = [p for p in d['pausas'] if p < 250]
    r['ritmo'] = {'silabas_por_s': round(d['sil_s'], 2), 'pausas_ms': d['pausas'], 's_ms': d['s_ms'], 's_centro_hz': round(d['s_centro'])}
    lo, hi = F['silabas_por_s']
    if not lo <= d['sil_s'] <= hi: r['problemas'].append('velocidade %.2f sílabas/s (nativo %.2f–%.2f)' % (d['sil_s'], lo, hi))
    lo, hi = F['pausa_longa_ms']
    for p in longas:
        if p > hi: r['problemas'].append('pausa de %d ms (nativo até %d)' % (p, hi))
    n_pontos = len(re.findall(r'[.!?…]\s+\S', item.get('texto', '')))
    if n_pontos and len(longas) < n_pontos: r['problemas'].append('sem pausa no fim de frase (%d de %d)' % (len(longas), n_pontos))
    for s in d['s_ms']:
        if s > F['s_ms_max']: r['problemas'].append('"s" esticado: %d ms (nativo até %d)' % (s, F['s_ms_max']))
    # 3. MELODIA (dono 03/12 19:15): a pergunta sobe na última sílaba forte, como na fala de referência
    import espelho_fala
    m = espelho_fala.melodia(y); r['melodia'] = m
    if F.get('pergunta') and item.get('texto', '').strip().endswith('?'):
        P = F['pergunta']
        if not m: r['problemas'].append('melodia: não deu para medir o tom')
        else:
            if m['sobe_st'] < P['sobe_st'][0]: r['problemas'].append('melodia de afirmação: a pergunta sobe %.1f semitons (referência %.1f–%.1f)' % (m['sobe_st'], P['sobe_st'][0], P['sobe_st'][2]))
            if m['cai_st'] > P['cai_st'][2]: r['problemas'].append('fim de afirmação: a pergunta cai %.1f semitons no fim (referência até %.1f)' % (m['cai_st'], P['cai_st'][2]))
    # 4. NATURALIDADE (UTMOS): gravação limpa e voz natural — abaixo do mínimo = soa robótico ou sujo
    try:
        import natural
        r['natural'] = natural.nota(arq)
        if r['natural'] < NATURAL_MIN: r['problemas'].append('soa robótico/sujo: naturalidade %.2f (mínimo %.2f)' % (r['natural'], NATURAL_MIN))
    except Exception as e: r['problemas'].append('naturalidade não medida: %s' % type(e).__name__)
    r['ok'] = not r['problemas']
    return r


def roda(pedido, saida):
    p = json.load(open(pedido, encoding='utf-8-sig')); base = os.path.dirname(os.path.abspath(pedido))
    if p.get('natural'):   # soa humano? a nota de naturalidade (UTMOS) — dono 03/12 21:30 (natural.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import natural; return natural.roda(p, saida, base)
    if p.get('espelho'):   # o espelho (régua) das pessoas que ficaram na separação do sotaque (espelho_fala.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import espelho_fala; return espelho_fala.roda(p, saida, base)
    if p.get('sotaque'):   # separar o Paraguai do rio da Prata pelo "sh" do ll/y (dono 03/12 20:34; sotaque.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sotaque; return sotaque.roda(p, saida, base)
    if p.get('prosodia'):  # tempos e desenho do tom pela fala aprovada da mesma frase (dono 03/12 20:09; prosodia.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import prosodia; return prosodia.roda(p, saida, base)
    if p.get('estudo'):    # estudo de uma frase inteira (dono 03/12 19:59): o perfil palavra por palavra e som por som (estudo.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import estudo; return estudo.roda(p, saida, base)
    if p.get('troca'):     # troca de timbre (dono 03/12 17:57): a fala do Brasil com o timbre do Guardião (troca.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import troca; return troca.roda(p, saida, base)
    if p.get('desenho'):   # voz nova por descrição (dono 03/12 16:42): Qwen3-TTS VoiceDesign, no venv dele (desenho.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import desenho; return desenho.roda(p, saida, base)
    if p.get('fonemas'):   # teste dos FONEMAS (dono 03/12 15:43): gera a frase dos dois jeitos e mede (fonemas.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fonemas; return fonemas.roda(p, saida)
    os.makedirs(saida, exist_ok=True); t = time.time()
    res = {'setor': 'voz', 'faixa': FAIXA, 'espelho': ESP['fonte'], 'falas': []}
    for it in p['audios']:
        try: res['falas'].append(confere(it, base))
        except Exception as e: res['falas'].append({'arquivo': it.get('arquivo'), 'ok': False, 'problemas': ['não ouviu: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = bool(res['falas']) and all(f['ok'] for f in res['falas'])
    res['estado'] = 'SELO DADO' if res['selo'] else 'SEM SELO'
    res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res


if __name__ == '__main__':
    r = roda(sys.argv[1], sys.argv[2])
    for f in r['falas']: print(('OK  ' if f['ok'] else 'FALHA ') + str(f['arquivo']), *['\n   - ' + x for x in f['problemas']])
    print(r['estado'])
