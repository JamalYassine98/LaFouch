"""O ENDEREÇO, como a gente escreve e fala ("Rm 3.31" · "romanos 3 31" · "primeira coríntios treze quatro" · "o versículo 29", no trecho aberto), em português e em espanhol.

    uma frase → ◇ diz um livro? o capítulo e o versículo vêm depois dele, ou antes ("o versículo 16 do capítulo 3 de João")
              → ◇ não diz, e há um trecho aberto? é dele → ◇ é um livro que esta Bíblia não tem? diz qual é a que tem
    → os endereços ditos, na ordem: cada um sabe se existe e, se não existe, por quê, e o mais perto que existe

Nenhum endereço passa daqui sem ser conferido com o texto (os_livros)."""
import functools, re, sys, unicodedata
import casa
from .os_livros import escreve, existe, livros

CABE = 12                        # quantos versículos cabem num cartão

# O livro → como se escreve e se abrevia, nas duas línguas, sem acento. '#' = o número que vem antes (1 Coríntios) · '_' = um espaço
NOMES = {'Gênesis': 'gn gen genesis', 'Êxodo': 'ex exo exodo', 'Levítico': 'lv lev levitico', 'Números': 'nm num numeros', 'Deuteronômio': 'dt deu deut deuteronomio',
         'Josué': 'js jos josue', 'Juízes': 'jz jue juizes jueces', 'Rute': 'rt rut rute', '# Samuel': 'sm sam samuel', '# Reis': 'rs reis reyes', '# Crônicas': 'cr cro cron cronicas',
         'Esdras': 'ed esd esdras', 'Neemias': 'ne neh neemias nehemias', 'Ester': 'et est ester', 'Jó': 'job', 'Salmos': 'sl sal salmo salmos', 'Provérbios': 'pv pr prov proverbio proverbios',
         'Eclesiastes': 'ec ecl eclesiastes', 'Cantares': 'ct cnt cantares cantico_dos_canticos cantar_de_los_cantares', 'Isaías': 'is isa isaias', 'Jeremias': 'jr jer jeremias',
         'Lamentações': 'lm lam lamentacoes lamentaciones', 'Ezequiel': 'ez eze ezequiel', 'Daniel': 'dn dan daniel', 'Oseias': 'os oseias oseas', 'Joel': 'jl joel', 'Amós': 'am amos',
         'Obadias': 'ob abd obadias abdias', 'Jonas': 'jn jon jonas', 'Miqueias': 'mq miq miqueias miqueas', 'Naum': 'na nah naum nahum', 'Habacuque': 'hc hab habacuque habacuc',
         'Sofonias': 'sf sof sofonias', 'Ageu': 'ag hag ageu hageo', 'Zacarias': 'zc zac zacarias', 'Malaquias': 'ml mal malaquias', 'Mateus': 'mt mat mateus mateo', 'Marcos': 'mc mr marcos',
         'Lucas': 'lc luc lucas', 'João': 'jo joao juan', 'Atos': 'at atos hch hechos', 'Romanos': 'rm ro rom romanos', '# Coríntios': 'co cor corintios', 'Gálatas': 'gl gal galatas',
         'Efésios': 'ef efe efesios', 'Filipenses': 'fp fl flp fil filipenses', 'Colossenses': 'cl col colossenses colosenses', '# Tessalonicenses': 'ts tes tessalonicenses tesalonicenses',
         '# Timóteo': 'tm tim ti timoteo', 'Tito': 'tt tit tito', 'Filemom': 'fm flm filemom filemon', 'Hebreus': 'hb heb hebreus hebreos', 'Tiago': 'tg stg tiago santiago',
         '# Pedro': 'pe ped pd pedro', '# João': 'jo joao jn juan', 'Judas': 'jd jud judas', 'Apocalipse': 'ap apo apoc apocalipse apocalipsis'}
