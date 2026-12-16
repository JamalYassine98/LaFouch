import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO DA FRASE — a porta única de LER a frase de quem fala (aprovado 11/12, "o leitor da frase"; dono 12/12: "você pode fazer, esta
# livre"; o lugar: o cérebro, plano da organização item 10, família 8). Leia: LEIA.md. Três regras do circuito: só o intelecto lê a frase · só
# a escada chama motor · só a memória guarda — o intelecto NÃO guarda nada: os nomes das fichas, os jeitos e as respostas moram na memória.
# PARTE 1 (12/12): as palavras da frase num lugar só (antes em memoria/aprende.py, e a medida de "é a mesma coisa" em escola/estudo.py),
# SEM CORTAR O QUE MUDA O SENTIDO — o defeito achado ao simular a colheita na memória (12/12): a limpeza jogava fora "não" (não entendi =
# entendi), "para" ("para tudo" virava só "tudo" e respondia a "tudo bem?") e "você"; e o "no" do espanhol (no entendí = entendí).
import re, unicodedata

# as abreviações de quem escreve rápido viram a palavra inteira (dono 10/12 09:02: o "tá" no lugar de "está" quebrou a ordem)
_ABREV = {'vc': 'voce', 'vcs': 'voce', 'ce': 'voce', 'q': 'que', 'pq': 'porque', 'ta': 'esta', 'to': 'estou', 'tava': 'estava', 'qnto': 'quanto',
          'qto': 'quanto', 'qnt': 'quanto', 'qnd': 'quando', 'qdo': 'quando', 'tb': 'tambem', 'tbm': 'tambem', 'hj': 'hoje', 'pra': 'para',
          'pro': 'para', 'obg': 'obrigado', 'blz': 'beleza', 'msg': 'mensagem', 'td': 'tudo', 'n': 'nao', 'eh': 'e', 'cmg': 'comigo', 'mt': 'muito',
          'mto': 'muito', 'vlw': 'valeu', 'add': 'adicionar', 'info': 'informacao', 'tel': 'telefone', 'zap': 'whatsapp', 'wpp': 'whatsapp', 'whats': 'whatsapp',
          'kd': 'cade', 'cd': 'cade', 'tu': 'voce', 'aonde': 'onde', 'ond': 'onde', 'oq': 'que', 'oie': 'oi', 'oii': 'oi', 'ola': 'oi'}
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
    W = (_ABREV.get(w, w) for w in re.findall(r'[a-z0-9]+', t))
    return [(w[:-1] if len(w) > 4 and w.endswith('s') else w) for w in W if (len(w) > 2 or w in _CURTAS) and w not in VAZIAS]


def palavras(t): return set(lista(t))


def chave(nome): return ' '.join(sorted(palavras(nome)))   # a mesma coisa escrita de qualquer jeito ("Formato de Rosto" = "formato do rosto")


def por_extenso(t):
    """a frase de quem fala, com as abreviações escritas por inteiro e o resto como veio ("Kd vc?" → "cade voce?"): é assim que ela vai ao
    CÉREBRO — o cérebro lia "Kd você?" como um "como vai" (10/12 11:14). O que fica guardado é o original."""
    def um(m):
        w = m.group(0); return _ABREV.get(casa.sem_acento(w.lower()), w)
    return re.sub(r'[^\W_]+', um, t or '')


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


# A LÍNGUA DA FRASE (a fazer no plano do intelecto; a conta das marcas morava em central/ponte_stella.py até 12/12): as palavras que só o espanhol
# tem contra as que só o português tem, e a escrita própria de cada um (¿ ¡ ñ · ã õ ç). Frase sem marca nenhuma ("Pronto.") = None.
_ES = set('el los las y usted señor señora buenos buenas días día hola qué cuando cuándo quiera con en es soy estoy le lo del muy gracias aquí pero también hay mi su al un hablaré hablaremos diré puedo puede quiere tengo tiene ahora hoy mañana bien entendido gusto casa ojos abiertos ayudo nada sí quedo atento necesita necesite algo usted saludo respeto nombre conocer amiga amigo'.split())
_PT = set('o os as e você senhor senhora bom boa dia olá que quando quiser com em é sou estou lhe do da muito obrigado aqui mas também há meu seu ao um uma falarei direi posso pode quer tenho tem agora hoje amanhã bem entendi prazer não sim só já isso está'.split())


def _vocabulario():
    """as palavras só de cada língua, tiradas da colheita (lingua.json, feito por escola/lingua_vocab.py); sem o arquivo, só as listas pequenas daqui"""
    global _VOC
    if _VOC is None:
        try:
            import json, os; d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lingua.json'), encoding='utf-8')); _VOC = (set(d['es']), set(d['pt']))
        except Exception: _VOC = (set(), set())
    return _VOC


_VOC = None


def lingua_marcas(frase):
    """(as marcas do espanhol, as do português) na frase"""
    f = str(frase or '').lower(); P = set(re.findall(r"[a-záàâãéêíóôõúüçñ]+", f)); VE, VP = _vocabulario(); E, T = _ES | VE, _PT | VP   # só de um lado: está numa lista e não está na da outra língua
    es = len(P & (E - T)) + 2 * len(re.findall('[¿¡ñ]', f)) + len(re.findall(r'(?:ción|ciones|mente la|é[ms]ela|uste)\b', f))
    pt = len(P & (T - E)) + 2 * len(re.findall('[ãõç]', f)) + len(re.findall(r'(?:ção|ções|nh[oa]s?)\b', f))
    return es, pt


def lingua(frase):
    """'pt', 'es' ou None (sem marca de língua nenhuma — quem usa decide o empate)"""
    es, pt = lingua_marcas(frase); return 'es' if es > pt else 'pt' if pt > es else None
