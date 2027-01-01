import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A BÍBLIA DA ELIA (o esboço aprovado pelo dono 25/12 05:11 · 14:53 "pode implementar tudo" — work/esbocos/elia/PLANO.md, partes 1 e 2): a fonte
# dela, e o que ela nunca faz — escrever um versículo de memória. O texto (robos/elia/biblia: a Bíblia Livre e, em espanhol, a Reina-Valera de 1909) é lido
# uma vez e guardado na memória. O que mora aqui:
#   O ENDEREÇO   enderecos(frase) — como a gente escreve e fala ("Rm 3.31" · "romanos 3 31" · "primeira coríntios treze quatro" · "o versículo 29",
#                no trecho aberto), em português e espanhol, um versículo ou um trecho curto; o que não existe volta dizendo POR QUÊ
#   O TEXTO      versiculo('Romanos 13:10') → {'r', 't'}, em português ou em espanhol (TRADUCAO) · vizinho(r, 1 | -1) · capitulo(livro, n)
#   A BUSCA      procura(um pedaço lembrado) → os versículos, o melhor primeiro, mesmo com palavras trocadas · sabe(o assunto) → as linhas das aulas da
#                Bíblia que falam daquilo (escola/intelecto: o mapa dos capítulos e as outras — lidas de lá, nunca copiadas)
#   A MESA       LEITURA = o que o Intelecto anota a mais ao ler (em que língua ele quer os versículos) · FAZ = a situação que ele leu → o que a fonte faz · pecas(…) → o que ela
#                responde (memoria/bibliotecaria.para_montar). Quem entende é ele; aqui nenhuma palavra adivinha o que o dono quer · mostra(frase,
#                aula) → o que a fonte tem para uma fala que subiu à cabeça (central/ponte_stella)
#   A AULA       aula('rm-3-27') → a aula do dono (robos/elia/aulas) aberta na tela dele
#   A TRAVA      trava(fala, pergunta) — quem escreve (o Intelecto e a cabeça) põe só a marca VERSICULO{Romanos 13:10}; o versículo escrito vira a marca do
#                certo, o que não está no texto não sai · baloes(fala) → os balões do app: o texto, o cartão do versículo, a pergunta que continua no ar
# Na mão:  python3 work/stella/cerebro/fonte/biblia.py "<um endereço, um pedaço lembrado ou um assunto>"
import re, glob, json, math, os, random, time, functools, collections, unicodedata
import personalidade
from intelecto import lista, lingua   # as palavras de uma frase e a língua dela: a porta de ler, uma só

TRECHO = 12   # quantos versículos cabem numa marca (as aulas têm de 5 a 12)


# ── O TEXTO ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
TRADUCAO = {'pt': ('livre.txt', 'Bíblia Livre'), 'es': ('reina-valera.txt', 'Reina-Valera 1909')}   # O TEXTO DE CADA LÍNGUA (dono 08/12: a Almeida e a Reina-Valera). O endereço é um só, com o nome do livro em português; em espanhol muda o que se mostra


@functools.lru_cache(maxsize=2)
def _abre(lg):
    B = {}
    for l in open(casa.robo('elia', 'biblia', TRADUCAO[lg][0]), encoding='utf-8'):
        r, _, t = l.rstrip('\n').partition('\t'); nome, _, cv = r.rpartition(' '); c, _, v = cv.partition(':')
        B.setdefault(nome, {}).setdefault(int(c), {})[int(v)] = t.strip()
    return B


@functools.lru_cache(maxsize=2)
def _livro(lg='pt'):
    """o texto inteiro, na língua → {o livro: {o capítulo: {o versículo: o texto}}}, na ordem do arquivo (o versículo 0 é o título do salmo)"""
    return _abre('pt') if lg == 'pt' else dict(zip(_abre('pt'), _abre(lg).values()))   # os mesmos 66 livros, na mesma ordem


def _nome(livro, lg): return livro if lg == 'pt' else dict(zip(_abre('pt'), _abre(lg)))[livro]
@functools.lru_cache(maxsize=1)
def _so_em_espanhol(): N = lambda lg: {casa.sem_acento(n.split()[-1]).lower() for n in _abre(lg)}; return N('es') - N('pt')   # Juan, Mateo, Hechos…


def lingua_de(*frases):
    """a língua da 1ª frase que tiver marca de uma ("muéstrame Juan 14:6": o nome do livro já diz)"""
    for f in frases:
        t = MARCA.sub(' ', str(f or '')); lg = lingua(t) or ('es' if _so_em_espanhol() & set(_tudo(t)) else None)
        if lg: return lg
    return 'pt'


def _r(livro, cap, de=None, ate=None): return livro + ' %d' % cap + (':%d' % de if de else '') + ('-%d' % ate if ate and ate != de else '')


def capitulo(livro, cap): return [(_r(livro, cap, v), t) for v, t in _livro().get(livro, {}).get(cap, {}).items() if v and t]


def _aspas(t):
    """as aspas que abrem num versículo e fecham noutro: a que sobra sai (o cartão mostra só este)"""
    out, abre = [], []
    for c in t:
        if c == '“': abre.append(len(out))
        elif c == '”':
            if not abre: continue
            abre.pop()
        out.append(c)
    return ''.join(c for i, c in enumerate(out) if i not in abre)


def versiculo(r, lg='pt'):
    """o texto de um endereço (um versículo ou um trecho curto) → {'r', 't'}, ou None (não existe, ou é o capítulo inteiro). lg='es' → o da Reina-Valera, com o nome
    do livro em espanhol e a tradução ('de': o app a escreve no cartão; sem ela, é a Bíblia Livre)"""
    e = next(iter(enderecos(r)), None) if isinstance(r, str) else r
    if not e or e['porque'] or not e['de']: return None
    V = _livro(lg)[e['livro']].get(e['cap'], {}); t = _aspas(' '.join(V[v] for v in range(e['de'], e['ate'] + 1) if V.get(v)))
    if lg == 'pt': return {'r': e['r'], 't': t}
    return {'r': _nome(e['livro'], lg) + e['r'][len(e['livro']):], 't': t, 'de': TRADUCAO[lg][1]} if t else versiculo(e)   # (uns poucos capítulos têm um versículo a menos em espanhol)


def vizinho(r, passo):
    """o versículo que vem depois (1) ou antes (-1) de um endereço, na ordem do livro → o endereço, ou None (o começo ou o fim do livro)"""
    e = next(iter(enderecos(r)), None)
    if not e or e['porque'] or not e['de']: return None
    L = [(c, v) for c, V in _livro()[e['livro']].items() for v in V if v and V[v]]
    i = L.index((e['cap'], e['ate'] if passo > 0 else e['de'])) + passo
    return _r(e['livro'], *L[i]) if 0 <= i < len(L) else None


# ── O ENDEREÇO, COMO A GENTE ESCREVE E FALA ─────────────────────────────────────────────────────────────────────────────────────────
# O nome no arquivo → como se escreve e se abrevia, em português e espanhol, sem acento ('#' = o número que vem antes: 1 Coríntios)
_NOMES = {'Gênesis': 'gn gen genesis', 'Êxodo': 'ex exo exodo', 'Levítico': 'lv lev levitico', 'Números': 'nm num numeros', 'Deuteronômio': 'dt deu deut deuteronomio',
          'Josué': 'js jos josue', 'Juízes': 'jz jue juizes jueces', 'Rute': 'rt rut rute', '# Samuel': 'sm sam samuel', '# Reis': 'rs reis reyes', '# Crônicas': 'cr cro cron cronicas',
          'Esdras': 'ed esd esdras', 'Neemias': 'ne neh neemias nehemias', 'Ester': 'et est ester', 'Jó': 'job', 'Salmos': 'sl sal salmo salmos', 'Provérbios': 'pv pr prov proverbio proverbios',
          'Eclesiastes': 'ec ecl eclesiastes', 'Cantares': 'ct cnt cantares|cantico dos canticos|cantar de los cantares', 'Isaías': 'is isa isaias', 'Jeremias': 'jr jer jeremias',
          'Lamentações': 'lm lam lamentacoes lamentaciones', 'Ezequiel': 'ez eze ezequiel', 'Daniel': 'dn dan daniel', 'Oseias': 'os oseias oseas', 'Joel': 'jl joel', 'Amós': 'am amos',
          'Obadias': 'ob abd obadias abdias', 'Jonas': 'jn jon jonas', 'Miqueias': 'mq miq miqueias miqueas', 'Naum': 'na nah naum nahum', 'Habacuque': 'hc hab habacuque habacuc',
          'Sofonias': 'sf sof sofonias', 'Ageu': 'ag hag ageu hageo', 'Zacarias': 'zc zac zacarias', 'Malaquias': 'ml mal malaquias', 'Mateus': 'mt mat mateus mateo', 'Marcos': 'mc mr marcos',
          'Lucas': 'lc luc lucas', 'João': 'jo joao juan', 'Atos': 'at atos hch hechos', 'Romanos': 'rm ro rom romanos', '# Coríntios': 'co cor corintios', 'Gálatas': 'gl gal galatas',
          'Efésios': 'ef efe efesios', 'Filipenses': 'fp fl flp fil filipenses', 'Colossenses': 'cl col colossenses colosenses', '# Tessalonicenses': 'ts tes tessalonicenses tesalonicenses',
          '# Timóteo': 'tm tim ti timoteo', 'Tito': 'tt tit tito', 'Filemom': 'fm flm filemom filemon', 'Hebreus': 'hb heb hebreus hebreos', 'Tiago': 'tg stg tiago santiago',
          '# Pedro': 'pe ped pd pedro', '# João': 'jo joao jn juan', 'Judas': 'jd jud judas', 'Apocalipse': 'ap apo apoc apocalipse apocalipsis'}
_DE_OUTRA = ('tobias', 'judite', 'judit', 'sabedoria', 'sabiduria', 'eclesiastico', 'baruque', 'baruc', 'macabeus', 'macabeos')   # os sete a mais da Bíblia católica (73 livros; a daqui tem 66)
_SO_COM_DOIS_PONTOS = {'os', 'na', 'ap', 'ex', 'mal', 'am', 'ob', 'co', 'ti', 'pe'}   # também são palavras da língua ("os 4 evangelhos", "na 1ª carta"): só valem escritas com 3:16
_ORDEM = {'1': 1, 'i': 1, 'primeir': 1, 'primer': 1, '2': 2, 'ii': 2, 'segund': 2, '3': 3, 'iii': 3, 'terceir': 3, 'tercer': 3}


@functools.lru_cache(maxsize=1)
def _molde():
    """as expressões que leem um endereço → (os números por extenso, a escrita → os nomes, e os moldes: o livro, o que vem depois dele, o que vem antes, o que é do trecho aberto)"""
    sys.path.append(casa.cerebro('voz', 'conferencia')); import dito   # os números por extenso são os da Voz (dito.numero), nas duas línguas
    N = {casa.sem_acento(dito.numero(n, lg)): n for lg in ('es', 'pt') for n in range(1, 177)}; N['catorze'] = 14
    de = {}
    for nome, escritas in _NOMES.items():
        for x in re.split(r'[|]| (?=\S+$)| ', escritas) if '|' not in escritas else escritas.replace(' ', '|', 2).split('|'): de.setdefault(x, []).append(nome)
    ou = lambda L: '|'.join(sorted(map(re.escape, L), key=len, reverse=True))
    n = r'(\d{1,3}(?!\d)|(?:%s)(?![a-z]))' % ou(N)
    cap, ver = r'(?:capitulos?|cap\.?)', r'(?:versiculos?|versos?|vers\.?|vv?\.?)'
    ate = r'(?:\s*(-|–|—|\b(?:ao|ate o|ate|al|a|hasta el|hasta|e o|e|y el|y)\b)\s*%s(?!\s*:\s*\d))?' % n
    liga = r'(?:(?:carta|epistola|livro|libro|de|do|da|a|aos|as|los|las|la|el|al|sao|san|paulo|pablo)\s+)'
    livro = (r'(?:(?<![\w:.])(?<!capitulo )(?<!versiculo )(?:([123]|i{1,3})\s*(?:[aoªº°]\.?\s*%s{0,6}|(?:carta|epistola|livro|libro)\s+%s{0,5})?|(primeir[ao]|primera?|segund[ao]|terceir[ao]|tercera?)\s+%s{0,6}))?'
             r'(?<![a-z])(%s)(?![a-z])\.?(?:\s+(?:dos apostolos|de los apostoles))?' % (liga, liga, liga, ou(de)))
    return N, de, {k: re.compile(v) for k, v in {
        'livro': livro,
        'cap': r'[\s,]*(?:de\s+)?(%s\s*)?%s' % (cap, n),                                                                             # … 3 · … capítulo três
        'ver': r'(\s*[:.,;]\s*(?:%s\s*)?|[\s,]*(?:(?:no|do|del|e o|y el|en el|o|el)\s+)?%s\s*|\s+)%s%s' % (ver, ver, n, ate),       # :31 · versículo 31 · trinta e um · 27 a 31
        'antes': r'(?:%s\s*%s%s\s*,?\s*(?:do|de|del)?\s*)?%s\s*%s\s*,?\s*(?:de|do|da|del)\s+(?:(?:livro|libro|evangelho|evangelio|carta)\s+(?:de|do|da|a|aos)\s+)?$' % (ver, n, ate, cap, n),   # (versículo 16 do) capítulo 3 de …
        'aqui': r'(?<![a-z])(?:%s\s*%s(?:[\s,]*(?:(?:no|do|o|el)\s+)?%s\s*%s%s)?|%s\s*%s%s)' % (cap, n, ver, n, ate, ver, n, ate)}.items()}   # o versículo 29 · o capítulo 4, versículo 3


_CONTADO = re.compile(r'\s*(?:vezes|veces|dias?|horas?|minutos?|anos?|capitulos|versiculos|reais|mil|%|\w*feira)')   # "Romanos 3 vezes": o número é de outra coisa