DE_OUTRA = ('tobias', 'judite', 'judit', 'sabedoria', 'sabiduria', 'eclesiastico', 'baruque', 'baruc', 'macabeus', 'macabeos')      # os sete livros a mais da Bíblia católica
SO_COM_PONTO = {'os', 'na', 'ap', 'ex', 'mal', 'am', 'ob', 'co', 'ti', 'pe'}      # siglas que também são palavras da língua ("os 4 evangelhos", "na 1ª carta"): só valem escritas com 3:16
ORDEM = {'1': 1, 'i': 1, 'primeir': 1, 'primer': 1, '2': 2, 'ii': 2, 'segund': 2, '3': 3, 'iii': 3, 'terceir': 3, 'tercer': 3}
DE_OUTRA_COISA = re.compile(r'\s*(?:vezes|veces|dias?|horas?|minutos?|anos?|capitulos|versiculos|reais|mil|%|\w*feira)')      # "Romanos 3 vezes": o número não é dele


@functools.lru_cache(maxsize=1)
def _moldes():
    """→ (os números por extenso, a escrita → os livros, as expressões que leem um endereço: o livro · o que vem depois dele, o capítulo e o versículo · o que vem antes · o que é do trecho aberto)"""
    sys.path.append(casa.cerebro('voz', 'conferencia')); import dito      # os números por extenso são os da Voz
    numeros = {casa.sem_acento(dito.numero(n, lg)): n for lg in ('es', 'pt') for n in range(1, 177)}; numeros['catorze'] = 14
    de = {}
    for livro, escritas in NOMES.items():
        for x in escritas.split(): de.setdefault(x.replace('_', ' '), []).append(livro)
    ou = lambda L: '|'.join(sorted(map(re.escape, L), key=len, reverse=True))
    n = r'(\d{1,3}(?!\d)|(?:%s)(?![a-z]))' % ou(numeros)
    cap, ver = r'(?:capitulos?|cap\.?)', r'(?:versiculos?|versos?|vers\.?|vv?\.?)'
    ate = r'(?:\s*(-|–|—|\b(?:ao|ate o|ate|al|a|hasta el|hasta|e o|e|y el|y)\b)\s*%s(?!\s*:\s*\d))?' % n
    liga = r'(?:(?:carta|epistola|livro|libro|de|do|da|a|aos|as|los|las|la|el|al|sao|san|paulo|pablo)\s+)'
    return numeros, de, {k: re.compile(v) for k, v in {
        'livro': r'(?:(?<![\w:.])(?<!capitulo )(?<!versiculo )(?:([123]|i{1,3})\s*(?:[aoªº°]\.?\s*%s{0,6}|(?:carta|epistola|livro|libro)\s+%s{0,5})?|(primeir[ao]|primera?|segund[ao]|terceir[ao]|tercera?)\s+%s{0,6}))?'
                 r'(?<![a-z])(%s)(?![a-z])\.?(?:\s+(?:dos apostolos|de los apostoles))?' % (liga, liga, liga, ou(de)),
        'cap': r'[\s,]*(?:de\s+)?(%s\s*)?%s' % (cap, n),                                                                             # … 3 · … capítulo três
        'ver': r'(\s*[:.,;]\s*(?:%s\s*)?|[\s,]*(?:(?:no|do|del|e o|y el|en el|o|el)\s+)?%s\s*|\s+)%s%s' % (ver, ver, n, ate),       # :31 · versículo 31 · trinta e um · 27 a 31
        'antes': r'(?:%s\s*%s%s\s*,?\s*(?:do|de|del)?\s*)?%s\s*%s\s*,?\s*(?:de|do|da|del)\s+(?:(?:livro|libro|evangelho|evangelio|carta)\s+(?:de|do|da|a|aos)\s+)?$' % (ver, n, ate, cap, n),      # (versículo 16 do) capítulo 3 de …
        'aberto': r'(?<![a-z])(?:%s\s*%s(?:[\s,]*(?:(?:no|do|o|el)\s+)?%s\s*%s%s)?|%s\s*%s%s)' % (cap, n, ver, n, ate, ver, n, ate)}.items()}      # o versículo 29 · o capítulo 4, versículo 3


def _numero(x): return None if not x else int(x) if x.isdigit() else _moldes()[0][x]


def _do_ao(de, liga, ate):
    """"27 a 31" → (27, 31) · com "e", só os seguidos ("27 e 28"): senão, é só o primeiro"""
    vale = de and ate and ate > de and (liga not in ('e', 'y', 'e o', 'y el') or ate == de + 1); return de, (ate if vale else de)


