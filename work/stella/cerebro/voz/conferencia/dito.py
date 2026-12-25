"""CONFERIR O QUE FOI DITO — a VOZ confere a própria fala (o circuito, dono 16/12 20:29: o ouvido que mede a voz "devia ser parte da propia
voz"; 21:22 "Concordo": escutar no Ouvido · conferir o que foi dito na Voz · julgar como soou no Intelecto). Palavra por palavra: as
palavras certas, os sons de cada palavra e a sílaba forte. Quem ESCUTA é o Ouvido (cerebro/ouvido/sons.py: Whisper + wav2vec2 — são IA);
aqui o veredito é regra fixa. Era a "régua da voz, parte 1" (TRACO 30/11, em sons.py) + as notas e as marcas que moravam no Intelecto
(confere.py). A sílaba forte: fortes.py, nesta pasta.
Uso:  python dito.py audio.wav "fonemas esperados (com ˈ na sílaba forte)" [pt|es]
Mostra, para cada palavra: sons esperados × ouvidos, nota, e se a sílaba mais forte caiu onde devia."""
import os, sys, re, difflib, unicodedata

VOGAIS = set("aeiouɐɛɔəɪʊɨʌæ")
# símbolos curtos do Kokoro -> IPA
KOK = {"A": "eɪ", "I": "aɪ", "O": "oʊ", "W": "aʊ", "Y": "ɔɪ", "ʧ": "tʃ", "ʤ": "dʒ"}
# sons que contam como iguais (variação normal, não erro)
IGUAL = {"ɾ": "r", "ɹ": "r", "ʊ": "u", "ɪ": "i", "ɐ": "a", "ə": "a", "ʌ": "a", "ɨ": "ɨ", "ː": "", "j": "i", "w": "u", "ŋ": "n", "y": "i", "æ": "a", "ɛ": "ɛ"}
NOTA_SOM = 0.75      # por palavra (a mesma do Intelecto de 30/11)
NOTA_TEXTO = 0.80    # letras ouvidas × texto pedido


def sons(txt):
    """'kɐ̃mpˈɐɲɐ' -> lista de sons, com o índice do som que leva a sílaba forte."""
    for k, v in KOK.items():
        txt = txt.replace(k, v)
    out, forte, i = [], None, 0
    while i < len(txt):
        c = txt[i]
        if c in "ˈ":
            forte = len(out); i += 1; continue
        if c in "ˌ.,?!¿¡;:":
            i += 1; continue
        s = c
        while i + 1 < len(txt) and txt[i + 1] in "̃ː":
            s += txt[i + 1]; i += 1
        if s in ("t", "d") and txt[i + 1:i + 2] in ("ʃ", "ʒ"):
            s += txt[i + 1]; i += 1
        out.append(s); i += 1
    # a forte é a primeira vogal depois do ˈ
    if forte is not None:
        while forte < len(out) and out[forte][0] not in VOGAIS:
            forte += 1
    return out, forte


def base(s):
    s = s.replace("̃", "")
    return "".join(IGUAL.get(c, c) for c in s)


def medir(wav, esperado, lingua="pt", texto=None):
    import sons as ouvido   # o OUVIDO escuta (cerebro/ouvido/sons.py); a função sons() deste arquivo dá os sons ESPERADOS de uma palavra
    y, palavras, seq = ouvido.ouvir(wav, lingua)
    import fortes  # mesma pasta: as sílabas fortes
    fortes2 = fortes.medir(y, 16000, ouvido._cache["ts"], texto or palavras, esperado)
    ouv = [s for s, _, _ in seq]
    blocos = [w for w in re.split(r"\s+", esperado) if w.strip(".,?!¿¡")]
    exp_all, mapa = [], []
    for i, w in enumerate(blocos):
        s, _ = sons(w)
        exp_all += s; mapa += [i] * len(s)
    sm = difflib.SequenceMatcher(None, [base(x) for x in exp_all], [base(x) for x in ouv], autojunk=False)
    par = {}  # índice esperado -> índice ouvido
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            par[a + k] = b + k
    rel = []
    for i, w in enumerate(blocos):
        idx = [k for k, m in enumerate(mapa) if m == i]
        e = [exp_all[k] for k in idx]
        hit = [par[k] for k in idx if k in par]
        if hit:
            o_ = ouv[min(hit):max(hit) + 1]
        else:
            o_ = []
        nota = difflib.SequenceMatcher(None, [base(x) for x in e], [base(x) for x in o_]).ratio() if o_ else 0.0
        forte_ok = fortes2.get(i, None)  # a sílaba forte (fortes.py: o Whisper dá a palavra, os picos de volume dão as sílabas)
        rel.append({"palavra": w, "esperado": " ".join(e), "ouvido": " ".join(o_), "nota": round(nota, 2), "forte_ok": forte_ok})
    return palavras, rel