def enderecos(frase, aberto=None):
    """OS ENDEREÇOS DITOS NUMA FRASE, na ordem → [{'r', 'livro', 'cap', 'de', 'ate' (None: o capítulo inteiro), 'porque' ('' = existe), 'perto', 'onde': (começo, fim)}].
    aberto = o endereço do que está aberto (o trecho da aula, o versículo mostrado antes): "o versículo 29" e "o capítulo 4" são dele. O que não existe volta
    com o motivo ("Romanos termina no capítulo 16") e o mais perto que existe ('perto')."""
    t = unicodedata.normalize('NFC', str(frase or '')); s = casa.sem_acento(t).lower()   # letra por letra: as posições são as da frase
    if len(s) != len(t): t = s
    N, de, M = _molde(); num = lambda x: None if not x else int(x) if x.isdigit() else N[x]; out = []
    def trecho(a, liga, b): return a, (b if a and b and b > a and (liga not in ('e', 'y', 'e o', 'y el') or b == a + 1) else a)
    onde = 0
    while True:
        m = M['livro'].search(s, onde)
        if not m: break
        onde = m.end(); o, x = m.group(1) or m.group(2), m.group(3); o = next((v for k, v in _ORDEM.items() if o == k or len(k) > 3 and str(o).startswith(k)), None)
        if o and '#' not in ''.join(de[x]) or (o == 2 and s[:m.start()].rstrip().endswith(('evangelho', 'evangelio'))): o = None   # "li 1 Romanos 3" · "o evangelho segundo João"
        nomes = ['Jó'] if x == 'jo' and t[m.start(3) + 1] in 'óÓ' else [k for k in de[x] if ('#' in k) == bool(o)] or de[x]   # Jó com acento é Jó; "Jo" é João
        L, i0 = nomes[0].replace('#', str(o or 1)), m.start() if o else m.start(3)
        c = M['cap'].match(s, m.end()); v = c and M['ver'].match(s, c.end())
        if v and _CONTADO.match(s, v.end()): v = None
        if c and (_CONTADO.match(s, c.end()) and not v or (c.group(2) in ('um', 'uno', 'dos') and not (c.group(1) or v or not s[c.end():].strip(' .?!')))): c = v = None   # "Marcos, um abraço" · "Atos dos…"
        if c and x in _SO_COM_DOIS_PONTOS and not (v and c.group(2).isdigit() and v.group(1).strip() in (':', '.', ',')): c = v = None
        if c: cap, (a, b), fim = num(c.group(2)), trecho(num(v.group(2)), v.group(3), num(v.group(4))) if v else (None, None), (v or c).end()
        else:
            c = M['antes'].search(s, 0, i0) if x not in _SO_COM_DOIS_PONTOS else None
            if not c: continue
            v = M['ver'].match(s, m.end()) if not c.group(1) else None; g = (c.group(1), c.group(2), c.group(3)) if c.group(1) else (v.group(2), v.group(3), v.group(4)) if v else (None,) * 3
            cap, (a, b), fim, i0 = num(c.group(4)), trecho(num(g[0]), g[1], num(g[2])), (v or m).end(), c.start()
        if x == 'jn' and not o and not _existe('Jonas', cap, a, b)[0]: L = 'João'   # em espanhol, Jn é Juan
        onde = fim; out.append(_endereco(L, cap, a, b, (i0, fim)))
    ab = next(iter(enderecos(aberto)), None) if aberto else None
    for m in M['aqui'].finditer(s) if ab and ab['cap'] else ():
        if any(m.start() < e['onde'][1] and e['onde'][0] < m.end() for e in out) or _CONTADO.match(s, m.end()): continue
        g = m.groups(); a, b = trecho(num(g[1] or g[4]), g[2] or g[5], num(g[3] or g[6])); out.append(_endereco(ab['livro'], num(g[0]) or ab['cap'], a, b, m.span()))
    for m in re.finditer(r'(?<![a-z])(?:[12]\s*)?(%s)(?![a-z])\s*\d{1,3}(?:\s*[:.,]\s*\d{1,3})?' % '|'.join(_DE_OUTRA), s):
        out.append({'r': t[m.start():m.end()].strip(), 'livro': None, 'cap': None, 'de': None, 'ate': None, 'perto': None, 'onde': m.span(),
                    'porque': '%s é um dos sete livros a mais da Bíblia católica, que tem 73; a que a gente lê aqui tem 66' % m.group(1).capitalize()})
    return sorted(out, key=lambda e: e['onde'])


_NOME_E_NUMERO = re.compile(r'(?<![\w:])(?!(?:Segunda|Terça|Quarta|Quinta|Sexta|Sábado|Domingo|Hoje|Amanhã|Ontem|Lunes|Martes|Miércoles|Jueves|Viernes|Hoy|Mañana)\b)([A-ZÀ-Ý][a-zà-ÿ]{3,})\s+\d{1,3}:\d{1,3}(?![\d:])')
def _outro_livro(t):
    """"Hezequias 3:2": tem cara de endereço, e a Bíblia não tem esse livro → o porquê, ou '' (os dias da semana antes de uma hora não contam: "Domingo 10:30")"""
    E = enderecos(t); m = next((m for m in _NOME_E_NUMERO.finditer(str(t)) if not any(m.start() < e['onde'][1] and e['onde'][0] < m.end() for e in E)), None)
    return 'a Bíblia não tem o livro “%s”' % m.group(1) if m else ''


def _existe(livro, cap, de=None, ate=None):
    """(existe?, por que não, o mais perto que existe)"""
    C = _livro()[livro]
    if cap not in C: return False, '%s termina no capítulo %d' % (livro, len(C)) if cap else 'os capítulos começam no 1', _r(livro, len(C), de if de and C[len(C)].get(de) else None)
    u = max(C[cap])
    if de and ate > u: return False, '%s %d termina no versículo %d' % (livro, cap, u), _r(livro, cap, u)
    if de and not C[cap].get(de): return False, 'os manuscritos mais antigos não têm %s %d:%d, e a Bíblia Livre o deixa vazio' % (livro, cap, de), _r(livro, cap, de + 1)
    return True, '', None


def _endereco(livro, cap, de, ate, onde):
    if len(_livro()[livro]) == 1 and not de and cap > 1: cap, de, ate = 1, cap, cap   # os de um capítulo só: "Judas 3" é o versículo 3
    todo = _r(livro, cap, de, ate)
    if de: ate = min(ate, de + TRECHO - 1)
    ok, porque, perto = _existe(livro, cap, de, ate)
    return {'r': _r(livro, cap, de, ate), 'todo': todo, 'livro': livro, 'cap': cap, 'de': de, 'ate': ate, 'porque': porque, 'perto': perto, 'onde': onde}


def _palavras(t):
    """as palavras de uma frase, na ordem (a porta de todos: lista), com as que ela deixa de fora e que na Bíblia são nome ou assunto: as de duas letras (Jó, Ló, fé, Ur…); e Elias e Judas inteiros:
    sem o "s" eles são a Elia e Judá"""
    return [w for i, x in enumerate(re.split(r'(?<![-\w])([jl]ó|fé|p[éó]|lã|ur|elias|judas)(?!\w)', str(t or ''), flags=re.I)) for w in ([casa.sem_acento(x).lower()] if i % 2 else lista(x))]


# ── A BUSCA ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
# Um pedaço lembrado nunca vem com as palavras certas ("tudo posso naquele que me fortalece" está escrito "Posso todas as coisas em Cristo que me
# fortalece"). A nota de um texto (0 a 1) = quanto do pedaço está nele × quanto está NA MESMA ORDEM: cada palavra pesa o quanto é rara, e a mesma
# palavra dita de outra forma ("ajudarei" · "ajudo") vale um pouco menos. A mesma conta procura nas linhas das aulas.
CERTO, PARECE, FAMOSA, ASSUNTO, HISTORIA, FOLGA = 0.8, 0.45, 0.7, 0.75, 0.55, 0.09   # daqui para cima é aquele (ou quase igual) · parecido · é a frase famosa (como o povo diz) · a linha da aula fala disso · a aula conta isso · e com essa vantagem sobre a do segundo capítulo é ela, sem dúvida
TETO, DESCONHECIDA = 6.0, 4.5   # o peso da palavra rara, e o da que o texto não tem: a de outra tradução ("verbo", "elevo") não apaga o resto da frase
_PEDE = set('versiculo verso biblia biblico biblica escritura escrito passagem trecho texto frase ditado livro capitulo palavra qual quai cual onde donde aquele aquela aquel aquella parecido lembra lembro esqueci procura '
            'procurar acha achar encontra encontrar mostra mostrar muestra sabe saber quero quer quiero elia diz dizia dice decia fala falava habla falar sobre existe significa explica explicar gostaria '
            'quem quien foi fue era eram foram conta contar cuenta historia escrita escreveu escreveram lingua idioma original'.split())   # o que se diz para perguntar, e não é do texto
_ACEITA = _PEDE | set('vamo bora dale ler leer repete repite repetir pergunta pregunta prefiro prefiero escolhe escolher escolha elige elija elegir elijame sim mim pode puede'.split())   # e o que se diz para aceitar, repetir ou deixar que ela escolha: não é assunto
_LIGA = set('a o e as os um uma el la los las un una y es de do da del em na no en que como se me esta ta fica tem tiene sale sai isso isto essa esse esta este eso esto so mesmo sera por favor'.split())   # e as palavras pequenas em volta
_tudo = lambda t: re.findall(r'[a-z0-9]+', casa.sem_acento(str(t or '')).lower())   # todas as palavras, também as que ligam: a ordem se mede com elas


def _em_ordem(A, B):
    """(quantas palavras de A aparecem em B na mesma ordem, o maior pedaço seguido)"""
    L, J, maior = [0] * (len(B) + 1), [0] * (len(B) + 1), 0
    for a in A:
        l, j = [0], [0]
        for k, b in enumerate(B):
            l.append(L[k] + 1 if a == b else max(L[k + 1], l[k])); j.append(J[k] + 1 if a == b else 0)
        L, J = l, j; maior = max(maior, max(j))
    return L[-1], maior


_FINS = set('''a o e i u r m l ar er ir or ei eu iu ou ai ia ava iam avam aria eria iria ado ada ido ida ando endo indo am em aram eram iram ara era ira asse esse isse assem essem issem amo emo imo arei erei irei
arao erao irao aste este iste arem erem irem armo ermo irmo do da ndo ram ria va sse ste mo ro rem rei rao cao coe sao soe mento mente dor dora ade dade eza oso osa ico ica inho inha zinho zinha ito ita re vel vei
nte ncia'''.split())   # os fins de palavra: o que muda de uma forma para a outra
def _fim(w, j): return w[j:] in _FINS or not w[j:] and w[-1] not in 'aeiou'   # ("mago" tem fim, o "o": a raiz dele é "mag")


@functools.lru_cache(maxsize=1)
def _nomes():
    """os nomes de gente e de lugar: as palavras que a Bíblia só escreve com maiúscula, também no meio da frase"""
    G, P = collections.Counter(), collections.Counter()
    for C in _livro('pt').values():
        for V in C.values():
            for t in V.values():
                for m in re.finditer(r'(?<=[a-zà-ÿ,;] )[A-Za-zÀ-ÿ]+', t or ''): (G if m.group()[0].isupper() else P).update(_palavras(m.group()))
    return {w for w in G if G[w] >= 8 * P[w]} - {'deu', 'senhor'}


class _Indice:
    """textos com nome, prontos para achar por palavras: L = [(o nome, o texto)] · P = as palavras de cada texto, quando quem chama já as leu"""
    def __init__(s, L, P=None):
        s.L = L; s.onde, s.raiz = {}, {}
        for i, (_, t) in enumerate(L):
            for w in P[i] if P else set(lista(t)): s.onde.setdefault(w, []).append(i)
        for w in s.onde: s.raiz.setdefault(w[:4], []).append(w)

    def formas(s, w, raiz=False):
        """a palavra e as outras formas dela nos textos → {a palavra do texto: quanto vale}. raiz=True: só as da mesma raiz ("perdoar" · "perdoou"), e o nome de gente ou de lugar é só ele mesmo ("Pedro"
        não é "pedra", nem "magoou" é "magos"): um pedaço lembrado tem a ordem das palavras para conferir, e a pergunta de uma história não"""
        F = {w: 1.0} if w in s.onde else {}
        for v in s.raiz.get(w[:4], ()) if len(w) >= 4 and not (raiz and w in _nomes()) else ():
            k = len(os.path.commonprefix((w, v))); x = k / max(len(w), len(v))
            if v != w and x >= 0.5 and max(len(w), len(v)) - k <= 6 and (not raiz or v not in _nomes() and any(_fim(w, j) and _fim(v, j) for j in range(k, 3, -1))): F[v] = 0.55 + 0.35 * x
        return F

    def regua(s, frase, ordem=True):
        """a frase pronta para medir → (as formas de cada palavra dela, o peso de cada uma, a conta: um texto → a nota). ordem=False: um assunto, e não um
        pedaço lembrado — só quanto dele está no texto"""
        F = {w: s.formas(w) for w in lista(frase) if w not in _PEDE}
        P = {w: min(TETO, math.log(1 + len(s.L) / (1 + len(s.onde[max(f, key=f.get)])))) if f else DESCONHECIDA for w, f in F.items()}; tudo = sum(P.values())
        volta = {v: w for w, f in F.items() for v in f}; palavras_ = lambda t: [volta.get(w, volta.get(w[:-1], w) if w.endswith('s') else w) for w in _tudo(t)]
        A = [w for w in palavras_(frase) if w not in _PEDE]
        def mede(t):
            T = set(lista(t)); B = palavras_(t); segue, junto = _em_ordem(A, B) if ordem else (len(A), len(A))
            cobre = sum(P[w] * max((x for v, x in f.items() if v in T), default=0) for w, f in F.items()) / tudo
            return round(min(1, cobre * (0.4 + (0.45 * segue + 0.15 * junto) / len(A)) + 0.01 * min(1, len(A) / len(B))), 3)   # quanto está nele · na mesma ordem · tudo junto · e, no empate, o texto mais curto
        return F, P, mede

    def acha(s, frase, n=3, minimo=2, ordem=True):
        """→ [(a nota, o nome, o texto)], a melhor primeiro. minimo = quantas palavras que dizem alguma coisa a frase precisa ter"""
        F, P, mede = s.regua(frase, ordem); tem = {}
        if len(F) < minimo: return []
        for w, f in F.items():
            for v, x in f.items():
                for i in s.onde[v]: d = tem.setdefault(i, {}); d[w] = max(x, d.get(w, 0))
        C = sorted(((sum(P[w] * x for w, x in d.items()) / sum(P.values()), -i) for i, d in tem.items()), reverse=True)[:60]
        return [(x, *s.L[-i]) for x, i in sorted(((mede(s.L[-i][1]), i) for c, i in C if c >= 0.25), reverse=True)[:n]]


