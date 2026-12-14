# O EXAME DA PISTA DO "SH" (o julgar da voz, parte 4). O "sh" só conta ONDE A FRASE TEM ll/y (dono 07/12: "testarmos a melhoria antes de prosseguir"):
# a frase vira os sons esperados (letra → som do espanhol, ll/y = "Y"), o que o ouvido escreveu é ALINHADO com eles, e cada "Y" diz o que
# saiu ali: "sh/zh" (ʃ/ʒ = porteño/uruguaio) · "y/lh/dj" (ʝ j ʎ dʒ = não sheísta, o paraguaio) · nada (sumiu). Um "sh" fora de um ll/y
# (o "s" colado de "mí, sin") não conta mais. Compara a pilha "Rioplatense" com o controle (Espanha, México) e o gabarito escondido.
#   python3 sheismo_exame.py [entrada=<escola>/sheismo.jsonl]       ·  import sheismo_exame; sheismo_exame.conta(frase, fon)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import json, re, sys, collections, unicodedata

SH, NAO = {'ʃ', 'ʒ'}, {'ʝ', 'j', 'ʎ', 'dʒ', 'ɟ', 'i', 'ɪ', 'y'}
PARECE = [set('bβvw'), set('dðt'), set('gɡɣk'), set('rɾɹ'), {'s', 'θ', 'z', 'ʃ'}, set('eɛəɪ'), set('oɔʊu'), set('aɐɑ'), {'i', 'j', 'ɪ'},
          {'n', 'ŋ', 'ɲ', 'm'}, {'l', 'ʎ'}, {'x', 'h', 'χ'}]


def palavras(frase):
    """a frase em PALAVRAS (minúsculas, sem pontuação; o acento gráfico fica — ele diz a sílaba forte). Espanhol e português."""
    return re.findall(r'[a-záéíóúüñàâêôãõç]+', frase.lower())


def sons(w, lingua='es'):
    """uma palavra em sons (aproximado), com "Y" no lugar de cada ll e y+vogal do espanhol. lingua='pt': as regras do português do Brasil
    (dono 07/12: "ela precisa ter DUAS aulas, português e espanhol" — a mesma escola, cada língua com o seu jeito de escrever o som)"""
    if lingua == 'pt': return _sons_pt(w)
    t = ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn' or c == '\u0303')
    w = unicodedata.normalize('NFC', t); out = []; i = 0
    while i < len(w):
        c, d = w[i], w[i + 1:i + 2]; e = w[i + 1:i + 3]
        if c + d == 'll': out.append('Y'); i += 2; continue
        if c == 'y': out.append('Y' if d and d in 'aeiou' else 'i'); i += 1; continue
        if c + d == 'ch': out.append('tʃ'); i += 2; continue
        if c + d == 'rr': out.append('r'); i += 2; continue
        if c + d == 'qu': out.append('k'); i += 2; continue
        if c + d == 'gu' and e[1:] in ('e', 'i'): out.append('g'); i += 2; continue
        if c == 'c': out.append('s' if d in ('e', 'i') else 'k'); i += 1; continue
        if c == 'g': out.append('x' if d in ('e', 'i') else 'g'); i += 1; continue
        if c == 'x': out += ['k', 's']; i += 1; continue
        if c == 'h': i += 1; continue
        out.append({'z': 's', 'j': 'x', 'v': 'b', 'ñ': 'ɲ', 'ü': 'u'}.get(c, c)); i += 1
    return out


def _sons_pt(w):
    """o português do Brasil (aproximado; o alinhamento tolera a diferença): lh ɲ ch/x ʃ, j/g(e,i) ʒ, rr e r do começo = x, s entre
    vogais = z, o "e"/"o" átono do fim = i/u, ti/di = tʃ/dʒ, o m/n do fim nasaliza (sai), ã/õ = a/o"""
    w = w.replace('ç', 's'); M = {'á': 'a', 'à': 'a', 'â': 'a', 'ã': 'a', 'é': 'e', 'ê': 'e', 'í': 'i', 'ó': 'o', 'ô': 'o', 'õ': 'o', 'ú': 'u', 'ü': 'u'}
    forte = re.search('[áéíóúâêô]', w) is not None
    b = ''.join(M.get(c, c) for c in w); out = []; i = 0; V = 'aeiou'
    while i < len(b):
        c, d = b[i], b[i + 1:i + 2]; e = b[i + 1:i + 3]
        if c + d == 'lh': out.append('ʎ'); i += 2; continue
        if c + d == 'nh': out.append('ɲ'); i += 2; continue
        if c + d == 'ch': out.append('ʃ'); i += 2; continue
        if c + d == 'rr': out.append('x'); i += 2; continue
        if c + d == 'ss': out.append('s'); i += 2; continue
        if c + d == 'qu': out.append('k'); i += 2; continue
        if c + d == 'gu' and e[1:] in ('e', 'i'): out.append('g'); i += 2; continue
        if c == 'r' and i == 0: out.append('x'); i += 1; continue
        if c == 'c': out.append('s' if d in ('e', 'i') else 'k'); i += 1; continue
        if c == 'g': out.append('ʒ' if d in ('e', 'i') else 'g'); i += 1; continue
        if c == 'j': out.append('ʒ'); i += 1; continue
        if c == 'x': out.append('ʃ'); i += 1; continue
        if c == 'h': i += 1; continue
        if c == 's' and 0 < i < len(b) - 1 and b[i - 1] in V and d in V: out.append('z'); i += 1; continue
        if c in 'mn' and (i == len(b) - 1 or (d and d not in V)) and i > 0 and b[i - 1] in V: i += 1; continue   # nasal: sai
        out.append({'y': 'i', 'w': 'u'}.get(c, c)); i += 1
    if not forte and len(out) > 1:   # o "e"/"o" átono do fim: i/u ("cidade" → ...dʒi; "tudo" → ...du)
        k = len(out) - 1 - (1 if out[-1] == 's' else 0)
        if out[k] in ('e', 'o'): out[k] = {'e': 'i', 'o': 'u'}[out[k]]
    for k in range(len(out) - 1):   # ti/di = tʃi/dʒi
        if out[k] in ('t', 'd') and out[k + 1] == 'i': out[k] = {'t': 'tʃ', 'd': 'dʒ'}[out[k]]
    return out


