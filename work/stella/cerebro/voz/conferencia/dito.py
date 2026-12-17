"""CONFERIR O QUE FOI DITO — a VOZ confere a própria fala (o circuito, dono 16/12 20:29: o ouvido que mede a voz "devia ser parte da propia
voz"; 21:22 "Concordo": escutar no Ouvido · conferir o que foi dito na Voz · julgar como soou no Intelecto). Palavra por palavra: as
palavras certas, os sons de cada palavra e a sílaba forte. Quem ESCUTA é o Ouvido (cerebro/ouvido/sons.py: Whisper + wav2vec2 — são IA);
aqui o veredito é regra fixa. Era a "régua da voz, parte 1" (TRACO 30/11, em sons.py) + as notas e as marcas que moravam no Intelecto
(confere.py). A sílaba forte: fortes.py, nesta pasta.
Uso:  python dito.py audio.wav "fonemas esperados (com ˈ na sílaba forte)" [pt|es]
Mostra, para cada palavra: sons esperados × ouvidos, nota, e se a sílaba mais forte caiu onde devia."""
import os, sys, re, difflib, unicodedata
import numpy as np

VOGAIS = set("aeiouɐɛɔəɪʊɨʌæ")
# símbolos curtos do Kokoro -> IPA
KOK = {"A": "eɪ", "I": "aɪ", "O": "oʊ", "W": "aʊ", "Y": "ɔɪ", "ʧ": "tʃ", "ʤ": "dʒ"}
# sons que contam como iguais (variação normal, não erro)
IGUAL = {"ɾ": "r", "ɹ": "r", "ʊ": "u", "ɪ": "i", "ɐ": "a", "ə": "a", "ʌ": "a", "ɨ": "ɨ", "ː": "", "j": "i", "w": "u", "ŋ": "n", "y": "i", "æ": "a", "ɛ": "ɛ"}
CALIB = {"tʃ": "t", "dʒ": "d", "ʃ": "s", "ʒ": "ʒ", "ɨ": "i", "h": "r", "x": "r"}  # variações regionais (só na calibragem)
MODO = {"calib": False}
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


def forca_vogal(y, ini, fim):
    import librosa
    a, b = int(ini * 16000), max(int(fim * 16000), int(ini * 16000) + 160)
    seg = y[a:b]
    rms = float(np.sqrt(np.mean(seg ** 2)) + 1e-9)
    try:
        f0 = librosa.yin(seg, fmin=70, fmax=350, sr=16000, frame_length=min(1024, len(seg) // 2 * 2 or 2))
        f0 = float(np.median(f0))
    except Exception:
        f0 = 0.0
    return rms, f0, fim - ini


def medir(wav, esperado, lingua="pt", texto=None):
    import sons as ouvido   # o OUVIDO escuta (cerebro/ouvido/sons.py); a função sons() deste arquivo dá os sons ESPERADOS de uma palavra
    y, palavras, seq = ouvido.ouvir(wav, lingua)
    import fortes  # mesma pasta: as sílabas fortes
    fortes2 = fortes.medir(y, 16000, ouvido._cache["ts"], texto or palavras, esperado)
    ouv = [s for s, _, _ in seq]
    blocos = [w for w in re.split(r"\s+", esperado) if w.strip(".,?!¿¡")]
    exp_all, mapa, fortes = [], [], []
    for i, w in enumerate(blocos):
        s, f = sons(w)
        fortes.append(len(exp_all) + f if f is not None and f < len(s) else None)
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
        # sílaba forte: entre as vogais ouvidas desta palavra, qual tem mais força
        forte_ok = None
        if hit and fortes[i] is not None:
            vog = [(par[k], k) for k in idx if k in par and exp_all[k][0] in VOGAIS]
            if len(vog) >= 2:
                medidas = []
                for oi, ei in vog:
                    _, ini, fim = seq[oi]
                    r, f0, d = forca_vogal(y, ini, fim)
                    medidas.append((ei, r, f0, d))
                r = np.array([m[1] for m in medidas]); f = np.array([m[2] for m in medidas]); d = np.array([m[3] for m in medidas])
                z = lambda x: (x - x.mean()) / (x.std() + 1e-9)
                score = 1.0 * z(d) + 1.0 * z(r) + 0.5 * z(f)  # PT: a forte é mais longa e mais forte; o tom pesa menos
                forte_ok = medidas[int(score.argmax())][0] == fortes[i]
        forte_ok = fortes2.get(i, None)  # jeito 2 (Whisper + picos de volume) substitui o jeito 1
        rel.append({"palavra": w, "esperado": " ".join(e), "ouvido": " ".join(o_), "nota": round(nota, 2), "forte_ok": forte_ok})
    return palavras, rel


def _norm(t):
    t = unicodedata.normalize('NFD', (t or '').lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return [w for w in re.findall(r"[a-z0-9]+", t)]


def texto_ok(pedido, ouvido):
    """Letra por letra (o Whisper junta palavras, 'seludado', e escreve números com algarismos, '12'): os algarismos
    ouvidos saem da conta, e a nota é a parecença das letras."""
    a = ''.join(_norm(pedido)); b = ''.join(w for w in _norm(ouvido) if not w.isdigit())
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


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
