"""A LÍNGUA DO CLIENTE, em duas provas, com as frases de verdade da memória.

    a língua da rua:       junta as frases limpas → sorteia uma → encurta palavras → erra uma letra → tira o acento e o ponto → ◇ ficou diferente da limpa? → o certo é a limpa
    português ou espanhol: junta frases de cada língua → sorteia a língua do site → ◇ que fala vem? (igual · mudou · sem sinal) → suja algumas → o certo é a língua de responder

São as páginas "ESCREVE COM PRESSA" e "PERGUNTA QUE LÍNGUA É" do circuito."""
import random, re, unicodedata, zlib
import intelecto, medir
from perguntas_novas import chave, enche

LINGUA = {'pt': 'português', 'es': 'espanhol'}
CURTO = {'pt': [('você', 'vc'), ('vocês', 'vcs'), ('também', 'tb'), ('porque', 'pq'), ('por que', 'pq'), ('que', 'q'), ('não', 'n'), ('não', 'nao'), ('está', 'ta'), ('estou', 'to'), ('obrigado', 'obg'), ('obrigada', 'obg'),
                ('por favor', 'pfv'), ('hoje', 'hj'), ('tudo', 'td'), ('mensagem', 'msg'), ('muito', 'mto'), ('quando', 'qdo'), ('quanto', 'qto'), ('bom dia', 'bdia'), ('beleza', 'blz'), ('onde', 'ond'), ('quero', 'kero'),
                ('queria', 'kria'), ('comigo', 'cmg'), ('depois', 'dps'), ('tempo', 'tmp'), ('para', 'pra'), ('oi', 'oie'), ('olá', 'ola'), ('cadê', 'kd'), ('mesmo', 'msm'), ('só', 'so'), ('fazer', 'fzr'), ('semana', 'sem')],
         'es': [('qué', 'q'), ('que', 'q'), ('porque', 'xq'), ('por', 'x'), ('también', 'tmb'), ('gracias', 'grax'), ('hola', 'ola'), ('quiero', 'kiero'), ('quería', 'keria'), ('estás', 'tas'), ('está', 'ta'), ('estoy', 'toy'),
                ('para', 'pa'), ('buenos días', 'bdias'), ('bueno', 'bno'), ('mucho', 'mxo'), ('cuánto', 'cto'), ('cuando', 'cdo'), ('con', 'cn'), ('favor', 'fa'), ('mensaje', 'msj'), ('hoy', 'oy'), ('todo', 'tdo'), ('dónde', 'donde')]}
TEM_CURTO = {lg: re.compile(r'\b(%s)\b' % '|'.join(re.escape(c) for c, _ in L), re.I) for lg, L in CURTO.items()}      # há nela palavra que se abrevie?
JA_SUJA = re.compile(r'\b(vc|vcs|tb|pq|q|n|ta|to|td|hj|msg|mto|kd|blz|obg|pfv|pra|né|tô|tá|pro|pros|kero|tmb|xq|toy|pa|ola|tas|grax|k|cmg)\b', re.I)
SEM_SINAL = ['ok', 'OK', 'ok ok', 'oi', 'Luna', 'Lana', 'Luna?', 'Lana!', 'jajaja', 'kkkkk', 'haha', 'hmm', 'ah', 'uhum', 'ok Luna', 'ok Lana', '???', '!!!', '10', '25 mil', 'Argus', 'Semp, Titan', 'jaja', 'k',
             'ok!', 'Lana ok', 'Luna jaja', '👍', '1']      # não são de língua nenhuma


# ── A LÍNGUA DA RUA ───

def gerar_real(n, provas=(), semente=1, livro=''):
    """n frases escritas com pressa, uma de cada língua por vez → as perguntas: o certo é a mesma frase, limpa (quem dá a nota é o professor, lendo)"""
    R = random.Random(semente); limpas = as_limpas(R); livro = chave(livro); visto = {chave(p) for p in provas}
    def uma(quantas):
        lg = ('pt', 'es')[quantas % 2]; limpa = R.choice(limpas[lg]); frase, feito = suja(R, limpa, lg); k = chave(frase)
        if not feito or k == chave(limpa) or k in visto or k in livro: return None
        visto.add(k); return {'frase': 'Língua: %s\nFala: %s' % (LINGUA[lg], frase), 'lingua': lg, 'gabarito': {'frase_limpa': limpa}, 'truques': feito}
    return enche(n, uma)


