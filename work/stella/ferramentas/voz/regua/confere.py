"""A RÉGUA INTEIRA da voz (era o miolo da porta.py até 03/12 22:3x): sons, ritmo, melodia, acabamento, semelhança, naturalidade.
Só mede. As constantes e os espelhos ficam aqui; os arquivos de verdade em verdade/ (lugares.py)."""
import os, sys, json, re, unicodedata, difflib, time
import sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares
AQUI = lugares.VERDADE   # os espelhos e as vozes aprovadas moram na verdade/
ESP = json.load(open(os.path.join(AQUI, 'espelho.json'), encoding='utf-8'))
# um espelho por LÍNGUA (dono 03/12 19:15: "ajustar a régua para os tempos, fonemas e sotaque"): o português = locutor nativo (Rádio Câmara);
# o espanhol latino = as 187 falas da Mochi ES aprovadas pelo dono (espelho_fala.py, com a MELODIA de pergunta e de afirmação)
ESPELHOS = {'pt': ESP}
# o espanhol = os HOMENS PARAGUAIOS (dono 03/12 21:06–21:33: "a régua baseada nos paraguaios"); a Mochi ES sai da régua
for _f in ('espelho_es_py.json', 'espelho_es.json'):
    if os.path.exists(os.path.join(AQUI, _f)): ESPELHOS['es'] = json.load(open(os.path.join(AQUI, _f), encoding='utf-8')); break
# O ACABAMENTO e a VOZ (dono 03/12 21:33): o perfil de qualidade (o mesmo jeito da Mochi, docs/MOCHI-VOZ.md §3)
ACAB = {'silencio_comeco_ms': (0, 60), 'silencio_fim_ms': (30, 250), 'pico': (0.30, 0.60), 'lufs': (-20.5, -17.5)}
# as vozes: cada .wav de verdade/vozes/ (o Argus = o Guardião, dono 03/12 16:57; paraguaio-b0be = um paraguaio REAL do Common Voice (CC0),
# o teste do dono 03/12 23:15: o robótico é da geração ou do timbre desenhado?)
# CADA ROBÔ TEM A SUA VOZ (dono 07/12: "aprovado" — a voz mora na identidade do robô, casa.robo_voz; a régua é da Stella e só lê):
# as vozes de referência ficam em verdade/vozes; a de cada robô (e a origem dela) na pasta voz/ dele
VOZES = {f[:-4]: os.path.join(AQUI, 'vozes', f) for f in sorted(os.listdir(os.path.join(AQUI, 'vozes'))) if f.endswith('.wav')}
import casa
for _r in casa.robos():
    if os.path.isdir(casa.robo_voz(_r)): VOZES.update({f[:-4]: casa.robo_voz(_r, f) for f in sorted(os.listdir(casa.robo_voz(_r))) if f.endswith('.wav')})
SEMELHANCA_MIN = 0.85                                                # por frase, como a Mochi (resemblyzer)
_ENC = {}
def semelhanca(arq, voz):
    """o quanto a fala é da MESMA voz aprovada: o codificador de voz do próprio Chatterbox (o mesmo do Resemblyzer, já no PC — o
    pacote resemblyzer não instala no Windows): 0 = outra pessoa, 1 = a mesma"""
    import numpy as np, librosa
    if 'e' not in _ENC:
        from chatterbox.models.voice_encoder import VoiceEncoder
        from huggingface_hub import hf_hub_download
        from safetensors.torch import load_file
        e = VoiceEncoder(); e.load_state_dict(load_file(hf_hub_download('ResembleAI/chatterbox', 've.safetensors'))); _ENC['e'] = e.eval()
    e = _ENC['e']; sr = e.hp.sample_rate
    a = e.embeds_from_wavs([librosa.load(arq, sr=sr)[0]], sr, as_spk=True); b = e.embeds_from_wavs([librosa.load(VOZES[voz], sr=sr)[0]], sr, as_spk=True)
    return round(float(e.voice_similarity(a, b)), 3)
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
NATURAL_PEDACO_MIN = None   # o PIOR PEDAÇO (natural.pedacos, dono 03/12 22:03): sai das vozes humanas limpas (pedido natural-pedacos-1);
                            # enquanto None, a régua só MOSTRA o pior pedaço e não reprova por ele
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


