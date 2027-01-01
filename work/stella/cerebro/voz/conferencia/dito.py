"""O QUE FOI DITO: a Voz confere a própria fala. Quem escuta é o Ouvido (cerebro/ouvido/sons); aqui o veredito é regra fixa: as palavras certas, os sons de cada palavra, as marcas do sotaque e a
sílaba forte (fortes). Os números por extenso, nas duas línguas, também moram aqui (numero).

    python dito.py <som.wav> "<os sons esperados, com ˈ na sílaba forte>" [pt|es]        mostra, palavra por palavra, o esperado e o ouvido"""
import difflib, os, re, sys, unicodedata

VOGAIS = set("aeiouɐɛɔəɪʊɨʌæ")
DA_VOZ = {"A": "eɪ", "I": "aɪ", "O": "oʊ", "W": "aʊ", "Y": "ɔɪ", "ʧ": "tʃ", "ʤ": "dʒ"}        # as letras da voz (Kokoro) → os sons
IGUAL = {"ɾ": "r", "ɹ": "r", "ʊ": "u", "ɪ": "i", "ɐ": "a", "ə": "a", "ʌ": "a", "ː": "", "j": "i", "w": "u", "ŋ": "n", "y": "i", "æ": "a"}        # sons que contam como o mesmo: variação normal, e não erro
NOTA_SOM = 0.75      # por palavra
NOTA_TEXTO = 0.80    # as letras ouvidas × o texto pedido


def confere(item, base):
    """O QUE FOI DITO numa fala → {palavras (o que o ouvido escreveu), sons (palavra por palavra), nota_texto, problemas}. O pedido não diz os sons esperados: saem do texto (como_se_diz)"""
    lingua, texto = item.get('lingua', 'pt'), item.get('texto')
    if item.get('esperado') is None: import como_se_diz; item['esperado'] = ' '.join(como_se_diz.esperado(item['texto'], lingua))        # (vazio = o pedido quis assim)
    palavras, rel = medir(item['arquivo'] if os.path.isabs(item['arquivo']) else os.path.join(base, item['arquivo']), item['esperado'], lingua, texto)
    nota = round(texto_ok(texto, palavras), 2) if texto else None; P = ['palavras: ouviu "%s"' % palavras] if nota is not None and nota < NOTA_TEXTO else []
    if lingua == 'pt': P += marcas(rel)        # as marcas do sotaque só valem no português
    return {'palavras': palavras, 'sons': rel, 'problemas': P + ['som de "%s": esperado [%s], ouvido [%s]' % (w['palavra'], w['esperado'], w['ouvido']) for w in rel if w['nota'] < NOTA_SOM], 'nota_texto': nota}


# ── as palavras ──────────────────────────────────────────────────────────────────────────────

def texto_ok(pedido, ouvido):
    """de 0 a 1, quanto as letras se parecem. Letra por letra, porque o ouvido junta palavras; e com os números por extenso dos dois lados: vale a língua que casa melhor"""
    return max(difflib.SequenceMatcher(None, _letras(pedido, lg), _letras(ouvido, lg), autojunk=False).ratio() for lg in _NUMEROS)


def _letras(t, lingua):
    """as letras do que foi dito, com os números em palavras ("25.000" = "vinte e cinco mil")"""
    t = re.sub(r'(?<=\d)\.(?=\d{3}(?!\d))', '', t or '')
    return ''.join(numero(int(w), lingua).replace(' ', '') if w.isdigit() and len(w) < 10 else w for w in _norm(t))


def _norm(t):
    """as palavras de um texto, sem acento nem maiúscula"""
    return re.findall(r"[a-z0-9]+", ''.join(c for c in unicodedata.normalize('NFD', (t or '').lower()) if unicodedata.category(c) != 'Mn'))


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


# ── os sons de cada palavra ──────────────────────────────────────────────────────────────────────

def medir(wav, esperado, lingua="pt", texto=None):
    """→ (o que o ouvido escreveu, palavra por palavra: {palavra, esperado, ouvido, nota, forte_ok})"""
    import fortes, sons as ouvido
    y, palavras, seq = ouvido.ouvir(wav, lingua); forte = fortes.medir(y, 16000, ouvido.horas(), texto or palavras, esperado); ouvi = [s for s, _, _ in seq]; base = lambda S: [_base(x) for x in S]
    blocos = [w for w in re.split(r"\s+", esperado) if w.strip(".,?!¿¡")]; E = [sons(w)[0] for w in blocos]; par = {}        # o som esperado → o ouvido, pela ordem
    for a, b, n in difflib.SequenceMatcher(None, base(x for e in E for x in e), base(ouvi), autojunk=False).get_matching_blocks(): par.update(zip(range(a, a + n), range(b, b + n)))
    R, k = [], 0
    for i, (w, e) in enumerate(zip(blocos, E)):
        achou = [par[j] for j in range(k, k + len(e)) if j in par]; k += len(e); o = ouvi[min(achou):max(achou) + 1] if achou else []
        nota = difflib.SequenceMatcher(None, base(e), base(o)).ratio() if o else 0.0
        R.append({"palavra": w, "esperado": " ".join(e), "ouvido": " ".join(o), "nota": round(nota, 2), "forte_ok": forte.get(i)})
    return palavras, R


def sons(txt):
    """"kɐ̃mpˈɐɲɐ" → (os sons, a ordem do que leva a sílaba forte)"""
    for k, v in DA_VOZ.items(): txt = txt.replace(k, v)
    S, forte, i = [], None, 0
    while i < len(txt):
        c = txt[i]; i += 1
        if c == "ˈ": forte = len(S); continue
        if c in "ˌ.,?!¿¡;:": continue
        while i < len(txt) and txt[i] in "̃ː": c += txt[i]; i += 1
        if c in ("t", "d") and txt[i:i + 1] in ("ʃ", "ʒ"): c += txt[i]; i += 1
        S.append(c)
    while forte is not None and forte < len(S) and S[forte][0] not in VOGAIS: forte += 1        # a forte é a primeira vogal depois da marca
    return S, forte


def _base(s): return "".join(IGUAL.get(c, c) for c in s.replace("̃", ""))


def marcas(rel):
    """O SOTAQUE DO BRASIL: o "u" e o "i" do fim não somem, o "é" aberto não fecha, o "r" leve não fica forte"""
    P = []
    for w in rel:
        e, o = w['esperado'].split(), w['ouvido'].split()
        if not o: continue
        if e and e[-1] in ('u', 'i') and o[-1] not in ('u', 'i', 'ʊ', 'ɪ'): P.append('"%s": o "%s" do fim sumiu' % (w['palavra'], e[-1]))
        if 'ɛ' in e and 'ɛ' not in o: P.append('"%s": o "é" aberto fechou' % w['palavra'])
        if 'ɾ' in e and 'ɾ' not in o and 'r' in o: P.append('"%s": o "r" leve ficou forte' % w['palavra'])
    return P


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares        # (os cômodos da voz no caminho)
    palavras, rel = medir(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "pt"); print("PALAVRAS:", palavras)
    for r in rel:
        print(f"{'OK ' if r['nota'] >= NOTA_SOM else 'ERRO'} {r['nota']:.0%} {r['palavra']:16s} esperado [{r['esperado']}]  ouvido [{r['ouvido']}]  { {True: 'forte ✓', False: 'forte ✗', None: ''}[r['forte_ok']]}")
