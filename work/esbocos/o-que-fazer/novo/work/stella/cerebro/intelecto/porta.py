import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO DA FRASE — a porta única de LER a frase de quem fala (aprovado 11/12, "o leitor da frase"; dono 12/12: "você pode fazer, esta
# livre"; o lugar: o cérebro, plano da organização item 10, família 8). Leia: LEIA.md. Três regras do circuito: só o intelecto lê a frase · só
# a escada chama motor · só a memória guarda — o intelecto NÃO guarda nada: os nomes das fichas, os jeitos e as respostas moram na memória.
# PARTE 1 (12/12): as palavras da frase num lugar só (antes em memoria/aprende.py, e a medida de "é a mesma coisa" em escola/estudo.py),
# SEM CORTAR O QUE MUDA O SENTIDO — o defeito achado ao simular a colheita na memória (12/12): a limpeza jogava fora "não" (não entendi =
# entendi), "para" ("para tudo" virava só "tudo" e respondia a "tudo bem?") e "você"; e o "no" do espanhol (no entendí = entendí).
import re, unicodedata, functools

# AS GÍRIAS E ABREVIAÇÕES de quem escreve rápido viram a palavra inteira (dono 10/12 09:02: o "tá" no lugar de "está" quebrou a ordem). O
# DICIONÁRIO É UM SÓ e é DADO, não programa (dono 17/12 18:53–18:55, aprovado): escola/intelecto/palavras.jsonl, nas duas línguas, levado ao
# cérebro em lingua.json (escola/lingua_vocab.py) junto com as palavras de cada língua — _vocabulario(), abaixo, lê os dois.
_CURTAS = {'oi', 'ok', 'no'}   # as palavras de 2 letras que dizem alguma coisa (o "no" do espanhol é o NÃO); as outras são ruído


def _nomes():   # os nomes de chamar os robôs não são o pedido (o "{robo}" dos jeitos): a lista é a da casa e a do "a quem é" (central/quem.py)
    try:
        sys.path.insert(0, casa.central()); from quem import OUTROS
        return {n for v in OUTROS.values() for n in v}
    except Exception: return set(casa.ROBOS) | {'stella'}


# as palavras VAZIAS: o que liga a frase e não diz nada. NÃO entram aqui o que muda o sentido: não/nunca/nem, para, você, no (espanhol).
VAZIAS = {casa.sem_acento(w) for w in ('a o e de do da dos das que em na um uma com por se é me te eu ele ela isso esse essa tela senhor '
                                       'senhora por favor aperte aperta toque toca abre abra').split()} | _nomes()


def lista(t):
    """as palavras da frase NA ORDEM: sem o plural ("ajuste" = "ajustes"), sem acento ("inventário" = "inventario"), com a abreviação por
    extenso ("qnto" = "quanto", "kd vc" = "cade voce") e sem as VAZIAS"""
    t = casa.sem_acento((t or '').lower())
    W = (x for w in re.findall(r'[a-z0-9]+', t) for x in casa.sem_acento(inteira(w)).split())
    return [(w[:-1] if len(w) > 4 and w.endswith('s') else w) for w in W if (len(w) > 2 or w in _CURTAS) and w not in VAZIAS]


@functools.lru_cache(maxsize=1 << 20)
def palavras(t):
    """as palavras da frase, sem ordem. A FRASE JÁ LIDA NÃO SE LÊ DE NOVO (dono 25/12 03:27, a espera das respostas): a cada ficha nova o mapa da
    memória (aprende._mapa_fichas, _mapa_licoes) relia as ~140 mil frases dela do zero, e quem falava nessa hora esperava. A memória tinha um
    guardador próprio para isso (aprende._pal), que se esvaziava a cada mapa: saiu — quem lê é que lembra, aqui, para todos."""
    return frozenset(lista(t))


_ENDERECO = re.compile(r'(.*\S) (\([^()]* · [^()]* · [^()]*\))')
def chave(nome):
    """a mesma coisa escrita de qualquer jeito ("Formato de Rosto" = "formato do rosto"). O endereço de uma ficha, "(ofício · língua · para quem)", não é palavra do nome e fica inteiro no fim:
    "atender-em-portugues (todos · espanhol · …)" não é "atender-em-espanhol (todos · português · …)" (até 26/12 era, e as duas viravam uma ficha só)"""
    m = _ENDERECO.fullmatch(str(nome or '').strip()); return ' '.join(sorted(palavras(m.group(1) if m else nome))) + (' ' + m.group(2) if m else '')


def inteira(w, lg=None):
    """a escrita rápida de quem fala → a palavra inteira, pelo dicionário de gírias e abreviações ("vc" → "você", "bn" → "bien"). lg = a língua
    da frase: a palavra sai NESSA língua e a escrita que essa língua não tem fica como veio ("tu" numa frase em espanhol é "tu"); sem lg
    (a chave de um nome, a frase sem marca de língua), a do dicionário — o português primeiro. O que não é do dicionário volta como veio."""
    p = _vocabulario()[1].get(casa.sem_acento(w.lower()))
    return w if not p else (p.get(lg) or w) if lg else (p.get('pt') or p.get('es'))


def por_extenso(t, lg=None):
    """a frase de quem fala, com as gírias e abreviações escritas por inteiro e o resto como veio ("Kd vc?" → "cadê você?"): é assim que ela
    vai ao CÉREBRO — o cérebro lia "Kd você?" como um "como vai" (10/12 11:14). A LÍNGUA VEM PRIMEIRO, a troca depois (17/12): a língua é a
    da frase como o cliente escreveu, e cada escrita vira a palavra dessa língua ("tb" → "también" numa frase em espanhol). O que fica guardado
    é o original."""
    lg = lg or lingua(t)
    return re.sub(r'[^\W_]+', lambda m: inteira(m.group(0), lg), t or '')


def perto(a, b):
    """a e b diferem em UMA letra (trocada, a mais, a menos) ou em duas vizinhas invertidas: "entrga", "entregga", "entrgea" = "entrega" """
    if a == b or abs(len(a) - len(b)) > 1: return False
    if len(a) == len(b):
        d = [i for i in range(len(a)) if a[i] != b[i]]
        return len(d) == 1 or (len(d) == 2 and d[1] == d[0] + 1 and a[d[0]] == b[d[1]] and a[d[1]] == b[d[0]])
    if len(a) > len(b): a, b = b, a
    i = next((k for k in range(len(a)) if a[k] != b[k]), len(a))
    return a[i:] == b[i + 1:]


# "DIZEM A MESMA COISA" (o molde do estudo 1b, dono 12/12 05:32; antes em escola/estudo.py): a parte das palavras em comum, nos dois sentidos
MESMA = 0.5


def semelhanca(a, b):
    """quanto de a está em b (palavras em comum ÷ palavras de a)"""
    q = palavras(a)
    return len(q & palavras(b)) / len(q) if q else 0.0


def mesma_coisa(a, b, minimo=MESMA): return min(semelhanca(a, b), semelhanca(b, a)) >= minimo   # nos dois sentidos: uma não cabe só por ser maior


# A LÍNGUA DA FRASE: cada palavra PESA pelo quanto aparece numa língua e na outra, contado em todas as frases da memória (lingua.json, "pesos": a mais = português, a menos = espanhol; escola/
# lingua_vocab.py), e a escrita própria de cada uma (ã õ ç · ¿ ¡ ñ). Frase sem marca de nenhuma ("ok", "Romanos 3:31") = None: quem usa decide o empate. Até 26/12 eram duas listas escritas à mão:
# "algo", "casa" e "nada" só contavam para o espanhol, e uma pergunta em português com "algo" voltava em espanhol.
def _vocabulario():
    """(o peso de cada palavra, o dicionário de gírias e abreviações) — lingua.json, feito do material da escola por escola/lingua_vocab.py"""
    global _VOC
    if _VOC is None:
        try:
            import json, os; d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lingua.json'), encoding='utf-8')); _VOC = (d['pesos'], d['palavras'])
        except Exception: _VOC = ({}, {})
    return _VOC


_VOC = None


def girias(lg='pt'):
    """O DICIONÁRIO DE GÍRIAS E ABREVIAÇÕES como a memória o guarda → {a escrita rápida: a palavra inteira}, nesta língua (o mesmo que
    inteira() e por_extenso() usam para ENTENDER; a Fonte o entrega para RESPONDER: fonte/ferramentas, a consulta "girias" — 19/12)."""
    return {w: v[lg] for w, v in _vocabulario()[1].items() if v.get(lg)}


def as_palavras(frase):
    """as palavras da frase como foram escritas, em minúsculas e uma vez cada (a conta dos pesos da língua: aqui e na escola/lingua_vocab.py). A marca não é palavra da frase:
    VERSICULO{1 João 4:8} vale nas duas línguas, e o {robo} dos jeitos também"""
    return set(re.findall(r"[a-zàáâãäéêíóôõöúüçñ]+", re.sub(r'[A-ZÍ]*\{[^{}]*\}', ' ', str(frase or '')).lower()))


def lingua(frase, fio=()):
    """em que língua ele fala → 'pt', 'es' ou None (marca nenhuma: quem usa decide o empate). É a desta frase; a que não diz ("ok", "Romanos 3:31") segue a última fala dele que disse
    (fio = a conversa até aqui, memoria/bibliotecaria.fio)"""
    V = _vocabulario()[0]
    for t in [frase] + [x for q, x in reversed(fio) if q in ('dono', 'cliente')]:
        f = str(t or '').lower(); n = sum(V.get(w, 0) for w in as_palavras(t)) + 3 * len(re.findall('[ãõç]', f)) - 3 * len(re.findall('[¿¡ñ]', f))
        if abs(n) >= 1: return 'pt' if n > 0 else 'es'