def as_limpas(R):
    """{a língua: as frases de cliente sem abreviação nem gíria}, só das situações guardadas para a prova: o que também está numa das outras fica fora"""
    L = {'pt': [], 'es': []}; do_treino = set()
    for r, lg in _do_cliente():
        if not _guardada(r): do_treino.update(j.strip().replace('{robo}', nome) for j in r.get('jeitos') or [] for nome in ('Luna', 'Lana')); continue
        for j in _os_jeitos(R, r):
            if 4 <= len(j.split()) <= 14 and not JA_SUJA.search(j) and '{' not in j and TEM_CURTO[lg].search(j): L[lg].append(j)
    return {lg: [j for j in J if j not in do_treino] for lg, J in L.items()}


def _guardada(r):
    """é das situações que o treino nunca vê (uma em cada dez, sempre as mesmas)? A divisão é por situação, e não por frase: os jeitos de uma são parecidos"""
    return zlib.crc32(('%s|%s' % (r.get('oficio'), r.get('situacao') or r.get('assunto'))).encode()) % 10 == 0


def suja(R, frase, lg):
    """a frase limpa, escrita por quem tem pressa → (a frase suja, o que se fez nela)"""
    feito = []
    for cheio, curto in R.sample(CURTO[lg], len(CURTO[lg])):
        if len(feito) >= 3: break
        if R.random() < .5 and re.search(r'\b%s\b' % re.escape(cheio), frase, flags=re.I): frase = re.sub(r'\b%s\b' % re.escape(cheio), curto, frase, count=1, flags=re.I); feito.append('abrev')
    palavras = frase.split(); compridas = [i for i, w in enumerate(palavras) if len(w) >= 6 and w.isalpha()]
    if compridas and R.random() < .6: i = R.choice(compridas); palavras[i] = erra_a_letra(R, palavras[i]); frase = ' '.join(palavras); feito.append('letra')
    if R.random() < .7: frase = ''.join(c for c in unicodedata.normalize('NFD', frase) if unicodedata.category(c) != 'Mn'); feito.append('acento')
    if R.random() < .6: frase = frase.lower().rstrip('.!?¿¡'); feito.append('caixa')
    if R.random() < .15: frase = re.sub(r'(\w)\b', lambda m: m.group(1) * 3, frase, count=1); feito.append('repete')
    return frase, feito


def erra_a_letra(R, w):
    """a palavra com um erro de dedo: some uma vogal, duas letras trocam de lugar, ou uma se repete"""
    erro = R.choice(['vogal', 'troca', 'dupla'])
    if erro == 'vogal':
        vogais = [k for k in range(1, len(w) - 1) if w[k] in 'aeiouáéíóúãõ']
        if not vogais: return w
        k = R.choice(vogais); return w[:k] + w[k + 1:]
    if erro == 'troca': k = R.randrange(1, len(w) - 2); return w[:k] + w[k + 1] + w[k] + w[k + 2:]
    k = R.randrange(1, len(w) - 1); return w[:k] + w[k] + w[k:]


# ── PORTUGUÊS OU ESPANHOL ───

def gerar_lingua(n, provas=(), semente=1, livro=''):
    """n falas de cliente num site em português ou em espanhol → as perguntas: o certo é a língua da fala, se ela a mostra; senão, a do site"""
    R = random.Random(semente); falas = de_cada_lingua(R); livro = chave(livro); escritas = {chave(p) for p in provas}; visto = set()
    def uma(_):
        site = R.choice(['pt', 'es']); x = R.random(); molde = 'igual' if x < .6 else 'muda' if x < .85 else 'sem-sinal'
        certa = {'pt': 'es', 'es': 'pt'}[site] if molde == 'muda' else site
        fala = R.choice(SEM_SINAL if molde == 'sem-sinal' else falas[certa])
        if molde != 'sem-sinal' and R.random() < .45: fala, _f = suja(R, fala, certa)
        k = chave(fala)
        if k in escritas or molde != 'sem-sinal' and (k in visto or k in livro): return None      # as curtas são poucas: podem repetir
        visto.add(k); return {'frase': 'Site em: %s\nFala: %s' % (LINGUA[site], fala), 'lingua': certa, 'gabarito': {'lingua': LINGUA[certa]}, 'molde': molde}
    return enche(n, uma)


def de_cada_lingua(R):
    """{a língua: as frases de cliente escritas nela}: a que está na ficha da língua errada não serve de resposta certa"""
    L = {'pt': [], 'es': []}
    for r, lg in _do_cliente():
        L[lg] += [j for j in _os_jeitos(R, r) if '{' not in j and len(j.split()) >= 3 and intelecto.lingua(j) == lg]
    return L


# ── AS FRASES DE CLIENTE DA MEMÓRIA ───

def _do_cliente(): return ((r, r['lingua']) for r in medir.situacoes() if r.get('lingua') in LINGUA and r.get('para') in ('cliente', 'todos'))
def _os_jeitos(R, r): return [j.strip().replace('{robo}', R.choice(['Luna', 'Lana'])) for j in r.get('jeitos') or []]      # com o nome de uma das robôs no lugar dele