@functools.lru_cache(maxsize=2)
def _versiculos(lg='pt'): return _Indice([(_r(l, c, v), t) for l, C in _livro(lg).items() for c, V in C.items() for v, t in V.items() if v and t])


def _miolo(frase):
    """o que ele lembra, sem o que se diz para perguntar: o que está entre aspas; senão a frase sem as pontas de pergunta ("como é aquele que diz que …" ·
    "…, em que versículo está?")"""
    f = str(frase or ''); q = re.findall(r'[“"«]([^”"»]{6,})[”"»]', f)
    if q: return max(q, key=len)
    T = [(m.group(), *m.span()) for m in re.finditer(r'[a-z0-9]+', casa.sem_acento(f).lower())]; de, ate = 0, len(T)
    while de < ate and T[de][0] in _PEDE | _LIGA: de += 1
    while ate > de and T[ate - 1][0] in _PEDE | _LIGA: ate -= 1
    if not any(w in _PEDE for w, _, _ in T[:de]): de = 0   # sem palavra de pergunta, a ponta é do texto ("o SENHOR é meu pastor")
    if not any(w in _PEDE for w, _, _ in T[ate:]): ate = len(T)
    return f[T[de][1]:T[ate - 1][2]] if de < ate and len(f) == len(casa.sem_acento(f)) else f


@functools.lru_cache(maxsize=1)
def _povo():
    """COMO O POVO DIZ (robos/elia/biblia/como-o-povo-diz.txt) → (as frases, num índice; {a frase: (o endereço, o que ela é, o que a Elia acrescenta)}): 'NÃO ESTÁ' =
    um ditado, que não é da Bíblia · 'ESTÁ' = uma frase famosa, que a Bíblia Livre diz com outras palavras · 'PASSAGEM' = o nome que o povo dá a uma história"""
    D, tipo = {}, ''
    for l in open(casa.robo('elia', 'biblia', 'como-o-povo-diz.txt'), encoding='utf-8'):
        if l.startswith('=='): tipo = re.match(r'== ([^:,]+)', l).group(1)
        elif l.strip() and not l.startswith('#') and not tipo.startswith('PARA A HORA'):
            r, F, *mais = l.rstrip('\n').split('\t')
            for f in F.split(' · '): D[f] = (r, tipo, ' '.join(mais).strip())
    return _Indice([(f, f) for f in D]), D


@functools.lru_cache(maxsize=1)
def _horas():
    """PARA A HORA que ele vive (a última parte do mesmo arquivo) → {uma palavra dele: (o tema, os endereços)}; 'qualquer' = quando ele não diz para quê"""
    H, vale = {}, False
    for l in open(casa.robo('elia', 'biblia', 'como-o-povo-diz.txt'), encoding='utf-8'):
        if l.startswith('=='): vale = l.startswith('== PARA A HORA')
        elif vale and l.strip():
            T, R = l.rstrip('\n').split('\t'); T = T.split(' · ')
            for t in T: H.setdefault(casa.sem_acento(t).lower(), (T[0], R.split(' · ')))
    return H


def para_a_hora(frases, ditos=()):
    """o versículo que serve para o que ele vive: o tema está na 1ª das frases que tiver um (a de agora, o que o Intelecto entendeu, as de antes) → (o tema, os
    endereços, sem os que já saíram nesta conversa: ditos)"""
    H = _horas(); h = next((H[w] for f in frases for w in _tudo(f) if w in H and H[w][0] != 'qualquer'), H['qualquer'])
    return h[0], [r for r in h[1] if r not in ditos] or h[1]


@functools.lru_cache(maxsize=512)
def _dito(frase):
    """a frase famosa que é esta → (a nota, o endereço, o que ela é, o que a Elia acrescenta), ou None. As duas têm de se cobrir ("o amor" não é "Deus é amor")"""
    I, D = _povo(); f = _miolo(frase); w = {v for x in I.regua(f)[0].values() for v in x}
    for x, d, _ in I.acha(f, 5, minimo=1):
        W = set(lista(d)); parte = len(W & w) / max(1, len(W))
        if x >= FAMOSA and (parte >= 0.6 or parte >= 0.4 and len(set(lista(f))) >= 3): return (x, *D[d])
    return None


@functools.lru_cache(maxsize=512)
def procura(pedaco, n=3):
    """UM PEDAÇO LEMBRADO, mesmo com palavras trocadas ou de outra tradução → ((a nota de 0 a 1, o endereço, o texto), …), o melhor primeiro (CERTO: é
    aquele · PARECE: é parecido). O pedaço que passa de um versículo para o seguinte volta como o trecho dos dois."""
    lg = lingua_de(pedaco); f = _miolo(pedaco); I = _versiculos(lg); R = I.acha(f, n); d = _dito(pedaco)
    if R and R[0][0] < 0.9 and len(_tudo(f)) > 8:
        mede = I.regua(f)[2]; alto = R[0][0] + 0.1
        for _, r, _ in list(R):
            for a, b in ((r, vizinho(r, 1)), (vizinho(r, -1), r)):
                v = a and b and a.split(':')[0] == b.split(':')[0] and versiculo(a + '-' + b.split(':')[1], lg)
                if v and mede(v['t']) > alto: R.append((mede(v['t']), a + '-' + b.split(':')[1], v['t']))
    if d and d[2] != 'NÃO ESTÁ': R = [x for x in R if x[1] != d[1]] + [(max([d[0]] + [x[0] for x in R if x[1] == d[1]]), d[1], versiculo(d[1], lg)['t'])]
    return tuple(sorted(dict.fromkeys(R), reverse=True)[:n])


def ditado(frase):
    """a frase é um DITADO DO POVO, que não está na Bíblia? → (o endereço do que está escrito de mais parecido, o que ela acrescenta), ou None"""
    d = _dito(frase); v = procura(frase, 1) if d and d[2] == 'NÃO ESTÁ' else ()
    return (d[1], d[3]) if d and d[2] == 'NÃO ESTÁ' and not (v and v[0][0] > d[0]) else None


DICIONARIO = re.compile('quem-e-quem|as-palavras|os-lugares|o-mundo|de-onde-veio')   # as aulas que explicam gente, lugares e palavras, um por linha
@functools.lru_cache(maxsize=1)
def _linhas():
    """as linhas das AULAS DA BÍBLIA que a Stella já aprendeu (escola/intelecto/base: "o mapa da Bíblia" e "conhecer a Bíblia"), lidas de lá: cada uma com o
    nome do que explica — o capítulo ('Rute 2') ou a palavra, a pessoa, o lugar ('GRAÇA') → (as linhas, num índice; as que explicam a pessoa, o lugar, a palavra ou o livro do nome:
    [(as palavras do nome, as que são só dela — "SIMÃO", e não "CIRENE" —, é o livro?, o nome, a linha)])"""
    L, V, livros = [], [], {n.upper() for n in _livro()}
    for arq in sorted(glob.glob(casa.escola('intelecto', 'base', '*biblia', '*.json'))):
        livro = None; de = len(L); dic = DICIONARIO.search(os.path.basename(arq))
        for i, l in enumerate(json.load(open(arq, encoding='utf-8'))['livro'].splitlines()):
            m = re.match(r'(?:- )?(\d{1,3})[.:] (.+)|- ([^:]{2,70}): (.+)', l.strip())
            if m and m.group(1) and livro: L.append((livro + ' ' + m.group(1), m.group(2)))
            elif m: c, _, r = (m.group(2) or m.group(3) + ': ' + m.group(4)).partition(': '); L += [(c, r)] if r and re.search(r'[^\W\d]{2}', c[:70]) else []
            elif l.strip() and (i == 0 or l.isupper()):   # o título da aula, ou o de um livro dentro dela: as linhas com número, daqui em diante, são os capítulos dele
                X = {e['livro'] for x in _molde()[2]['livro'].finditer(casa.sem_acento(l).lower()) for e in enderecos(l[x.start():x.end()] + ' 1')}
                livro = X.pop() if len(X) == 1 else None if X else livro
        V += [({*_palavras(c)}, {*_palavras(re.split(' (?:de|do|da|dos|das) ', c, flags=re.I)[0])}, not dic, c, c + ': ' + r) for c, r in L[de:] if dic or c in livros]
    return _Indice([(c, c + ': ' + r) for c, r in L]), V


@functools.lru_cache(maxsize=256)
def sabe(assunto, n=3):
    """O QUE AS AULAS DA BÍBLIA DIZEM DE UM ASSUNTO ("o que é graça?" · "quem foi Barnabé?" · "onde fala de Davi e Golias?") → [(a nota, o nome, a linha)], a
    melhor primeiro. A que EXPLICA o que ele perguntou, pelo nome, tem nota maior que 1: o nome todo ("João Batista") antes do que só começa igual ("Judas": o Iscariotes), e a pessoa antes do livro com
    o nome dela. Sem essa, as que o mencionam."""
    f = _miolo(assunto); I, V = _linhas(); w = {*_palavras(f)} - _PEDE
    R = [(2 - 0.3 * (w != N) - 0.4 * livro, c, x) for N, dela, livro, c, x in V if w and (w == N or w <= dela and w <= _nomes())]
    M = [(1.1, c, x) for N, dela, _, c, x in V if w and w <= dela] + [(x if len(w) > 1 else min(x, 0.99), c, r) for x, c, r in I.acha(f, 30, minimo=1, ordem=False) if x >= ASSUNTO]   # "a arca": a da aliança · uma palavra só, no meio de uma linha que fala de outra coisa, ainda não é a resposta
    return sorted(R, key=lambda x: -x[0])[:n] or sorted(M, key=lambda x: (-x[0], len(x[2])))[:n]


# ── AS MARCAS, E A AULA ABERTA ───────────────────────────────────────────────────────────────────────────────────────────────────────
# Quem escreve a fala não escreve versículo: escreve VERSICULO{Romanos 13:10}. E, na aula, PERGUNTA{rm-3-27} no fim da fala = a dele não foi a resposta
# (não entendeu, perguntou outra coisa, mudou de assunto): a pergunta de hoje continua no ar, e o app não a guarda no caderno. As duas saem do texto em baloes().
# Na fala em espanhol a marca leva a língua, para o cartão sair na Reina-Valera: VERSICULO{Romanos 13:10 · es} (quem a põe é a trava).
# BIBLIA{es} · BIBLIA{pt} = ele pediu os versículos nessa língua: o app guarda a escolha (S.elia.biblia) e a manda em cada pedido (dados.biblia).
MARCA, NO_AR, NA_LINGUA = re.compile(r'VERS[IÍ]CULO\s*\{([^{}]*)\}', re.I), re.compile(r'\s*PERGUNTA\s*\{([^{}]*)\}', re.I), re.compile(r'\s*BIBLIA\{(es|pt)\}')
Mesa = collections.namedtuple('Mesa', 'situacao falas saber certa')   # a situação · as falas prontas · o saber [(o nome, [as peças])] · a 1ª fala responde sozinha?
ORAR, EXPLICAR = 'orar com ele agora, em poucas frases simples como estas, pelo que ele pediu', 'explicar o versículo'
DA_HISTORIA = 'responder o que ele pergunta desta história com o que está escrito nela: primeiro a resposta, com a marca do versículo que a diz, copiada como está; depois, em uma ou duas frases, o que estava acontecendo'
def marca(r, lg='pt'): return 'VERSICULO{%s%s}' % (r, '' if lg == 'pt' else ' · ' + lg)
def marcados(t): return [e['r'] for x in MARCA.findall(str(t or '')) for e in enderecos(x)[:1] if e['de'] and not e['porque']]   # os versículos que uma fala mostra
def diz(r, lg='pt'): return '%s diz: %s' % (marca(r), versiculo(r, lg)['t'])   # como o versículo vai à mesa: a marca, que se escreve, e o texto, que se lê para explicar
def _trecho(r, lg='pt'):   # os versículos de um endereço como a fonte o escreve ("Romanos 3:27-31"), sem o limite da marca: a aula de uma história tem mais de doze
    l, c, d, a = re.fullmatch(r'(.+) (\d+):(\d+)(?:-(\d+))?', r).groups(); V = _livro(lg)[l].get(int(c), {}); return [(_r(l, int(c), v), V.get(v) or '') for v in range(int(d), int(a or d) + 1)]


def _da_pasta(n=1):
    """guarda o que a função fez enquanto as aulas da pasta são as mesmas: a aula nova (ou escrita de novo) vale na hora, sem a ponte recomeçar"""
    def guardada(f):
        g = functools.lru_cache(n)(lambda _, *a, **k: f(*a, **k))
        return functools.wraps(f)(lambda *a, **k: g(tuple((x, os.path.getmtime(x)) for x in sorted(glob.glob(casa.robo('elia', 'aulas', '*.json')))), *a, **k))
    return guardada


@_da_pasta()
def _aulas():
    """TODAS AS AULAS (robos/elia/aulas/<livro>.json), lidas uma vez → {o nome da aula: ela}, {o versículo: a parte da aula que o explica}, [as palavras que elas explicam: (o capítulo, as
    palavras dela, como está escrita, o que quer dizer)]"""
    A, V, P = {}, {}, []
    for arq in sorted(glob.glob(casa.robo('elia', 'aulas', '*.json'))):
        for a in json.load(open(arq, encoding='utf-8'))['aulas']:
            A[a['id']] = a; P += [(a['trecho'].split(':')[0], _palavras(p), p, d) for p, d in a['palavras']]
            for x in a['explica']:
                if len(x) > 2: V.update((r, x[1]) for r, _ in _trecho(a['trecho'].split(':')[0] + ':' + x[2]))   # (o assunto, o texto, os versículos dele)
    return A, V, P