def esperado_do_texto(texto, lingua):
    """os sons que o texto pede no sotaque NEUTRO da língua, pelo mesmo caminho da geração (fonemas.py: dicionário + eSpeak)."""
    import fonemas; corr = fonemas.dicionario(lingua)
    return ' '.join(fonemas.fonemas_ipa(w, corr, lingua) for w in fonemas.palavras(texto) if w not in '.,?!;:¿¡')


def confere(item, base):
    import librosa, sons, ritmo
    import numpy as np
    arq = item['arquivo'] if os.path.isabs(item['arquivo']) else os.path.join(base, item['arquivo'])
    r = {'arquivo': os.path.basename(arq), 'problemas': []}
    # 1. sons — o "esperado" sai do texto pelo mesmo caminho da geração (fonemas.py: dicionário + eSpeak), quando o pedido não traz
    if item.get('esperado') is None:   # só quando o pedido não traz (vazio = o pedido quis assim)
        item['esperado'] = esperado_do_texto(item['texto'], item.get('lingua', 'pt'))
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
    # 5. ACABAMENTO: as pontas sem silêncio sobrando, o volume e o pico (sem estouro)
    try:
        import estudo
        s_ = estudo.curvas(arq)[0]
        fala = np.where(np.abs(y) > 0.02 * np.max(np.abs(y)))[0]
        ac = {'silencio_comeco_ms': round(1000 * fala[0] / ritmo.SR), 'silencio_fim_ms': round(1000 * (len(y) - fala[-1]) / ritmo.SR)}
        L_, pico = estudo.lufs(s_); ac['lufs'], ac['pico'] = L_, pico; r['acabamento'] = ac
        for k, (lo, hi) in ACAB.items():
            if not lo <= ac[k] <= hi: r['problemas'].append('acabamento: %s %s (perfil %s–%s)' % (k.replace('_', ' '), ac[k], lo, hi))
    except Exception as e: r['problemas'].append('acabamento não medido: %s' % type(e).__name__)
    # 6. É A VOZ CERTA? (semelhança com a voz aprovada do robô)
    if item.get('voz') in VOZES:
        try:
            r['semelhanca'] = semelhanca(arq, item['voz'])
            if r['semelhanca'] < SEMELHANCA_MIN: r['problemas'].append('voz diferente: semelhança %.2f com a voz aprovada (mínimo %.2f)' % (r['semelhanca'], SEMELHANCA_MIN))
        except Exception as e: r['problemas'].append('semelhança não medida: %s' % type(e).__name__)
    # 7. O TEMPO DE CADA SOM (quando há uma fala aprovada da MESMA frase): o alinhamento exato dos dois (estudo.alinha)
    if item.get('referencia'):
        try:
            import estudo
            ref = item['referencia'] if os.path.isabs(item['referencia']) else os.path.join(base, item['referencia'])
            _, sa = estudo.alinha(librosa.load(arq, sr=16000)[0], item.get('texto', ''), item.get('lingua', 'pt'))
            _, sr_ = estudo.alinha(librosa.load(ref, sr=16000)[0], item.get('texto', ''), item.get('lingua', 'pt'))
            ta = sum(x['ms'] for x in sa[:-1]) or 1; tr = sum(x['ms'] for x in sr_[:-1]) or 1; fora = []
            for x, z in zip(sa[:-1], sr_[:-1]):
                alvo = z['ms'] * ta / tr
                if abs(x['ms'] - alvo) > 40 and not 0.5 <= x['ms'] / max(alvo, 1) <= 2: fora.append('%s de "%s" %d ms (referência %d)' % (x['som'], x['palavra'], x['ms'], alvo))
            r['tempos_fora'] = fora
            for f_ in fora: r['problemas'].append('tempo: ' + f_)
        except Exception as e: r['problemas'].append('tempo de cada som não medido: %s' % type(e).__name__)
    # 4. NATURALIDADE (UTMOS): gravação limpa e voz natural — abaixo do mínimo = soa robótico ou sujo
    try:
        import natural
        r['natural'] = natural.nota(arq)
        if r['natural'] < NATURAL_MIN: r['problemas'].append('soa robótico/sujo: naturalidade %.2f (mínimo %.2f)' % (r['natural'], NATURAL_MIN))
        pc = natural.pedacos(arq); pior = min(pc, key=lambda x: x['nota']); r['pior_pedaco'] = pior
        if NATURAL_PEDACO_MIN is not None and pior['nota'] < NATURAL_PEDACO_MIN:
            r['problemas'].append('soa robótico num pedaço: %.2f de %.1f a %.1f s (mínimo %.2f)' % (pior['nota'], pior['de'], pior['ate'], NATURAL_PEDACO_MIN))
    except Exception as e: r['problemas'].append('naturalidade não medida: %s' % type(e).__name__)
    # 6. CADA PALAVRA DENTRO DO HUMANO (dono 03/12 22:46–23:00): os números do robótico (medidas.py) palavra por palavra, contra os
    # limites dos paraguaios (verdade/limites_humanos_<lingua>.json), escolhidos pelo banco de erros (o que o ouvido do dono reprovou)
    nm = 'limites_humanos_%s.json' % item.get('lingua', 'pt')
    lim = os.path.join(lugares.BANCO_PC, nm) if os.path.exists(os.path.join(lugares.BANCO_PC, nm)) else os.path.join(lugares.VERDADE, nm)   # o que o dono ensinou vence
    if os.path.exists(lim) and item.get('texto'):
        try:
            import medidas; LH = json.load(open(lim, encoding='utf-8'))
            m = medidas.mede(arq, item['texto'], item.get('lingua', 'pt')); r['palavras_medidas'] = m['palavras']
            for w in m['palavras']:
                for k, v in LH.items():   # todo número que o banco de erros aprovou (aprende.py), com o seu corte
                    x = w.get(k)
                    if isinstance(v, list) and isinstance(x, (int, float)) and not v[0] <= x <= v[1]:
                        r['problemas'].append('robótico em "%s": %s %.2f %s do humano (%.2f a %.2f)' % (w['palavra'], k, x, 'acima' if x > v[1] else 'abaixo', v[0], v[1]))
        except Exception as e: r['problemas'].append('medidas por palavra não feitas: %s: %s' % (type(e).__name__, str(e)[:100]))
    # 7. O OUVIDO APRENDIDO (ouvido.py, dono 04/12 00:29): o padrão que o dono ensinou pelo banco de erros (só depois de acordar)
    if item.get('texto'):
        try:
            import ouvido
            for w, p in ouvido.julga(arq, item['texto'], item.get('lingua', 'pt')): r['problemas'].append('robótico em "%s": o ouvido aprendido com o dono (%.2f)' % (w, p))
        except Exception as e: r['problemas'].append('ouvido aprendido não ouviu: %s' % type(e).__name__)
    r['ok'] = not r['problemas']
    return r