# ── OS ENDEREÇOS DE UMA FRASE ────────────────────────────────────────────────────────────────────────

def enderecos(frase, aberto=None):
    """→ [{'r': o endereço, como cabe num cartão · 'todo': inteiro · 'livro', 'cap', 'de', 'ate' (None: o capítulo inteiro) · 'porque' ('' = existe) · 'perto' · 'onde': (começo, fim)}].
    aberto = o trecho da aula, ou o versículo mostrado antes: "o versículo 29" e "o capítulo 4" são dele"""
    t = unicodedata.normalize('NFC', str(frase or '')); s = casa.sem_acento(t).lower()      # letra por letra: as posições são as da frase
    if len(s) != len(t): t = s
    E = list(_com_o_livro(t, s)); return sorted([*E, *_do_aberto(s, aberto, E), *_de_outra_biblia(t, s)], key=lambda e: e['onde'])


def um_versiculo(frase):
    """o primeiro endereço da frase, se é de um versículo ou de um trecho, e existe; senão, None"""
    e = next(iter(enderecos(frase)), None); return e if e and e['de'] and not e['porque'] else None


def os_capitulos(E):
    """os capítulos destes endereços, só os que existem → ['Romanos 3', …]"""
    return [escreve(e['livro'], e['cap']) for e in E if e['cap'] and not e['porque']]


def _com_o_livro(t, s):
    """os que dizem o livro"""
    onde, acha = 0, _moldes()[2]['livro']
    while m := acha.search(s, onde):
        e = _um(t, s, m); onde = e['onde'][1] if e else m.end()
        if e: yield e


def _um(t, s, m):
    """um livro dito em m → o endereço, ou None: é só o livro, ou o número é de outra coisa"""
    livro, numero_dele = _que_livro(t, s, m); sigla, comeca = m.group(3), m.start() if numero_dele else m.start(3)
    achou = _depois_do_livro(s, m.end(), comeca, sigla) or _antes_do_livro(s, m.end(), comeca, sigla)
    if not achou: return None
    cap, de, ate, onde = achou
    if sigla == 'jn' and not numero_dele and not existe('Jonas', cap, de, ate)[0]: livro = 'João'      # em espanhol, Jn é Juan
    return _confere(livro, cap, de, ate, onde)


def _que_livro(t, s, m):
    """→ (o livro, o número que ele tem, se foi dito). Sem número, o primeiro: "Coríntios 13" é 1 Coríntios 13"""
    dito, x, de = m.group(1) or m.group(2), m.group(3), _moldes()[1]
    n = next((v for k, v in ORDEM.items() if dito == k or len(k) > 3 and str(dito).startswith(k)), None)
    if n and '#' not in ''.join(de[x]) or n == 2 and s[:m.start()].rstrip().endswith(('evangelho', 'evangelio')): n = None      # "li 1 Romanos 3" · "o evangelho segundo João"
    nomes = ['Jó'] if x == 'jo' and t[m.start(3) + 1] in 'óÓ' else [k for k in de[x] if ('#' in k) == bool(n)] or de[x]      # Jó com acento é Jó; "Jo" é João
    return nomes[0].replace('#', str(n or 1)), n


def _depois_do_livro(s, fim, comeca, sigla):
    """o capítulo, e o versículo, logo depois do livro → (o capítulo, de, até, onde), ou None"""
    M = _moldes()[2]; c = M['cap'].match(s, fim); v = c and M['ver'].match(s, c.end())
    if v and DE_OUTRA_COISA.match(s, v.end()): v = None
    if not c or not v and DE_OUTRA_COISA.match(s, c.end()): return None
    if c.group(2) in ('um', 'uno', 'dos') and not (c.group(1) or v) and s[c.end():].strip(' .?!'): return None      # "Marcos, um abraço" · "Atos dos…"
    if sigla in SO_COM_PONTO and not (v and c.group(2).isdigit() and v.group(1).strip() in (':', '.', ',')): return None
    de, ate = _do_ao(_numero(v.group(2)), v.group(3), _numero(v.group(4))) if v else (None, None)
    return _numero(c.group(2)), de, ate, (comeca, (v or c).end())