def _do_capitulo(cap): return [a for a in _aulas()[0].values() if a['trecho'].split(':')[0] == cap]   # as aulas de um capítulo ("Romanos 11"), na ordem
def _das_aulas(r): V = {v for v, _ in _trecho(r)} if ':' in r else (); return [a for a in _do_capitulo(r.split(':')[0]) if any(v in V for v, _ in _trecho(a['trecho']))]   # as que falam de um trecho




@_da_pasta()
def _historias():
    """todas as aulas num índice, para achar a que conta o que ele pergunta (o título pesa 4, o nome de cada parte 3, a explicação e as dúvidas 2, os versículos 1) → (o índice, as palavras de cada
    aula contadas, quantas são, os nomes que o povo dá às histórias: [(as palavras do nome, o versículo)])"""
    A, C = _aulas()[0], []; H = [({*_palavras(n)}, _trecho(d[0])[0][0]) for n, d in _povo()[1].items() if d[1] == 'PASSAGEM']
    for a in A.values():
        c = collections.Counter(); C.append(c)
        for peso, T in ((4, [a['titulo']]), (3, [x[0] for x in a['explica']]), (2, [x[1] for x in a['explica']] + [m['se'] for m in a.get('mais') or ()]), (1, [t for _, t in _trecho(a['trecho'])])):
            for w in _palavras(' '.join(T)): c[w] += peso
    return _Indice([(k, '') for k in A], C), C, [sum(c.values()) for c in C], H


_CONTANDO = set('dono pergunta perguntou pede parte contexto entender parabola aconteceu respondeu responder resposta momento motivo jesus cristo deus dizer falou disse quis fez fazer quando porque como sobre detalhe explique explicacao entenda entendeu mostre conte diga saiba fale '
                'mostrado mostrada mostrou citado citada citou mencionado mencionada lido lida leu dito dita anterior apresentado apresentada esta fica aparece queda professora elia significado localizacao cidade'.split())   # como o Intelecto conta uma pergunta: não é da história


def _limpo(t, menos=_CONTANDO): return ' '.join(w for w in re.findall(r'\w+', str(t or '')) if casa.sem_acento(w).lower() not in menos)


@_da_pasta(256)
def conta(assunto, passagem=None, este=None, n=2):
    """QUE AULA CONTA ISSO ("o que Jesus respondeu à mãe quando faltou o vinho") → ((a nota, a aula), …), a melhor primeiro. Pesam as palavras raras, a passagem que o Intelecto reconheceu ('João 2'), o
    nome que o povo dá à história (mais, quando ele só disse o nome: "a criação"), o livro que tem o nome da pessoa e o versículo de que se vinha falando (este): sem palavra nenhuma da história ("qual
    é o contexto?"), é a dele. n=1: a que vai ser CONTADA, sem ninguém conferir — só a que a passagem, o nome ou a folga sobre as outras diz que é ela."""
    I, C, T, H = _historias(); A = _aulas()[0]; N = len(I.L); S = collections.Counter(); tudo = 0; D = [w for w in dict.fromkeys(_palavras(_limpo(assunto))) if w not in _PEDE]
    for w in D:
        F = I.formas(w, raiz=True); p = math.log(1 + N / sum(len(I.onde[v]) * x for v, x in F.items())) if F else math.log(1 + N); tudo += p; vezes = collections.Counter()
        for v, x in F.items():
            for i in I.onde[v]: vezes[i] += C[i][v] * x
        for i, k in vezes.items(): S[i] += p * k / (k + 0.5 + 0.7 * T[i] * N / sum(T))
    dele = set(_livros(assunto)) & set([*_livro('pt')][:39])   # Jonas, Rute, Daniel: no Antigo Testamento o nome do livro é o da pessoa
    w = {*_palavras(assunto)}; P, nome = max(((P, r) for P, r in H if P - {'parabola'} and P - {'parabola'} <= w), key=lambda x: (len(x[0] & w), x[0] <= w), default=(set(), None)); R = []
    if dele and not nome and len(D) == 1: P, nome = set(D), min(dele) + ' 1:1'   # só o nome dele ("a história de Jonas"): começa no começo do livro
    for i, (k, _) in enumerate(I.L):
        V = {r for r, _ in _trecho(A[k]['trecho'])}; cap = A[k]['trecho'].split(':')[0]
        x = (S[i] / tudo if tudo else este in V) + (0.6 + 0.4 * (P >= set(D))) * (nome in V) + 0.6 * (cap == passagem) + 0.2 * (este in V) + 0.2 * (cap.rsplit(' ', 1)[0] in dele)
        if x >= HISTORIA: R.append((x, k, cap, nome in V or cap == passagem or este in V))
    R.sort(reverse=True); folga = R[0][0] - next((r[0] for r in R if r[2] != R[0][2]), 0) if R else 0
    if n == 1 and R and not (R[0][3] or folga >= FOLGA or R[0][0] >= ASSUNTO and folga >= FOLGA / 3): return ()
    return tuple((round(x, 2), A[k]) for x, k, *_ in R[:n])


def aula(id_, trecho='', ditas=()):
    """A AULA ABERTA NA TELA DELE (o pedido do app traz dados.aula 'rm-3-27' e dados.trecho 'Romanos 3:27-31') → a aula. ditas = as falas dela de hoje: a que acolheu
    a resposta mostra o versículo que liga, sem a marca da pergunta no ar ('respondida'); nenhuma traz a marca = ela só fez a pergunta na página ('na_pagina'). Um id que não existe não é erro:
    fica só o trecho aberto ("o versículo 29" é dele), ou None"""
    a = _aulas()[0].get(id_); feita = any(NO_AR.search(t) for t in ditas); respondida = a and any(a['liga'] in marcados(t) and not NO_AR.search(t) for t in ditas)
    if a: return dict(a, respondida=respondida, na_pagina=not (feita or respondida))
    v = versiculo(str(trecho)) if trecho else None
    return {'trecho': v['r']} if v else None


def aula_aberta(dados):
    """a aula que o dono tem aberta na tela da Elia (dados do pedido do app: aula, trecho) → aula(…), sabendo o que ela já disse hoje (a pergunta já respondida não volta), ou None"""
    try:
        import conversa; desde = time.strftime('%Y-%m-%dT%H:%M', time.gmtime(time.time() - 12 * 3600))
        return aula(dados.get('aula'), dados.get('trecho'), [x.get('texto') or '' for x in conversa._todas('elia') if x.get('de') == 'elia' and str(x.get('em')) >= desde])
    except Exception: return None


def pergunta_no_ar(a): return bool(a and a.get('id') and not a.get('respondida'))


# O QUE O INTELECTO ANOTA A MAIS QUANDO QUEM RESPONDE É A ELIA (dono 25/12 20:43, a raiz), lido com a conversa inteira, na mesma leitura em que ele diz o que fazer: em que língua
# ele quer a Bíblia ("me mostra João 3:16 em espanhol") e de que passagem fala. Nenhuma palavra dele é procurada para adivinhar isso outra vez
LEITURA = (('lingua_dos_versiculos', ('não falou disso', 'espanhol', 'português'),
            'em que língua ele quer a Bíblia (os versículos, a leitura, as aulas). "espanhol": pediu em espanhol, ou reclamou que veio em português · "português": pediu para voltar, ou reclamou que veio em espanhol · "não falou disso": o resto, também quando só fala nessa língua.'),
           ('passagem', None, 'o livro e o capítulo onde está a história, a cena ou a parábola de que ele fala, mesmo que ele não diga onde: Davi e Golias = "1 Samuel 17" · o dilúvio = "Gênesis 7" · a tempestade no mar = "Marcos 4". Vazio, se ele não fala de nenhuma.'))
A_RESPOSTA = ('aula-a-resposta-dele', 'aula-uma-ajuda')   # o que ele diz à pergunta da aula que está no ar
NENHUMA = 'nenhuma'
COMO_FOI = {'certa': A_RESPOSTA[0], 'só um pedaço': A_RESPOSTA[0], 'errada': A_RESPOSTA[0], 'respondeu': A_RESPOSTA[0], 'pediu ajuda': A_RESPOSTA[1], 'não respondeu': None}   # o que ele anota → o que isso pede


def leitura(a=None, fio=()):
    """o que ele anota nesta leitura: o de sempre · se ela acabou de oferecer as partes de um capítulo, QUAL ele quer · com a pergunta da aula no ar, O QUE ele respondeu a ela e COMO FOI. Quem sabe se a
    resposta é a certa é ele, comparando com a da aula, que vai escrita ao lado; a pergunta que não tem resposta certa ("que dom o senhor vê em si?") só quer saber se ele respondeu"""
    P = [*_oferecidas(fio)]; sempre = LEITURA + ((('a_parte', (*P, NENHUMA), 'qual das partes que a professora acabou de oferecer ele quer: %s, que é a última. Ele a diz pelo número, pelo nome ou pelo assunto dela; se só '
                                                  'aceitou ("sim", "quero"), é a 1. "%s": não quer nenhuma, ou fala de outra coisa.' % (' · '.join('"%s"' % x for x in P), NENHUMA)),) if P else ())
    if not pergunta_no_ar(a): return sempre
    boa = a.get('boa') and ' · '.join('"%s"' % x for x in dict.fromkeys(a['boa'] + [a['resposta']]))
    return sempre + (
        ('o_que_ele_respondeu', 80, 'em poucas palavras, a resposta dele à pergunta da aula: "%s" Vazio, se a fala dele não responde a ela: é uma pergunta, um pedido, um cumprimento, um agradecimento, um amém, ou ele conta como está.' % a['pergunta'], 'interpretacao'),
        ('a_resposta_da_aula', tuple(k for k in COMO_FOI if (k == 'respondeu') != bool(boa) or k in ('pediu ajuda', 'não respondeu')),
         ('compare o que ele respondeu com a resposta certa: %s. "certa": diz o mesmo, com as palavras dele, ou em poucas · "só um pedaço": falta uma parte do que ela diz · "errada": diz outra coisa, mesmo que pareça verdade, ou '
          'com uma palavra só' % boa if boa else 'essa pergunta não tem resposta errada. "respondeu": disse o que pensa, ou o que vive, sobre isso') + ' · "pediu ajuda": não sabe, não entendeu a pergunta, quer uma dica, ou quer que a repita · "não respondeu": o_que_ele_respondeu ficou vazio.', 'interpretacao'))


def ouviu(f):
    """o que ele anotou da pergunta da aula tem consequência (o_que_fazer.conclui): o dono respondeu = acolher; pediu ajuda = ajudar; não era com ela = nenhuma das duas. O que ele escreveu que o
    dono respondeu vale mais do que o nome que deu ("a Orfa", e "não respondeu"). E uma resposta que não é a certa só é resposta se, na mesma leitura, ele disse que o dono RESPONDEU: "não concordo com
    isso" e "eu me sinto como esse filho" ele leu como comentário, e recebiam "a resposta da aula é esta" (26/12) · escolheu uma das partes que ela ofereceu = explicar essa → era com ela?"""
    if f.get('a_parte', NENHUMA) != NENHUMA: f['o_que_fazer'] = 'biblia-explicar-um-versiculo'; return True
    from fonte import o_que_fazer; foi = f.get('a_resposta_da_aula')
    if foi == 'não respondeu' and _tudo(f.get('o_que_ele_respondeu')) not in ([], ['vazio']): foi = 'errada'   # (às vezes ele escreve a palavra "Vazio" em vez de deixar vazio)
    if foi in ('errada', 'só um pedaço') and f.get('ele') not in ('respondeu', None): foi = 'não respondeu'
    if foi: f['a_resposta_da_aula'] = foi
    faz = COMO_FOI.get(foi)
    if faz or f.get('o_que_fazer') in A_RESPOSTA: f['o_que_fazer'] = faz or o_que_fazer.OUTRA
    return bool(faz)


def mais_simples(a): x = a.get('ajuda') or ''; return x if '?' in x else (x + ' ' + a['pergunta']).strip()   # a pergunta de hoje de outro jeito: a ajuda da aula, com a pergunta, quando ela só diz onde olhar
def continua(a, so_marca=False):
    """o fim da fala que não foi sobre a resposta: a pergunta de hoje outra vez, em palavras mais simples, e a marca"""
    return ('' if so_marca else '\n\nA nossa pergunta continua aqui, sem pressa: ' + mais_simples(a)) + ' PERGUNTA{%s}' % a['id']


def _da_aula(a):
    """a aula de hoje, para explicar → o saber da mesa: a explicação, as palavras e o trecho (do comprido, o versículo de hoje: o que ele disser vem com o que a ferramenta trouxe). O cuidado não vem
    aqui: é só para ela ler, com a ficha (bibliotecaria.quem_responde)"""
    T = _trecho(a['trecho']); T = T if len(T) <= 2 * TRECHO else _trecho(a['hoje'])
    return [('a-aula-de-hoje', ['%s: %s' % tuple(x[:2]) for x in a['explica']] + ['“%s” quer dizer %s' % tuple(x) for x in a['palavras']] + ['%s: %s' % x for x in T])] + (
        [('o-que-ele-pode-perguntar-da-aula', ['%s %s %s' % (x['se'], marca(x['versiculo']), x['diz']) for x in a['mais']])] if a.get('mais') else [])


def _parecidas(a, b):
    """duas frases curtas dizem a mesma coisa? (todas as palavras de uma estão na outra, na ordem)"""
    return max((x[0] for p, q in ((a, b), (b, a)) for x in _Indice([('', p)]).acha(q, 1, minimo=1)), default=0) >= CERTO