# A MESMA RÉGUA, A OUTRA PERGUNTA — ENTENDER GENTE (dono 11/12: "já existe uma régua que separa de certa forma os sotaques… podemos
# reutilizar essa mesma régua para ele justamente entender o que escuta, e nisso seriam: idioma, sotaque, entonação, sentimento";
# "a ideia é aprimorarmos nossa ferramenta atual. E dali fazemos os estudos para a ferramenta aprender"). confere() pergunta "esta voz
# gerada está boa?"; entende() pergunta, às MESMAS peças, "o que esta pessoa disse, e como?". Não há peça, modelo nem pasta nova.
# O que já se aprendeu sai julgado, com "dúvida" quando não há certeza; o que ainda não se aprendeu sai só MEDIDO e escrito
# "ainda não aprendeu" — nunca um chute. Quem ensina cada julgamento é a escola (work/esbocos/voz-qualidade/fichas), com o ouvido do dono.
# O ALVO NEUTRO NÃO É TOCADO: aqui só se LÊ a verdade/ (o neutro serve de comparação); ouvir gente nunca escreve nela.
# O áudio de uma pessoa não se guarda (dono 07/12: "sem gravações"): quem o recebe apaga depois de ouvido — a régua só mede.
DUVIDA_LINGUA = 1.0   # a folga entre as duas línguas abaixo da qual a resposta é "dúvida" (estudo-ouvido-livro-1, 11/12, 600 pessoas:
                      # com 1,0 acerta 99,5% do que responde e fica em dúvida em 2,8% das frases)