def _antes_do_livro(s, fim, comeca, sigla):
    """"o versículo 16 do capítulo 3 de João" · "o capítulo 3 de João, versículo 16" → o mesmo"""
    M = _moldes()[2]; c = M['antes'].search(s, 0, comeca) if sigla not in SO_COM_PONTO else None
    if not c: return None
    v = None if c.group(1) else M['ver'].match(s, fim)
    de, liga, ate = c.group(1, 2, 3) if c.group(1) else v.group(2, 3, 4) if v else (None, None, None)
    return (_numero(c.group(4)), *_do_ao(_numero(de), liga, _numero(ate)), (c.start(), v.end() if v else fim))


def _do_aberto(s, aberto, ja):
    """os que não dizem o livro: são do que está aberto. ja = os que já foram lidos nesta frase"""
    a = next(iter(enderecos(aberto)), None) if aberto else None
    if not a or not a['cap']: return
    for m in _moldes()[2]['aberto'].finditer(s):
        if any(m.start() < e['onde'][1] and e['onde'][0] < m.end() for e in ja) or DE_OUTRA_COISA.match(s, m.end()): continue
        cap, v1, liga1, ate1, v2, liga2, ate2 = m.groups(); yield _confere(a['livro'], _numero(cap) or a['cap'], *_do_ao(_numero(v1 or v2), liga1 or liga2, _numero(ate1 or ate2)), m.span())


def _de_outra_biblia(t, s):
    """"Tobias 3:2": dos livros que só a Bíblia católica tem"""
    for m in re.finditer(r'(?<![a-z])(?:[12]\s*)?(%s)(?![a-z])\s*\d{1,3}(?:\s*[:.,]\s*\d{1,3})?' % '|'.join(DE_OUTRA), s):
        yield {'r': t[m.start():m.end()].strip(), 'livro': None, 'cap': None, 'de': None, 'ate': None, 'perto': None, 'onde': m.span(),
               'porque': '%s é um dos sete livros a mais da Bíblia católica, que tem 73; a que a gente lê aqui tem 66' % m.group(1).capitalize()}


def _confere(livro, cap, de, ate, onde):
    """o endereço lido, conferido com o texto"""
    if len(livros()[livro]) == 1 and not de and cap > 1: cap, de, ate = 1, cap, cap      # os livros de um capítulo só: "Judas 3" é o versículo 3
    todo = escreve(livro, cap, de, ate)
    if de: ate = min(ate, de + CABE - 1)
    _, porque, perto = existe(livro, cap, de, ate)
    return {'r': escreve(livro, cap, de, ate), 'todo': todo, 'livro': livro, 'cap': cap, 'de': de, 'ate': ate, 'porque': porque, 'perto': perto, 'onde': onde}


# ── SÓ O LIVRO, E O QUE PARECE UM ENDEREÇO ──────────────────────────────────────────────────────────────

def livros_ditos(frase):
    """os livros que a frase diz, com capítulo ou sem ele ("um salmo", "o livro de Rute")"""
    return [e['livro'] for x in _moldes()[2]['livro'].finditer(casa.sem_acento(frase).lower()) for e in enderecos(frase[x.start():x.end()] + ' 1')]


_NOME_E_NUMERO = re.compile(r'(?<![\w:])(?!(?:Segunda|Terça|Quarta|Quinta|Sexta|Sábado|Domingo|Hoje|Amanhã|Ontem|Lunes|Martes|Miércoles|Jueves|Viernes|Hoy|Mañana)\b)([A-ZÀ-Ý][a-zà-ÿ]{3,})\s+\d{1,3}:\d{1,3}(?![\d:])')
def nao_e_livro(t):
    """"Hezequias 3:2" tem cara de endereço, e a Bíblia não tem esse livro → o porquê, ou '' (um dia da semana antes de uma hora não conta: "Domingo 10:30")"""
    E = enderecos(t); m = next((m for m in _NOME_E_NUMERO.finditer(str(t)) if not any(m.start() < e['onde'][1] and e['onde'][0] < m.end() for e in E)), None)
    return 'a Bíblia não tem o livro “%s”' % m.group(1) if m else ''