def _resposta_da_aula(a, jeito=''):
    """o que a aula já tem escrito para a hora da pergunta: ele acertou → o versículo que liga, o caderno e o que vem amanhã · 'outra': disse outra coisa, ou só um pedaço → antes disso, a resposta da
    aula · 'ajuda': pediu ajuda → a pergunta de outro jeito"""
    if jeito == 'ajuda': return Mesa('ele pede ajuda com a pergunta da aula', ['Tudo bem, senhor. Vamos de outro jeito. %s PERGUNTA{%s}' % (('' if a.get('ajuda') else a['explica'][-1][1] + ' ') + mais_simples(a), a['id'])], [], True)
    return Mesa('a resposta dele à pergunta da aula é outra, ou só um pedaço' if jeito else 'ele acertou a pergunta da aula',
                ['%sRepare no que está escrito: %s%s\n\nGuardei a sua resposta no caderno. Amanhã: %s\n\nQuer fazer uma oração curta comigo, para terminar?'
                 % ('A resposta da aula é esta, senhor:\n%s\n\n' % a['resposta'] if jeito else 'Isso, senhor. ', marca(a['liga']), ' ' + a['depois'] if a.get('depois') else '', a['amanha'])], [], True)


# ── A MESA: O QUE ELA TEM PARA RESPONDER ───────────────────────────────────────────────────────────────────────────────────────────
# QUEM ENTENDE É O INTELECTO (dono 25/12 20:43: "se ela consegue LER o contexto, não é difícil"): na leitura ele diz O QUE FAZER (uma das ferramentas dela: FAZ) e anota
# (LEITURA) DE QUE PASSAGEM se fala e em que língua. Daqui para baixo só se faz: até 25/12 havia treze listas de palavras adivinhando tudo outra vez.
_OFERTA = re.compile(r'\s*Quer [^.?!]*\?$')   # "Quer ver o que vem depois?", no fim de uma fala
_LINGUA = {'espanhol': 'es', 'português': 'pt'}
_FALA_DE_LINGUA = re.compile(r'espan|castel|portug|idioma|lingua|lengua')   # a língua que o Intelecto anotou só troca a Bíblia dele quando ele mesmo entendeu que o dono falou disso: "sí" numa conversa em espanhol não é pedido
_PRONTO = {('es', 'pt'): 'Pronto, senhor. Os versículos agora saem em espanhol, na Reina-Valera de 1909. Para voltar ao português, é só me pedir.', ('pt', 'pt'): 'Pronto, senhor. Os versículos saem em português, na Bíblia Livre.',
           ('es', 'es'): 'Listo, señor. Los versículos ahora salen en español, en la Reina-Valera de 1909. Para volver al portugués, basta con pedírmelo.', ('pt', 'es'): 'Listo, señor. Los versículos salen en portugués, en la Bíblia Livre.'}
Pedido = collections.namedtuple('Pedido', 'frase fio aula entendeu E este lg na passagem parte foi')   # o que ele disse · a conversa até aqui · a aula aberta · o que o Intelecto entendeu · os endereços ditos na fala · o versículo de que se vinha falando · a língua dele · a língua em que quer os versículos · a passagem de que fala ('João 2') · a parte que ele escolheu, das que ela ofereceu (a aula) · como foi a resposta dele à pergunta da aula (COMO_FOI)


def pecas(nome, frase, fio=(), a=None, anotou=None, entendeu=''):
    """O QUE A FONTE DA ELIA TRAZ quando o Intelecto diz que é esta ferramenta dela (`nome`: ferramentas), pronto para a mesa dele (memoria/bibliotecaria.para_montar) → Mesa · None = a fonte
    não tem (uma explicação que ninguém escreveu, um texto que a busca não achou, a resposta dele à aula com as palavras dele): sobe a quem pensa. frase = a fala dele · fio = a conversa até aqui ·
    a = a aula aberta · anotou = o que o Intelecto anotou (LEITURA) · entendeu = o que ele escreveu que entendeu."""
    faz = (_faz(a).get(nome) or (None, None))[1]
    if not faz: return None
    lg = lingua_de(frase, *_dele(fio)); E, este = de_qual(frase, fio, a)
    l = _PEDE_LINGUA.get(nome) or (_LINGUA.get((anotou or {}).get('lingua_dos_versiculos')) if _FALA_DE_LINGUA.search(casa.sem_acento('%s %s' % (frase, entendeu)).lower()) else None)
    P = [e for e in enderecos((anotou or {}).get('passagem')) if e['cap'] and not e['porque']][:1]
    d = faz is not _a_resposta and not l and duvida([a or {}], frase, entendeu); m = d or faz(Pedido(   # a dúvida que a aula aberta já responde por escrito vem antes: "foram dias de 24 horas?" não é "do que fala o capítulo", nem pedir ajuda com a pergunta
        frase, fio, a, entendeu, E, este, lg, l, _r(P[0]['livro'], P[0]['cap']) if P else None, _oferecidas(fio).get((anotou or {}).get('a_parte')), (anotou or {}).get('a_resposta_da_aula')))
    if not m or not d and faz in (_a_resposta, _uma_ajuda): return m or None
    if m.falas and pergunta_no_ar(a): m = m._replace(falas=[_OFERTA.sub('', x) + continua(a, m.situacao in (ORAR, EXPLICAR)) for x in m.falas])   # uma pergunta só por fala: a oferta de seguir dá lugar à da aula
    if l and m.certa: m = m._replace(falas=[x + ' BIBLIA{%s}' % l for x in m.falas])
    if m.falas and not lingua(frase) and lg == 'es': m = m._replace(situacao='%s (a fala inteira em espanhol)' % (m.situacao or 'responder'))   # "Juan 14:6": quem diz a língua é o nome do livro, ou a conversa
    return m._replace(saber=m.saber + _da_aula(a)) if a and a.get('id') and (m.falas or m.saber) else m


def _dele(fio): return [t for q, t in reversed(fio) if q in ('dono', 'cliente')]   # o que ele disse nesta conversa, do mais novo para trás
def _ditos(fio): return [r for q, t in fio if q == 'robô' for r in marcados(t)]   # os versículos que ela mostrou nesta conversa, na ordem


def de_qual(frase, fio=(), a=None):
    """DE QUE VERSÍCULO SE FALA → (os endereços ditos na fala, o versículo de que se vinha falando: o último que ela mostrou, ou o de hoje, na aula aberta). "O versículo 29"
    é do trecho aberto, ou do último que ela mostrou"""
    mostrado = next(iter(_ditos(fio)[-1:]), None); return enderecos(frase, (a or {}).get('trecho') or mostrado), mostrado or (a or {}).get('hoje')


# O QUE A FONTE FAZ: cada um recebe o Pedido → a Mesa, ou None (não tem: quem pensa)
def _mostrar(c):
    """um endereço, o que não existe, ou as palavras de um versículo. Ele não disse nenhum ("vamos", "repete")? O de que se vinha falando, ou o de hoje"""
    E = c.E or enderecos(c.entendeu)
    if E: return _do_endereco(E, False, c.lg)
    outro = _outro_livro(c.frase)
    if outro: return Mesa('esse versículo não existe', ['Esse não existe: %s.' % outro], [], True)
    return _achar(c) if set(lista(c.frase)) - _ACEITA - _LIGA else _de_novo(c) or _de_hoje(c)


def _ao_lado(passo):
    """o que vem depois (1), ou antes (-1), do que ele disse ou do que se vinha lendo; de nenhum ("por onde a gente começa?"), a aula de hoje. "A próxima aula" é a que vem depois da aberta"""
    def faz(c):
        A = list(_aulas()[0].values()) if {'aula', 'licao', 'clase', 'leccion'} & set(_tudo(c.frase)) and (c.aula or {}).get('id') else (); i = next((i for i, a in enumerate(A) if a['id'] == c.aula['id']), -2) + passo
        if 0 <= i < len(A): return Mesa('ele quer saber da outra aula', ['A %s é “%s”, senhor, em %s.' % ('próxima' if passo > 0 else 'aula de antes', A[i]['titulo'], A[i]['trecho'])], [], True)
        r = c.E[0]['r'] if c.E and c.E[0]['de'] and not c.E[0]['porque'] else c.este; v = r and _segue(r, passo)
        if not r: return _de_hoje(c)
        return v and Mesa('mostrar o que vem %s de %s' % ('depois' if passo > 0 else 'antes', r), [marca(v)], [('o-texto', [diz(v, c.lg)])], True)
    return faz


def _de_novo(c): return _do_endereco(c.E or enderecos(c.este), False, c.lg) if c.E or c.este else None
def _noutra_lingua(c):
    """ELE QUER A BÍBLIA NOUTRA LÍNGUA (a ferramenta que o Intelecto disse já diz qual): ela conta que trocou e mostra na outra o que ele pediu, ou o último da conversa"""
    if c.E: return _de_novo(c)
    return Mesa('a língua dos versículos', [' '.join([_PRONTO[c.na, c.lg]] + [marca(r) for r in _ditos(c.fio)[-1:]])], [], True)


def _de_hoje(c):
    a = c.aula if (c.aula or {}).get('hoje') else None
    return Mesa('ele quer a aula, ou o versículo, de hoje', ['A de hoje é “%s”, senhor, em %s. %s' % (a['titulo'], a['trecho'], marca(a['hoje'])) if a else 'A de hoje está no alto da minha página, senhor: o versículo, e logo abaixo a aula.'], [], True)
def _uma_aula(a, lg): return Mesa(EXPLICAR, ['%s %s' % (marca(a['hoje']), ' '.join(x[1] for x in a['explica']))], [('o-texto', [diz(r, lg) for r, _ in _trecho(a['trecho'])])], True)   # o que uma aula explica, inteiro
def _explicar(c):
    """a parte que ele escolheu ("a terceira"), ou a primeira, se ela acabou de oferecer as de um capítulo e ele só aceitou; o versículo que ele disse, ou aquele de que se vinha falando; o capítulo
    inteiro, as partes dele; se ele fala de outra passagem ("me explica a parábola do semeador"), a história"""
    p = c.parte or next((a for a in _oferecidas(c.fio).values() if not c.E and (c.passagem or a['trecho'].split(':')[0]) == a['trecho'].split(':')[0]), None)
    if p: return _uma_aula(p, c.lg)
    E = c.E or (enderecos(c.este) if c.este and (not c.passagem or c.este.startswith(c.passagem + ':')) else ())
    A = [a for a in _do_capitulo(E[0]['todo'].split(':')[0]) if not E[0]['de'] or a['trecho'] == E[0]['todo']] if len(E) == 1 and not E[0]['porque'] else ()   # o capítulo, ou uma aula inteira
    return _uma_aula(A[0], c.lg) if len(A) == 1 else _do_livro(c) if A else _do_endereco(E, True, c.lg) if E else _historia(c) if c.passagem else None   # (sem versículo nem passagem não há o que explicar: "não entendi nada")


_DO_ASSUNTO = set('nao ter tenha tenham tenhamos tem algum alguma para com sem mais muito haver deus senhor gente devemos deve no tener tenga tengamo tengamos hay algun alguno que debemos'.split())   # as palavras em volta de um assunto só ("não ter medo", "Deus cuida da gente")
def _achar(c):
    """UM PEDAÇO LEMBRADO, mesmo com palavras trocadas: é aquele · são estes, parecidos · é um ditado, e não está na Bíblia"""
    if c.E: return _do_endereco(c.E, False, c.lg)
    d, dd, V = _dito(c.frase), ditado(c.frase), procura(c.frase); w = set(_palavras(_miolo(c.frase))) - _PEDE
    if not d and not dd and len(w - _DO_ASSUNTO) < 2 and para_a_hora([c.frase, c.entendeu])[0] != 'qualquer': return _para_a_hora(c)   # "onde a Bíblia diz para não ter medo?" · "um que fale de paz": é o assunto, e não um pedaço lembrado
    if dd: return Mesa('essa frase é um ditado, e não está na Bíblia', [('Essa frase não está na Bíblia, senhor. É um ditado. O que está escrito é isto: %s %s' % (marca(dd[0]), dd[1])).strip()], [('o-texto', [diz(dd[0], c.lg)])], True)
    if V and V[0][0] >= CERTO and (d or len(w & set(lista(V[0][2]))) >= 0.6 * len(w)):   # ("quem ama perdoa" não é "quem ama a sua vida a perderá": quase todas as palavras têm de estar lá)
        r = V[0][1]; tipo = d and d[1] == r and _versiculos(lingua_de(c.frase)).regua(_miolo(c.frase))[2](V[0][2]) < CERTO and d[2]   # ele o lembra de outra tradução, ou pelo nome da história
        return Mesa('mostrar o versículo que ele lembra', [({'ESTÁ': 'É este, senhor. Na ' + TRADUCAO[c.lg][1] + ' está assim: %s', 'PASSAGEM': 'É aqui, senhor: %s Quer que eu continue?'}.get(tipo) or '%s Quer ver o que vem depois?') % marca(r)], [('o-texto', [diz(r, c.lg)])], True)
    return Mesa('achar o versículo que ele lembra', ['Acho que é este, senhor: ' + marca(r) for _, r, _ in V], [('o-texto', [diz(r, c.lg) for _, r, _ in V])], False) if V and V[0][0] >= PARECE and len(w) > 2 else None


def _livros(frase): f = casa.sem_acento(frase).lower(); return [e['livro'] for x in _molde()[2]['livro'].finditer(f) for e in enderecos(frase[x.start():x.end()] + ' 1')]   # os livros que ele diz sem capítulo ("um salmo", "o livro de Rute")
def _para_a_hora(c):
    """UM VERSÍCULO PARA A HORA dele ("para quem está com medo" · "outro" · "um salmo"); de um assunto que não é uma hora ("um que fale de José"), quem escolhe é quem pensa"""
    outra = set(lista(c.frase)) - _ACEITA - _LIGA - {w for w, h in _horas().items() if h[0] == 'qualquer'}   # ele disse para quê, ou de quê: o que falava antes não conta
    tema, R = para_a_hora([c.frase, c.entendeu or ''] + ([] if outra else _dele(c.fio)), _ditos(c.fio)); L = _livros(c.frase)
    if L: R = tema != 'qualquer' and [r for r in R if r.rsplit(' ', 1)[0] in L] or [r for r in {r for _, X in _horas().values() for r in X} - set(_ditos(c.fio)) if r.rsplit(' ', 1)[0] in L]   # "lê um salmo para mim": um salmo
    if tema == 'qualquer' and outra and not L or not R: return None
    r = random.choice(sorted(R))
    return Mesa('mostrar um versículo' + ('' if tema == 'qualquer' else ' para esta hora dele: ' + tema), ['Este, senhor: %s Quer outro?' % marca(r)], [('o-texto', [diz(r, c.lg)])], True)