def _norm(t):
    t = unicodedata.normalize('NFD', (t or '').lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return [w for w in re.findall(r"[a-z0-9]+", t)]


# OS NÚMEROS EM PALAVRAS (dono 25/12 00:23: a pessoa disse "quatro ou três", o ouvido escreveu "4 ou 3", e a prova dava errado): até 19, as dezenas, as centenas
_NUMEROS = {'pt': [x.split() for x in ('zero um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove',
                                       'vinte trinta quarenta cinquenta sessenta setenta oitenta noventa', 'cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos')],
            'es': [x.split() for x in ('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve',
                                       'veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa', 'ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos')]}


def numero(n, lingua):
    """um número como se diz, sem acento ("480" → "quatrocentos e oitenta"), até 999 milhões"""
    ate19, dezenas, centenas = _NUMEROS[lingua]; pt = lingua == 'pt'; junta = lambda alto, e, resto: alto + (e + numero(resto, lingua) if resto else '')
    if n < 20: return ate19[n]
    if n < 100: return 'veinti' + ate19[n - 20] if 20 < n < 30 and not pt else junta(dezenas[n // 10 - 2], ' e ' if pt else ' y ', n % 10)
    if n == 100: return 'cem' if pt else 'cien'
    if n < 1000: return junta(centenas[n // 100 - 1], ' e ' if pt else ' ', n % 100)
    if n < 10 ** 6: return junta((numero(n // 1000, lingua) + ' ' if n >= 2000 else '') + 'mil', ' ', n % 1000)
    m = n // 10 ** 6; return junta(('um milhao' if pt else 'un millon') if m == 1 else numero(m, lingua) + (' milhoes' if pt else ' millones'), ' ', n % 10 ** 6)


def _letras(t, lingua):
    """as letras do que foi dito, com os números em palavras ("25.000" = "vinte e cinco mil")"""
    t = re.sub(r'(?<=\d)\.(?=\d{3}(?!\d))', '', t or '')
    return ''.join(numero(int(w), lingua).replace(' ', '') if w.isdigit() and len(w) < 10 else w for w in _norm(t))


def texto_ok(pedido, ouvido):
    """Letra por letra, porque o Whisper junta palavras ('seludado'); e ele escreve os números com algarismos ('12'): dos dois lados eles viram palavras, em
    português e em espanhol, e vale a língua que casa melhor. A nota é a parecença das letras."""
    return max(difflib.SequenceMatcher(None, _letras(pedido, lg), _letras(ouvido, lg), autojunk=False).ratio() for lg in _NUMEROS)


def marcas(rel):
    """As marcas do sotaque brasileiro neutro que o Intelecto de 03/12 mostrou (A0 aprovado × v2 recusado):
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
    """O QUE FOI DITO numa fala → {'palavras' (o que o Ouvido escreveu), 'sons' (palavra por palavra), 'nota_texto', 'problemas'}. O
    "esperado" sai do texto pelo mesmo caminho da geração (fonemas.py: dicionário + eSpeak) quando o pedido não traz."""
    arq = item['arquivo'] if os.path.isabs(item['arquivo']) else os.path.join(base, item['arquivo'])
    if item.get('esperado') is None:   # só quando o pedido não traz (vazio = o pedido quis assim)
        import fonemas; L_ = item.get('lingua', 'pt'); corr = fonemas.dicionario(L_)
        item['esperado'] = ' '.join(fonemas.fonemas_ipa(w, corr, L_) for w in fonemas.palavras(item['texto']) if w not in '.,?!;:¿¡')
    palavras, rel = medir(arq, item['esperado'], item.get('lingua', 'pt'), item.get('texto'))
    r = {'palavras': palavras, 'sons': rel, 'problemas': []}
    r['nota_texto'] = round(texto_ok(item.get('texto', ''), palavras), 2) if item.get('texto') else None
    if r['nota_texto'] is not None and r['nota_texto'] < NOTA_TEXTO: r['problemas'].append('palavras: ouviu "%s"' % palavras)
    if item.get('lingua', 'pt') == 'pt': r['problemas'] += marcas(rel)   # as marcas do sotaque brasileiro só valem no português
    for w in rel:
        if w['nota'] < NOTA_SOM: r['problemas'].append('som de "%s": esperado [%s], ouvido [%s]' % (w['palavra'], w['esperado'], w['ouvido']))
    return r


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares   # o caminho das divisões (o Ouvido)
    wav, esp = sys.argv[1], sys.argv[2]
    lg = sys.argv[3] if len(sys.argv) > 3 else "pt"
    palavras, rel = medir(wav, esp, lg)
    print("PALAVRAS:", palavras)
    for r in rel:
        marca = "OK " if r["nota"] >= 0.75 else "ERRO"
        f = {True: "forte ✓", False: "forte ✗", None: ""}[r["forte_ok"]]
        print(f"{marca} {r['nota']:.0%} {r['palavra']:16s} esperado [{r['esperado']}]  ouvido [{r['ouvido']}]  {f}")