def esperados(frase, lingua='es'):
    """a frase inteira em sons esperados"""
    return [s for w in palavras(frase) for s in sons(w, lingua)]


def _custo(a, b):
    b = b.replace('ː', '')   # a vogal longa é a mesma vogal (o ouvido escreve "eː", "ɑː"; 07/12: sem isso a sílaba forte se perdia)
    if a == 'Y': return 0.1 if b in SH | NAO else 1.0
    if a == b: return 0.0
    return 0.3 if any(a in g and b in g for g in PARECE) or (a == 'tʃ' and b in ('tʃ', 'ʃ')) else 1.0


def alinha(E, O):
    """os pares (som esperado i, som ouvido j) que se casam — o mesmo alinhamento para o "sh" e para a entonação (a hora de cada som)"""
    n, m = len(E), len(O); G = 0.7
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i * G
    for j in range(1, m + 1): D[0][j] = j * G
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j - 1] + _custo(E[i - 1], O[j - 1]), D[i - 1][j] + G, D[i][j - 1] + G)
    i, j, par = n, m, []
    while i > 0 and j > 0:
        if D[i][j] == D[i - 1][j - 1] + _custo(E[i - 1], O[j - 1]): par.append((i - 1, j - 1)); i, j = i - 1, j - 1
        elif D[i][j] == D[i - 1][j] + G: i -= 1
        else: j -= 1
    return par[::-1]


def conta(frase, fon):
    """(quantos ll/y, quantos saíram sh, quantos saíram y/lh/dj) — alinhando o esperado com o que o ouvido escreveu"""
    E, O = esperados(frase), fon.split(); sh = nao = 0
    for i, j in alinha(E, O):
        if E[i] == 'Y': sh += O[j] in SH; nao += O[j] in NAO
    return E.count('Y'), sh, nao


def gab(sot):
    resto = sot.replace('Rioplatense: Argentina, Uruguay, este de Bolivia, Paraguay', '')
    if re.search('aragua', resto, re.I): return 'PY'
    if re.search('[oó]rdob|atamarc', resto, re.I): return 'AR-interior'
    if re.search('rgentin|ruguay|Paysand|Plata', resto, re.I): return 'AR/UY'
    return None


if __name__ == '__main__':
    E = sys.argv[1] if len(sys.argv) > 1 else casa.pc_escola('sheismo.jsonl')
    L = [json.loads(l) for l in open(E, encoding='utf-8') if l.strip()]
    P = collections.defaultdict(lambda: {'esp': 0, 'sh': 0, 'nao': 0, 'velho': 0, 'n': 0, 'sot': '', 'grupo': ''})
    for x in L:
        y, sh, nao = conta(x['frase'], x['fon']); p = P[x['cid']]
        p['esp'] += y; p['sh'] += sh; p['nao'] += nao; p['n'] += 1; p['sot'] = x['sotaque']; p['grupo'] = x['grupo']
        p['velho'] += len(re.findall(r'(?<![td])[ʃʒ]', x['fon'].replace(' ', '')))   # a conta de antes (todo "sh" da fala), só para comparar
    taxa = lambda p, k='sh': p[k] / max(p['esp'], 1)
    por = collections.defaultdict(list)
    for p in P.values(): por[p['grupo']].append(p)
    print('pessoas · clipes:', len(P), len(L))
    for g, v in sorted(por.items()):
        n = len(v); a = sorted(taxa(p) for p in v); b = sorted(taxa(p, 'velho') for p in v)
        print('%-6s %4d pessoas · AGORA "sh" nos ll/y: mediana %.2f · ≥0,5: %2d%% · zero: %2d%%   | ANTES ≥0,5: %2d%% · zero: %2d%%' % (
            g, n, a[n // 2], 100 * sum(t >= .5 for t in a) / n, 100 * sum(t == 0 for t in a) / n,
            100 * sum(t >= .5 for t in b) / n, 100 * sum(t == 0 for t in b) / n))
    print('-- o gabarito escondido:')
    for cid, p in sorted(P.items(), key=lambda kv: str(gab(kv[1]['sot']))):
        g = gab(p['sot'])
        if g: print('%-12s %s  ll/y %2d  sh %2d  y/lh/dj %2d  → %.2f (antes %.2f)' % (g, cid[:8], p['esp'], p['sh'], p['nao'], taxa(p), taxa(p, 'velho')))