def _sentidos(I):
    """uma palavra que várias aulas explicam, cada uma no lugar dela → (como está escrita, o que elas mais dizem dela e, se duas ou mais dão outro sentido, ele também: "medo; em outros lugares,
    respeito"). A que só vale ali ("aqui, …") não entra"""
    I = [x for x in I if not x[3].startswith('aqui')]; perto = lambda a, b: a == b or {w[:3] for w in lista(a)} & {w[:3] for w in lista(b)}; mais = lambda I: max(((sum(1 for y in I if perto(x[3], y[3])), sum(1 for y in I if x[3] == y[3]), -len(x[3]), -i) for i, x in enumerate(I)), default=None)
    if not I: return '', ''
    x = I[-mais(I)[3]]; J = [y for y in I if not perto(x[3], y[3])]; m = mais(J)
    return x[2], x[3] + ('; em outros lugares, ' + J[-m[3]][3] if m and m[0] > 1 else '')
_DA_PERGUNTA = set('dizer decir quiere aqui nao entendi entendo hoje hoy mesmo mesma entao exatamente'.split())   # o que ele diz em volta de uma palavra, ou de um nome, para perguntar dela
_COMO_FOI_CONTADO = _CONTANDO - {'jesus', 'cristo', 'deus'} | _DA_PERGUNTA
def _palavra(c):
    """uma palavra, uma pessoa, um lugar, como já está escrito: a que a aula aberta explica, ou outra do capítulo de que se fala · a linha das aulas da Bíblia que explica o que ele perguntou ("GRAÇA:
    um presente que não se merece") · a que outra aula explica (a que só vale ali, "aqui, …", não sai do lugar dela). Só a mesma palavra é resposta: "vinha" não explica "vinho". Procura as palavras dele
    e, depois, o que o Intelecto entendeu, que diz o nome quando ele não disse ("e quem era ele?") e como as aulas o escrevem ("¿quién fue Rut?" é Rute). Não está escrita? Vão à montagem as linhas que
    falam de tudo o que ele disse ("a mãe de Moisés"), as palavras parecidas e a aula da passagem de que ele fala. Sem palavra nenhuma ("e o que significa?"), é do versículo que ele fala"""
    dele = _limpo(c.frase, _DA_PERGUNTA); foi = c.entendeu; S, Q = [], []; onde = [r.split(':')[0] for r in ((c.aula or {}).get('trecho'), c.este) if r]
    if not {*_palavras(dele)} - _PEDE and (not foi or enderecos(foi)): return _explicar(c)
    for e in reversed(enderecos(foi)): foi = foi[:e['onde'][0]] + foi[e['onde'][1]:]
    mesma = lambda p, q: p == q or not {p, q} & _nomes() and len(os.path.commonprefix((p, q))) >= max(4, 0.75 * max(len(p), len(q)))   # "interceder" · "intercede"
    for t in ([dele] if c.lg == 'pt' or not foi else []) + [_limpo(foi, _COMO_FOI_CONTADO)]:
        w = {*_palavras(t)} - _PEDE; P = [x for x in _aulas()[2] if w and all(any(mesma(p, q) for q in x[1]) for p in w)]; I = [x for x in P if {*x[1]} == w]
        x = next((x for r in onde for x in I if x[0] == r), None); s = () if x else sabe(t); S += s
        if s and s[0][0] > 1.1: return _linha(*[x for n, _, x in s if n == 2] or [s[0][2]])
        n, d = x[2:] if x else _sentidos(I)
        if d: return Mesa('o que quer dizer ' + n, ['“%s”, senhor: %s.' % (n[:1].upper() + n[1:], d)], [], True)
        Q += sorted(P, key=lambda x: (x[0] not in onde, len({*x[1]} ^ w)))[:2]
    H = c.passagem and _da_historia(c); T = [trava(x) for n, _, x in dict.fromkeys(S) if n >= 1 or not H]   # "quem era essa mulher?": a da passagem de que se fala, e não a primeira mulher da Bíblia
    T = list(dict.fromkeys(T[:2] + ['%s: %s' % (x[2][:1].upper() + x[2][1:], x[3]) for x in Q] + T[2:]))
    if H: return H if H.certa else H._replace(falas=T[:3] + H.falas)
    return Mesa('responder a pergunta dele pelas aulas da Bíblia', T, [], False) if T else None


def _da_passagem(c, n=2): return conta(' '.join(x for x in (c.entendeu, c.frase if c.lg == 'pt' or not c.entendeu else '') if x), c.passagem, c.este, n)   # as aulas da história de que ele fala


def _historia(c):
    """ELE QUER UMA HISTÓRIA, ou saber onde ela fica: a aula que a conta, como está escrita. A vida inteira de alguém ("a história de Moisés") não cabe numa aula: é a linha dele"""
    a = next((a for _, a in _da_passagem(c, 1)), None); m = _uma_aula(a, c.lg) if a else _palavra(c._replace(passagem=None))
    return m._replace(situacao='contar a história de ' + a['trecho'], falas=['Está em %s, senhor. %s' % (a['trecho'], m.falas[0])]) if a else m if m and m.certa else None


_SEM_PESO = _CONTANDO | _DA_PERGUNTA | set('tem ter tenho precisa preciso deve devo pode posso ainda agora sempre'.split())   # "a mulher tem que usar véu, então?" e "a mulher precisa usar véu hoje?" são a mesma dúvida
def duvida(A, *T):
    """A DÚVIDA QUE UMA DESTAS AULAS JÁ ESPERA, dita quase com as mesmas palavras → a Mesa dela, ou None. T = a fala dele, e o que o Intelecto entendeu. Mede dos dois lados: "isso é pecado?" está
    inteiro em "existe pecado sem perdão?", e não é a mesma pergunta"""
    I = _historias()[0]
    def regua(t): t = _limpo(t, _SEM_PESO); return I.regua(t, ordem=False)[2] if len(set(_palavras(t)) - _PEDE) > 1 else lambda _: 0   # uma palavra só não diz que pergunta é
    D = [(_limpo(t, _SEM_PESO), regua(t)) for t in T if t]
    return next((_a_duvida(x) for a in A for x in a.get('mais') or () for q in [_limpo(x['se'], _SEM_PESO)] for s in [regua(q)] if any(min(d(q), s(t)) >= ASSUNTO for t, d in D)), None)
def _a_duvida(x): return Mesa(x['se'], ['%s %s' % (marca(x['versiculo']), x['diz'])], [], True)


def _da_historia(c):
    """ELE PERGUNTA UMA COISA DE UMA HISTÓRIA (o que alguém disse, por quê, quem estava ali): a dúvida que a aula já responde sai como está; o resto o Intelecto responde com a aula e os versículos na
    mesa, e o que não está neles sobe"""
    H = [a for _, a in _da_passagem(c)]; m = duvida(H, c.entendeu or c.frase)
    if m or not H: return m
    a = H[0]
    return Mesa(DA_HISTORIA, _partes(a),
                [('a-historia-de-' + a['trecho'], ['%s: %s' % tuple(x[:2]) for x in a['explica']] + ['%s %s' % (m['se'], m['diz']) for m in a.get('mais') or ()]) for a in H] +
                [('o-texto', [diz(r, c.lg) for r, _ in _trecho(a['trecho'])])], False)


def _partes(a): return ['%s %s' % (marca(a['trecho'].split(':')[0] + ':' + x[2] if len(x) > 2 else a['hoje']), x[1]) for x in [x for x in a['explica'] if len(x) > 2] or a['explica']][:3]   # as partes de uma aula, prontas para dizer: os versículos e a explicação


def _linha(x, *mais):
    """uma linha das aulas da Bíblia, como ela a diz: "GRAÇA: um presente…" → “Graça”, senhor: um presente… (o endereço vai sem aspas: "Rute 2, senhor: …"). mais = as de quem tem o mesmo nome (José)"""
    n, _, t = x.partition(': '); n = n if re.search(r'\d', n) and not n.isupper() else ' '.join(w.lower() if i and len(w) < 3 else w.capitalize() for i, w in enumerate(n.split()))
    return Mesa('o que é ' + n, ['%s, senhor: %s' % (n if re.search(r'\d', n) else '“%s”' % n, re.sub(r': (?=[A-ZÀ-Ý])', '. ', t) if len(t) < 160 else t) + ''.join(' Há outro com o mesmo nome: ' + y.partition(': ')[2] for y in mais)], [], True)


def _do_livro(c):
    """do que fala um capítulo, ou um livro: a linha dele nas aulas da Bíblia (cada livro e cada um dos 1.189 capítulos tem a sua) e, do capítulo, o nome das partes,
    que são as aulas dela, para ele escolher"""
    N = [_r(e['livro'], e['cap']) for e in c.E if e['cap'] and not e['porque']] or [l.upper() for l in _livros(c.frase)] or [c.passagem]
    x = next((x for n in N[:1] for k, x in _linhas()[0].L if k == n), None); A = _do_capitulo(N[0]) if x else ()
    if not x: return _palavra(c)
    m = _linha(x); return m._replace(falas=[(m.falas[0] + ' ' + _em_partes(A)).strip()])
def _em_partes(A):   # as aulas de um capítulo, ou de um trecho comprido, pelo nome: ele escolhe
    n = {2: 'duas', 3: 'três', 4: 'quatro', 5: 'cinco', 6: 'seis'}.get(len(A))
    return 'São %s partes: %s. Quer que eu explique uma delas?' % (n, ' · '.join(map(_parte, A))) if n else ''
def _parte(a): return '%s (%s)' % (a['titulo'], a['trecho'].split(':')[1].replace('-', ' a '))   # "A oliveira (17 a 24)"
def _oferecidas(fio):
    """AS PARTES QUE ELA ACABOU DE OFERECER, na última fala da conversa (em espanhol também: os versículos de cada uma são os mesmos) → {"1, Nascer de novo (1 a 15)": a aula}, na ordem, ou {}"""
    t = fio[-1][1] if fio and fio[-1][0] == 'robô' else ''; cap = next(iter(marcados(t) or [_r(e['livro'], e['cap']) for e in enderecos(t) if e['cap'] and not e['porque']]), '').split(':')[0]
    return {'%d, %s' % (i + 1, _parte(a)): a for i, a in enumerate(a for a in _do_capitulo(cap) if _parte(a)[len(a['titulo']):] in t)}