NAO_APRENDEU = 'ainda não aprendeu'


def entende(item, base):
    """item = {"arquivo": "x.wav", "entender": true} → {'entendeu': {lingua, lingua_certeza, lingua_folga, texto, sotaque, entonacao, sentimento}}."""
    import librosa, sons, ritmo, espelho_fala
    arq = item['arquivo'] if os.path.isabs(item['arquivo']) else os.path.join(base, item['arquivo'])
    r = {'arquivo': os.path.basename(arq), 'problemas': []}; e = r['entendeu'] = {}
    y, _ = librosa.load(arq, sr=ritmo.SR)
    # 1. IDIOMA — pelo que SOOU, sem ninguém dizer (a mesma conta que confere a língua da fala gerada)
    lg, folga = sons.lingua_da_fala(y)
    e['lingua'] = lg; e['lingua_folga'] = round(folga, 1); e['lingua_certeza'] = 'certa' if folga >= DUVIDA_LINGUA else 'dúvida'
    # 2. AS PALAVRAS — o ouvir completo da régua (palavras, a hora de cada uma e os sons), na língua que soou
    ouvido = sons.ouvir(arq, lg); texto = ouvido[1]; e['texto'] = texto
    if not _norm(texto): r['problemas'].append('não ouviu palavras')
    # 3. SOTAQUE — o mesmo saber, usado ao contrário: o que o texto pede no NEUTRO × o que a pessoa disse. Saem as MARCAS medidas
    # (português: as do brasileiro neutro, marcas(); espanhol: o "sh" do rio da Prata no "ll"/"y", verdade/sotaque.py). Dizer QUAL
    # sotaque é ainda não se aprendeu (matéria A da escola).
    st = e['sotaque'] = {'qual': NAO_APRENDEU}
    try:
        if _norm(texto) and lg == 'pt':
            st['marcas'] = marcas(sons.medir(arq, esperado_do_texto(texto, lg), lg, texto, ouvido=ouvido)[1])
        elif _norm(texto) and lg == 'es':
            import sotaque
            if not sotaque.SH_TEXTO.search(texto): st['ll_y'], st['sh'] = sotaque.conta_sh(texto, [c for c, _, _ in ouvido[2]])
    except Exception as x: st['marcas_nao_medidas'] = '%s: %s' % (type(x).__name__, str(x)[:100])
    # 4. ENTONAÇÃO — a medida de melodia da régua (quanto sobe no fim, quanto cai, o tamanho). Julgar "é pergunta?" numa PESSOA ainda
    # não se aprendeu: nos paraguaios reais a pergunta e a afirmação quase se igualam no fim (matéria B).
    m = espelho_fala.melodia(y)
    e['entonacao'] = {'tipo': NAO_APRENDEU, 'melodia': m or 'não deu para medir'}
    # 5. SENTIMENTO — o espelho da matéria 7 (o jeito de falar): as mesmas medidas, ouvidas na PESSOA — a velocidade, as pausas e o
    # tamanho da melodia. Dizer COMO a pessoa está (com pressa · irritada · insegura · contente · calma) ainda não se aprendeu.
    d = ritmo.medir(y)
    e['sentimento'] = {'qual': NAO_APRENDEU, 'jeito': {'silabas_por_s': round(d['sil_s'], 2), 'pausas_ms': d['pausas'], 'melodia_tamanho_st': (m or {}).get('faixa_st')} if d else 'fala curta demais para medir'}
    r['ok'] = not r['problemas']
    return r