@functools.lru_cache(maxsize=1)
def _autores():
    """QUEM ESCREVEU (robos/elia/biblia/quem-escreveu.txt) → {o livro, ou o salmo ('Salmos 90'): a resposta}"""
    D = {}
    for l in open(casa.robo('elia', 'biblia', 'quem-escreveu.txt'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        n, t = l.rstrip('\n').split('\t'); l_, _, S = n.partition('Salmos ')
        for x in S.split(' · '): a, _, b = x.partition('-'); D.update({'Salmos %d' % i: t for i in range(int(a), int(b or a) + 1)} if S else {l_ or n: t})
    return D
def _quem_escreveu(c):
    """QUEM ESCREVEU a Bíblia, ou o livro, a carta, o salmo de que ele fala, para quem e quando: o que o livro diz, o que a tradição diz, e o que ninguém sabe"""
    l = next(iter(_livros(c.frase)), ''); toda = 'biblia' in _tudo(c.frase) and not (l or c.E or c.passagem) and 'A Bíblia'
    r = next((_r(e['livro'], e['cap']) for e in c.E if e['cap'] and not e['porque']), None) or toda or next((x for x in (c.passagem, (c.este or '').split(':')[0]) if x and x.startswith(l)), l)   # "esse salmo": o de que se falava
    n = r if r in _autores() else r.rsplit(' ', 1)[0]
    if n not in _autores(): return None
    return Mesa('quem escreveu ' + n, ['%s, senhor: %s' % (n, _autores()[n])], [], True)


def _oracao(c):
    """ELE PEDE, OU ACEITA, UMA ORAÇÃO: as que ela já tem na ficha dão o jeito"""
    O = personalidade.falas('elia', 'Orações'); O = [x for x in O if lingua(x) == c.lg] or O; return Mesa(ORAR, random.sample(O, min(3, len(O))), [], False)


# AS FERRAMENTAS DELA → (o que cada uma faz: a linha que o Intelecto lê · a função). O nome é o da ficha da memória que fala da mesma coisa. Quem escolhe é ele, na leitura (dono 26/12 00:37: a Elia
# no caminho de todos); até ali quem escolhia era o nome da ficha, e uma ficha geral ("voltar ao português") não fazia nada.
DIA_A_DIA = ('o dia a dia', 'sentimento')   # as estantes das fichas dela que cedem à ferramenta que o Intelecto disse (aprende.resolve_de); as outras (as dúvidas, quem ela é) já são a resposta
PARA_A_HORA = 'biblia-um-versiculo-para-a-hora'
_PEDE_LINGUA = {'biblia-em-espanhol': 'es', 'biblia-em-portugues': 'pt'}
FAZ = {
    'biblia-mostrar-um-endereco': ('MOSTRAR o versículo ou o capítulo que ele diz pelo endereço ("João 3:16", "o salmo 23", "o versículo 29")', _mostrar),
    'biblia-o-que-vem-depois': ('CONTINUAR a leitura: o versículo que vem DEPOIS daquele de que se falava', _ao_lado(1)),
    'biblia-o-que-vem-antes': ('mostrar o versículo que vem ANTES daquele de que se falava', _ao_lado(-1)),
    'biblia-mostrar-de-novo': ('mostrar DE NOVO o mesmo versículo', _de_novo),
    'biblia-outro-versiculo': ('mostrar OUTRO versículo no lugar daquele, ou mais um', _para_a_hora),
    'biblia-o-de-hoje': ('mostrar o versículo de HOJE, o da aula do dia', _de_hoje),
    'biblia-em-espanhol': ('pôr a Bíblia em ESPANHOL: os versículos, a leitura e as aulas passam a sair em espanhol', _noutra_lingua),
    'biblia-em-portugues': ('pôr a Bíblia em PORTUGUÊS: os versículos, a leitura e as aulas passam a sair em português', _noutra_lingua),
    'biblia-explicar-um-versiculo': ('EXPLICAR o que um versículo ou um trecho quer dizer: o que ele disse, ou aquele de que se falava', _explicar),
    'biblia-achar-o-que-lembra': ('ACHAR onde está escrito um pedaço que ele lembra, ou dizer SE UMA FRASE ESTÁ NA BÍBLIA ou é só um ditado do povo', _achar),
    PARA_A_HORA: ('ESCOLHER um versículo, quando ele PEDE um, ou pede que ela LEIA alguma coisa, para o que está vivendo (medo, tristeza, gratidão, trabalho, família) · NÃO FAZ: contar o que sente, sem pedir nada, é conversa', _para_a_hora),
    'biblia-o-que-quer-dizer-a-palavra': ('dizer o que quer dizer uma PALAVRA da Bíblia (graça, profeta, aliança)', _palavra),
    'biblia-quem-foi': ('dizer QUEM FOI uma pessoa que está na Bíblia (Moisés, Rute, Paulo), ou ONDE FICA e o que é um LUGAR dela', _palavra),
    'biblia-contar-uma-historia': ('CONTAR uma história ou uma parábola da Bíblia, ou dizer EM QUE PARTE da Bíblia ela está', _historia),
    'biblia-pergunta-de-uma-historia': ('RESPONDER uma pergunta sobre o que acontece numa história da Bíblia: o que alguém disse, respondeu ou fez, por quê, quem estava ali', _da_historia),
    'biblia-do-que-fala-o-livro': ('dizer DO QUE FALA um livro ou um capítulo da Bíblia, ou RESUMIR um deles', _do_livro),
    'biblia-quem-escreveu-o-livro': ('dizer QUEM ESCREVEU a Bíblia, um livro dela, um evangelho, uma carta ou um salmo, para quem, quando e em que língua', _quem_escreveu),
    'biblia-pedir-oracao': ('ORAR com ele agora: uma oração curta, quando ele pede ou aceita', _oracao)}


def _a_resposta(c):
    """ele respondeu, com as palavras dele: quem as comparou com a da aula foi o Intelecto (leitura). A pergunta que não tem resposta certa ("que dom o senhor vê em si?"): quem pensa lê o que ele contou,
    com a aula na mesa (mostra), e o acolhe"""
    return {'certa': _resposta_da_aula(c.aula), 'só um pedaço': _resposta_da_aula(c.aula, 'outra'), 'errada': _resposta_da_aula(c.aula, 'outra')}.get(c.foi) if c.aula.get('boa') else None
def _uma_ajuda(c): return _resposta_da_aula(c.aula, 'ajuda')
def _outra_da_aula(c):
    """outra pergunta dele sobre a aula: o que já está escrito (o versículo que ele disse, a palavra) sai como está; o resto o Intelecto responde com a aula na mesa (pecas a põe), e o que não está nela sobe"""
    m = _explicar(c) if c.E else _palavra(c); return m if m and m.certa else Mesa(DA_HISTORIA, _partes(c.aula), [], False)


def _faz(a=None):
    """as ferramentas dela com a aula que ele tem aberta: as da pergunta de hoje, só com ela no ar (quem sabe se aquilo foi a resposta é o Intelecto, que lê, e não o app; certa, errada ou curta,
    resposta é resposta), e uma para cada dúvida que a aula já espera e responde por escrito"""
    F, D = dict(FAZ), {'aula-duvida-%d' % (i + 1): ('RESPONDER a esta dúvida, dita assim ou com outras palavras: "%s"' % x['se'], lambda c, x=x: _a_duvida(x))
                       for i, x in enumerate((a or {}).get('mais') or ())}
    if pergunta_no_ar(a): F.update({
        'aula-a-resposta-dele': ('ACOLHER a resposta dele, com as palavras dele, à pergunta da aula: "%s" — certa, errada ou curta' % a['pergunta'], _a_resposta),
        'aula-uma-ajuda': ('AJUDAR com a pergunta da aula: ele diz que não sabe, que não entendeu a pergunta, pede uma dica, ou pede para repetir', _uma_ajuda)}, **D, **{
        'aula-outra-pergunta': ('RESPONDER outra pergunta dele sobre o que está na aula aberta (uma pessoa, uma coisa, um porquê), que não é nenhuma das dúvidas de cima', _outra_da_aula)})
    else: F.update(D)
    return F


def ferramentas(a=None):
    """AS FERRAMENTAS DA ELIA no formato das da casa (fonte/ferramentas.FERRAMENTAS): o nome → (o que faz, a função (frase, robô), None). A função põe na mesa a conversa até aqui, a aula aberta e o que
    o Intelecto entendeu e anotou na mesma leitura"""
    def traz(nome):
        def f(frase, robo='elia'):
            import intelecto, bibliotecaria
            return pecas(nome, frase, bibliotecaria.fio(robo), a, intelecto.anotou(frase), intelecto.entendeu(frase))
        return f
    return {n: (faz, traz(n), None) for n, (faz, _) in _faz(a).items()}


def _do_endereco(E, explica, lg):
    """ele disse um endereço: o texto dele, ou a explicação que está escrita · o capítulo: inteiro, se cabe num cartão ("o salmo 23"), ou pelo começo · o que não existe, com o porquê"""
    ruim = next((e for e in E if e['porque']), None)
    if ruim: return Mesa('esse versículo não existe', ['Esse não existe: %s.%s' % (ruim['porque'], ' O senhor quis dizer %s?' % ruim['perto'] if ruim['perto'] else '')], [], True)
    todo = lambda e: max(_livro()[e['livro']][e['cap']]); R = [e['r'] if e['de'] else _r(e['livro'], e['cap'], 1, todo(e) if todo(e) <= TRECHO else 3) for e in E][:3]; cap = E[0] if len(E) == 1 and not E[0]['de'] else None
    sobre = [x for e in E for c, x in _linhas()[0].L if c == _r(e['livro'], e['cap'])]
    saber = [('o-texto', [diz(r, lg) for r in R]), ('os-versiculos-em-volta', [diz(v, lg) for v in (vizinho(R[0], -1), vizinho(R[-1], 1)) if v])] + ([('do-que-fala-esse-capitulo', sobre[:3])] if sobre else [])
    if explica: x = explicacao(E[0]['todo'] if E[0]['de'] else R[0]) or _em_partes(_das_aulas(E[0]['todo'])); return x and Mesa(EXPLICAR, ['%s %s' % (marca(R[0]), x)], saber, True)   # (a que ninguém escreveu, quem pensa)
    if cap: return Mesa('ler ' + cap['r'], ['Aqui está, senhor: ' + marca(R[0]) if todo(cap) <= TRECHO else 'Assim começa %s, senhor: %s Quer que eu continue?' % (cap['r'], marca(R[0]))], saber, True)
    return Mesa('mostrar o versículo', [' '.join(marca(r) for r in R) + (' Quer ver o que vem depois?' if len(R) == 1 else '')], saber, True)


@functools.lru_cache(maxsize=1)
def _explicados(): return dict(l.rstrip('\n').split('\t', 1) for l in open(casa.robo('elia', 'biblia', 'explica.txt'), encoding='utf-8') if '\t' in l)
def explicacao(r):
    """O QUE UM VERSÍCULO QUER DIZER, nas palavras dela → o texto, ou None. O que foi escrito para ele (robos/elia/biblia/explica.txt; de um trecho de dois ou três, o de
    cada um, com o número) ou, nos outros livros, a parte da aula que fala dele; de um trecho maior, as partes que falam dele, até duas aulas"""
    X, P = _explicados(), _aulas()[1]; V = [v for v, t in _trecho(r) if t]
    if X.get(r) or not V: return X.get(r)
    if len(V) <= 3 and all(v in X for v in V): return ' '.join(X[v] if len(V) == 1 else '%s: %s' % (v.split(':')[1], X[v]) for v in V)
    T = list(dict.fromkeys(P.get(v) for v in V)); A = _das_aulas(r)
    if None in T: T = [a['explica'][-1][1] for a in A]   # as aulas de Romanos dizem na última parte o que o trecho inteiro quer dizer
    return ' '.join(T) if T and (len(A) == 1 or len(T) <= 5) else None


def _segue(r, passo):
    """o que vem depois (ou antes) de um trecho, do mesmo tamanho e no mesmo capítulo → o endereço, ou None"""
    e = enderecos(r)[0]; v = vizinho(r, passo); n = e['ate'] - e['de']
    if not v or not n: return v
    e = enderecos(v)[0]; u = max(_livro()[e['livro']][e['cap']])
    return _r(e['livro'], e['cap'], e['de'], min(u, e['de'] + n)) if passo > 0 else _r(e['livro'], e['cap'], max(1, e['de'] - n), e['de'])


# ── A TRAVA ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
# Quem escreve a fala (o Intelecto, a cabeça) lê o texto na mesa e pode copiá-lo com um erro, dar o endereço trocado ou inventar uma frase que soa
# bem. A fala passa por aqui antes de sair, sempre: o que é da Bíblia vira a marca (o texto quem põe é o programa) e o que não é não sai como se fosse.
_NEGA = re.compile(r'\bn[aã]o (?:est[aá]|existe|tem|h[aá]|consta|aparece|veio|vem|[eé] (?:d[ao]|uma? (?:frase|vers))|achei|encontrei)\b|\bditados?\b|\btermina (?:no|en el)\b|\bno (?:est[aá]|existe|hay|es de)\b|\brefr[aá]n\b', re.I)   # ela está dizendo que NÃO está
_CITA = re.compile(r'(?:\best[aá] escrito|\b(?:b[ií]blia|escrituras?|palavra(?: de deus)?|salmos?|vers[ií]culo|prov[eé]rbios?|paulo|pablo|jesus|jes[uú]s|deus|dios|(?-i:SENHOR)|davi|david|salom[aã]o|pedro|jo[aã]o|juan|mois[eé]s|isa[ií]as|tiago)\b'
                   r'[^.:!?“"«]{0,60}\b(?:diz|disse|dizia|escreve|escreveu|fala|falou|ensina|promete|prometeu|dice|dijo|escribe|escribi[oó])\b)[^.:!?“"«]{0,30}[:,]?\s*$', re.I)   # e aqui, que está


NAO_ESTA = ('Essa frase não está na Bíblia, senhor.', 'Esa frase no está en la Biblia, señor.')   # em português · em espanhol


_DE_TEXTO = set('onde donde aquele aquela aquel aquella versiculo verso biblia biblico biblica escritura escrito passagem trecho ditado dicho refran'.split())   # ele perguntou de uma frase, ou de um texto: ela pode dizer que não está
def trava(fala, pergunta='', a=None, segue=False):
    """A FALA DELA, CONFERIDA COM O TEXTO: o versículo escrito vira a marca do certo (com o endereço certo); o endereço que não existe e a frase apresentada como da
    Bíblia que não está nela não saem. pergunta = o que ele disse (as palavras dele, entre aspas, ficam, se ela não disser que são da Bíblia)
    a = a aula com a pergunta no ar · segue = quem chama sabe que ele não a respondeu: a marca PERGUNTA{…} fica só quando não respondeu.
    → a fala, ou '' quando não sobrou nada dela e ele não tinha perguntado de um texto: quem chama manda pensar de novo"""
    lg = lingua_de(fala, pergunta); es = lg == 'es'; t = str(fala or '').strip(); G = []; falsa = ''; cortou = None; de_frase = bool(_DE_TEXTO & set(_tudo(pergunta)))   # ele perguntou de uma frase, ou de um texto
    continua_ = bool(NO_AR.search(t)); t = NO_AR.sub('', t)
    def poe(x): G.append(x); return '\ue000%d\ue001' % (len(G) - 1)   # o que já está conferido sai de vista: ('r', o endereço) · ('t', as aspas que ficam) · ('x', o que não sai)
    def da_marca(m):
        e = next(iter(enderecos(m.group(1))), None)
        return '' if not e else poe(('x', e['porque'])) if e['porque'] else poe(('r', e['r'])) if e['de'] else e['r']   # (a marca sem endereço só some)
    t = MARCA.sub(da_marca, t); dele = ' %s ' % ' '.join(_tudo(pergunta))
    def e_dele(q, r): lq = lingua_de(q, fala); return _versiculos(lq).regua(q)[2](versiculo(r, lq)['t']) >= CERTO
    def confere(q, i, j, aspas):   # q = o que está escrito como sendo da Bíblia, de i a j → (o que fica no lugar, até onde, o endereço ao lado a trocar), ou None (não se mexe)
        nonlocal falsa
        c = max(t.rfind(x, 0, i) for x in '.!?\n') + 1; antes, depois = t[c:i], t[j:j + 40]; junto = len(' '.join(_tudo(q))) and re.match(r'[\s.,;:—–-]*\(?', depois).end()
        A = [e for e in enderecos(antes)[-1:] if len(antes) - e['onde'][1] <= 14]; D = [e for e in enderecos(depois)[:1] if e['onde'][0] <= junto]
        e = next((e for e in A + D if not e['porque'] and e['de']), None)
        if _NEGA.search(antes) or _NEGA.search(depois): return None
        V = procura(q, 1); n = len(_tudo(q)); cita = bool(A or D or _CITA.search(antes) or _outro_livro(antes) or _outro_livro(depois))
        if not cita and ' %s ' % ' '.join(_tudo(q)) in dele: return None   # as palavras dele, repetidas (e não como se fossem da Bíblia)
        r = e['r'] if e and e_dele(q, e['r']) else V[0][1] if V and V[0][0] >= (CERTO if cita else 0.9) and n >= (3 if cita else 5) else None
        if not r and not cita: return None   # aspas que não são de versículo
        if r and aspas and not e and n < 6 and ' %s ' % ' '.join(_tudo(q)) in ' %s ' % ' '.join(_tudo(versiculo(r, lingua_de(q, fala))['t'])): return None   # umas palavras do texto, exatas, dentro da explicação
        fim = j + (D[0]['onde'][1] + (depois[D[0]['onde'][1]:][:1] == ')') if D and not A else 0)
        no_meio = aspas and not A and re.search(r'\w\s*$', antes)   # Jesus disse "…", e → Jesus disse o que está em João 13:34, e
        if r or e: return (('lo que está en ' if lingua(t) == 'es' else 'o que está em ') if no_meio else '') + poe(('r', r or e['r'])), fim, (c + A[0]['onde'][0], c + A[0]['onde'][1], r) if r and A and r != A[0]['r'] else None
        falsa = q; return poe(('x', '')), fim, None
    i = 0
    while True:   # o que está entre aspas
        m = re.compile(r'[“"«]([^“”"«»\n]{8,})[”"»]').search(t, i)
        if not m: break
        s, fim, ao_lado = confere(m.group(1), *m.span(), True) or (poe(('t', m.group())), m.end(), None)
        t = t[:m.start()] + s + t[fim:]; i = m.start() + len(s)
        if ao_lado: t = t[:ao_lado[0]] + ao_lado[2] + t[ao_lado[1]:]; i = 0   # o endereço ao lado era de outro versículo
    for n in (3, 2, 1):   # e o que foi escrito sem aspas: uma, duas ou três frases seguidas que são um versículo ("está escrito: …" · "Romanos 13:10 — …")
        F = [x.span() for x in re.finditer(r'[^.!?\n\ue000\ue001]*[^\s.!?\ue000\ue001][.!?]*|\ue000\d+\ue001', t)]
        for k in range(len(F) - n, -1, -1):
            i, j = F[k][0], F[k + n - 1][1]; s = t[i:j]
            if '\ue000' in s or '\n' in s: continue
            c = re.match(r'(?:.*?[^\d]:|.*?\d\s*[—–-])\s+', s); q = s[c.end():] if c else s.lstrip(); i = j - len(q); e = next(iter(enderecos(c.group())[-1:]), None) if c else None
            if len(lista(q)) < (3 if c else 6): continue
            V = procura(q, 1); certo = V and V[0][0] >= 0.9 and len(_tudo(q)) >= 0.6 * len(_tudo(V[0][2])) or e and e['de'] and not e['porque'] and e_dele(q, e['r'])
            x = confere(q, i, j, False) if certo or n == 1 and c and _CITA.search(c.group()) else None
            if x: t = t[:i] + x[0] + t[x[1]:]; break
    out = []; sem = False   # sem = a frase de antes não ficou
    for f in re.split(r'((?<=[.!?…])\s+|\n+)', t):   # frase por frase: a que traz o que não existe não sai, nem a que vem logo depois falando dela ("Isso explica tudo.")
        if not f.strip(): out.append(f); continue
        ruim = next((x[1] for x in (G[int(n)] for n in re.findall(r'\ue000(\d+)\ue001', f)) if x[0] == 'x'), None)
        if ruim is None and not _NEGA.search(f): ruim = next((e['porque'] for e in enderecos(f) if e['porque']), _outro_livro(f) or None)
        if ruim is not None:
            cortou = cortou or ruim; f = NAO_ESTA[es] if falsa and de_frase and NAO_ESTA[es] not in out else ''   # ele perguntou de uma frase: ela diz
            sem = True
        elif sem and '\ue000' not in f and re.match(r'(?:isso|isto|ess[ae]|est[ae]|assim|ou seja|por isso|é por isso|eso|esto|así|por eso)\b', f, re.I): f = ''
        else: sem = False
        out.append(f)
    t = ''.join(out); saiu = []
    if cortou is not None and not re.search(r'\w', t):   # a fala era só aquilo
        t = ('Ese versículo no existe, señor.' if es else 'Esse versículo não existe: %s.' % cortou) if cortou and (de_frase or enderecos(pergunta) or _outro_livro(pergunta)) else NAO_ESTA[es] if de_frase and not cortou else ''
        if not t: return ''
    def volta(m):
        k, x = G[int(m.group(1))]
        if k == 't': return x
        if x in saiu: return ''   # o mesmo versículo, uma vez só
        saiu.append(x); antes = re.sub(r'\ue000\d+\ue001', '', re.split(r'[.!?\n]', t[:m.start()])[-1]).strip()
        return ' %s ' % marca(x) if not antes or antes[-1] in ':—–' else versiculo(x, lg)['r'] + '\ue002' + marca(x) + '\ue003'   # no meio da frase fica o endereço, e o cartão vem depois dela
    t = re.sub(r'\ue000(\d+)\ue001', volta, t)
    while '\ue002' in t:
        m = re.search(r'\ue002(.*?)\ue003', t); resto = t[m.end():]; k = re.match(r'(?!\s+[A-ZÀ-Ú])[^.!?\n\ue002]*[.!?]?|', resto).end(); f = resto[:k].rstrip()
        t = t[:m.start()] + f + ('' if f[-1:] in ('.', '!', '?') else '.') + ' ' + m.group(1) + ' ' + resto[k:].lstrip(' ')
    for r in saiu: t = re.sub(r'(^|[.!?\n]\s*)%s\s*[:.—–-]*\s*(?=VERSICULO\{%s\})' % (re.escape(r), re.escape(r)), r'\1', t)   # só o endereço, e logo o cartão: o cartão já o mostra
    t = re.sub(r'(VERSICULO\{[^{}]*\})[\s.]*(?:(?:Ele|Ela|Él|O texto|El texto|que)\s+)?(?:diz|dice)\s+que\b', lambda m: m.group(1) + (' Dice que' if es else ' Ele diz que'), t)   # depois do cartão começa outra frase
    t = re.sub(r'(VERSICULO\{[^{}]*\})(?:[\s.]*(?:(?:Ele|Ela|Él|O texto|El texto|que)\s+)?(?:diz|dice)\b)?\s*[:.]*(?=\s|$)', r'\1', t)   # "VERSICULO{…} diz:" copiado da mesa: o texto virou o cartão, e o "diz:" sobrava
    if es: t = re.sub(r'\b([Ss])enhor\b', r'\1eñor', MARCA.sub(lambda m: marca(enderecos(m.group(1))[0]['r'], lg), t))   # a fala é em espanhol: o cartão também, e "señor"
    if pergunta_no_ar(a) and not re.search(r'\bguard(?:ei|é)\b', t, re.I):   # (a que diz que guardou acolheu a resposta; a que só mostra o versículo que liga, também, se não trouxe a marca)
        fim = next(iter(re.findall(r'[^.!?\n]*\?', t)[-1:]), ''); de_novo = fim and any(_parecidas(fim, q) for q in re.findall(r'[^.!?…]+\?', a.get('ajuda', '')) + [a['pergunta']])   # ela terminou fazendo a pergunta outra vez
        if continua_ or a['liga'] not in marcados(t) and (segue or de_novo): t += ' PERGUNTA{%s}' % a['id']
    if not re.search(r'\bam[eé]n?m?\b', t, re.I): t = re.sub(r'(?<=, )(S)(?=enhor\b|eñor\b)', 's', t)   # no meio da frase, "senhor" é o dono: com letra grande, só na oração
    return re.sub(r' *\n *', '\n', re.sub(r'[ \t]{2,}', ' ', re.sub(r'\s+([.,;!?])', r'\1', t))).strip()


_EM_ESPANHOL = {'Quer ver o que vem depois?': '¿Quiere ver lo que sigue?', 'Este, senhor: Quer outro?': '¿Quiere otro?'}   # as ofertas que acompanham um cartão
def sozinha(certa, frase, fio=()):
    """a resposta que a fonte já tem escrita e inteira, como sai sem ninguém a escrever de novo. A da Bíblia e a da aula estão em português: em espanhol, só o que mostra um
    versículo sai assim ('' = havia mais o que dizer: noutra_lingua). A ficha em espanhol já é a fala, com o cartão na língua dela"""
    lg = lingua_de(frase, *_dele(fio))
    if lg == 'pt': return certa
    if lingua(MARCA.sub(' ', certa)) == lg: return MARCA.sub(lambda m: ' '.join(marca(e['r'], lg) for e in enderecos(m.group(1))[:1]), certa)
    diz_ = ' '.join(MARCA.sub('', certa).split()); oferta = _EM_ESPANHOL.get(diz_, '')
    return ' '.join([marca(r, 'es') for r in marcados(certa)] + [oferta]).strip() if oferta or not diz_ else ''


def noutra_lingua(certa, passa):
    """a resposta escrita em português, dita em espanhol: as marcas saem de vista enquanto o texto passa de uma língua à outra, e voltam com o cartão na língua dela"""
    M = []; t = passa(re.sub(r'(?:%s|%s|%s)' % tuple(x.pattern for x in (MARCA, NO_AR, NA_LINGUA)), lambda m: M.append(m.group()) or ' [%d] ' % len(M), certa, flags=re.I))
    t = re.sub(r'\[(\d+)\]', lambda m: ' %s ' % M[int(m.group(1)) - 1] if int(m.group(1)) <= len(M) else '', t); t += ''.join(' ' + x for x in M if x not in t)
    return re.sub(r'\s+([.,;!?])', r'\1', ' '.join(MARCA.sub(lambda m: marca(enderecos(m.group(1))[0]['r'], 'es'), t).split()))


def por_extenso(fala):
    """a fala como ele a lê na tela: no lugar de cada marca, o versículo"""
    return ' '.join(MARCA.sub(lambda m: ' '.join('%s: “%s”' % (v['r'], v['t']) for e in enderecos(m.group(1))[:1] for v in [versiculo(e['r'], 'es' if '· es' in m.group(1) else 'pt')] if v), NA_LINGUA.sub('', NO_AR.sub('', fala))).split())


def baloes(fala, na_lingua=None):
    """A FALA COMO O APP A MOSTRA (o desenho que o dono viu, 25/12): cada VERSICULO{…} é um cartão — o texto, do livre.txt — no alto do balão que traz o que vem
    depois dele; o que vem antes fica no balão anterior. PERGUNTA{…} vira 'el' na 1ª: a pergunta da aula continua no ar. na_lingua = a que ele escolheu para os versículos
    (sem escolha, a da fala); a fala que a troca (BIBLIA{es}) leva 'biblia' → [{'texto', 'versiculo'?: {'r', 't'}, 'el'?: {'id', 'trecho'}, 'biblia'?}, …]"""
    q = NO_AR.search(fala); l = NA_LINGUA.search(fala); na_lingua = l.group(1) if l else na_lingua if na_lingua in TRADUCAO else None; P = MARCA.split(NA_LINGUA.sub('', NO_AR.sub('', fala))); out = [{'texto': P[0].strip()}] if P[0].strip() else []
    for r, x in zip(P[1::2], P[2::2]):
        v = versiculo(r, na_lingua or ('es' if re.search(r'·\s*es\s*$', r) else 'pt')); x = x.strip().lstrip('.,;: ').strip()
        if v or x: out.append({'texto': x[:1].upper() + x[1:], **({'versiculo': v} if v else {})})
    a = aula(q.group(1).strip()) if q else None
    if a and out: out[0]['el'] = {'id': a['id'], 'trecho': a['trecho']}
    if l and out: out[0]['biblia'] = l.group(1)
    return out


def mostra(frase, a=None, fio=()):
    """O QUE A FONTE TEM PARA UMA FALA, escrito para quem vai pensar a resposta: a cabeça o recebe com o pedido dele (central/ponte_stella) e, se precisar de
    mais, roda este programa. O endereço dito vem com o versículo de antes e o de depois; o capítulo, inteiro"""
    lg = lingua_de(frase, *_dele(fio)); E, este = de_qual(frase, fio, a); L = ['se é a língua dos versículos que ele quer trocar, termine a fala com BIBLIA{es} (a Reina-Valera de 1909) ou BIBLIA{pt} (a Bíblia Livre): o app passa a mostrá-los nela']; um = lambda v: [(v, versiculo(v, lg)['t'])] if v else []; hoje = bool(a and a.get('id'))
    if hoje:
        L.append('uma boa resposta à pergunta da aula tem: ' + ' · '.join(a['boa']) if a.get('boa') else 'a pergunta da aula não tem resposta errada: ouça e agradeça')
        if a.get('cuidado'): L.append('o cuidado de hoje (só para você: nunca diga): ' + a['cuidado'])
        if pergunta_no_ar(a): L.append('A PERGUNTA ESTÁ NO AR. O que ele disse foi a resposta, certa, curta ou errada? Comece pelo que ele disse, complete, mostre %s, diga que guardou a resposta no caderno e o que vem amanhã (“%s”). Não foi? Responda, faça a pergunta de novo em palavras mais simples (%s) e termine com PERGUNTA{%s}. Ele não está bem? Só ouça, e termine com a marca.'
                                       % (marca(a['liga']), a['amanha'], mais_simples(a), a['id']))
    for e in E or (enderecos(este) if _ditos(fio) else []):   # o que ele disse, ou o último que ela mostrou
        if e['porque']: L.append('%s não existe: %s' % (e['r'], e['porque'])); continue
        L += ['%s: %s' % x for x in (um(vizinho(e['r'], -1)) + _trecho(e['r'], lg) + um(vizinho(e['r'], 1)) if e['de'] else capitulo(e['livro'], e['cap']))]
        L += ['do que fala esse capítulo: ' + x for c, x in _linhas()[0].L if c == _r(e['livro'], e['cap'])]
    d = None if E else ditado(frase)
    if d: L.append('É um ditado do povo, e não está na Bíblia. O que está escrito de mais parecido: %s — %s %s' % (d[0], versiculo(d[0], lg)['t'], d[1]))
    if not E: L += ['parecido (%.0f%%): %s — %s' % (x * 100, r, t) for x, r, t in procura(frase, 4) if x >= PARECE] + ['das aulas da Bíblia: ' + x for _, _, x in sabe(frase, 4)]
    return '\n'.join(dict.fromkeys(L + [x for _, P in (_da_aula(a) if hoje else []) for x in P]))


if __name__ == '__main__': print(mostra(' '.join(sys.argv[1:])) or 'Não achei nada parecido no texto nem nas aulas.')   # na mão: um endereço, um pedaço lembrado ou um assunto
