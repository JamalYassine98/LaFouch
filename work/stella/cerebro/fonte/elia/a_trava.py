"""⛨ A TRAVA DO VERSÍCULO. Quem escreve a fala (o Intelecto, a cabeça) lê o texto na mesa, e pode copiá-lo com um erro, dar o endereço trocado, ou inventar uma frase que soa bem. A fala passa por aqui antes de
sair, sempre: o que é da Bíblia vira a marca, e quem põe o texto é o programa; o que não é não sai como se fosse. É a página "Confere cada versículo" do circuito.

    a fala → as marcas → o que está entre aspas → o que foi escrito sem aspas → ◇ cada um é mesmo da Bíblia? vira a marca do certo · não é: é riscado
           → frase por frase: a que traz o que não existe não sai → ◇ sobrou alguma coisa? → cada versículo no lugar → ◇ a pergunta da aula continua?

O que já foi conferido sai de vista enquanto se olha o resto: no texto fica só um número, e a lista `fora` guarda o que ele é: ('r', o endereço) · ('t', as aspas que ficam) · ('x', o que não sai, e por quê)."""
import collections, re
from intelecto import lingua, lista
from .a_aula_do_dia import pergunta_no_ar
from .a_busca import SEM_DUVIDA, procura, versiculos
from .a_medida import CERTO, parecidas
from .as_marcas import MARCA, NO_AR, marca, marcados, no_ar
from .as_palavras import DE_UM_TEXTO, todas
from .o_endereco import enderecos, nao_e_livro
from .o_texto import lingua_de, versiculo

NEGA = re.compile(r'\bn[aã]o (?:est[aá]|existe|tem|h[aá]|consta|aparece|veio|vem|[eé] (?:d[ao]|uma? (?:frase|vers))|achei|encontrei)\b|\bditados?\b|\btermina (?:no|en el)\b|\bno (?:est[aá]|existe|hay|es de)\b|\brefr[aá]n\b', re.I)      # ela está dizendo que NÃO está
CITA = re.compile(r'(?:\best[aá] escrito|\b(?:b[ií]blia|escrituras?|palavra(?: de deus)?|salmos?|vers[ií]culo|prov[eé]rbios?|paulo|pablo|jesus|jes[uú]s|deus|dios|(?-i:SENHOR)|davi|david|salom[aã]o|pedro|jo[aã]o|juan|mois[eé]s|isa[ií]as|tiago)\b'
                  r'[^.:!?“"«]{0,60}\b(?:diz|disse|dizia|escreve|escreveu|fala|falou|ensina|promete|prometeu|dice|dijo|escribe|escribi[oó])\b)[^.:!?“"«]{0,30}[:,]?\s*$', re.I)      # e aqui, que está
ENTRE_ASPAS = re.compile(r'[“"«]([^“”"«»\n]{8,})[”"»]')
A_MARCA_DE_FORA = re.compile(r'\ue000(\d+)\ue001')
NAO_ESTA = {'pt': 'Essa frase não está na Bíblia, senhor.', 'es': 'Esa frase no está en la Biblia, señor.'}
PERTO = 14                       # até quantas letras separam um endereço do versículo que vem depois dele

_Fala = collections.namedtuple('_Fala', 'dela pergunta fora')      # o que ela escreveu · o que ele tinha dito · o que já foi conferido


def trava(fala, pergunta='', a=None, segue=False):
    """A FALA DELA, CONFERIDA COM O TEXTO. pergunta = o que ele disse (as palavras dele, entre aspas, ficam, se ela não disser que são da Bíblia) · a = a aula com a pergunta no ar · segue = quem chama sabe que
    ele não a respondeu → a fala, ou '' quando não sobrou nada dela e ele não tinha perguntado de um texto: quem chama manda pensar de novo"""
    F = _Fala(fala, pergunta, []); lg = lingua_de(fala, pergunta); t = str(fala or '').strip(); trouxe_a_marca = bool(NO_AR.search(t))
    t = guarda_as_marcas(F, NO_AR.sub('', t)); t = entre_aspas(F, t); t = sem_aspas(F, t); t, cortou = frase_por_frase(F, t, lg)
    if cortou is not None and not re.search(r'\w', t):      # a fala era só aquilo
        t = nada_sobrou(F, cortou, lg)
        if not t: return ''
    t = poe_os_cartoes(F, t, lg)
    if a_pergunta_continua(t, a, trouxe_a_marca, segue): t += ' ' + no_ar(a)
    return _arruma(t)


def _tira_de_vista(F, tipo, x): F.fora.append((tipo, x)); return '\ue000%d\ue001' % (len(F.fora) - 1)


# ── AS MARCAS, E O QUE ESTÁ ESCRITO ─────────────────────────────────────────────────────────────────────

def guarda_as_marcas(F, t):
    """as que ela pôs: o endereço que existe sai de vista; o que não existe é riscado; o do capítulo inteiro fica escrito; a que não tem endereço some"""
    def guarda(m):
        e = next(iter(enderecos(m.group(1))), None)
        if not e: return ''
        if e['porque']: return _tira_de_vista(F, 'x', e['porque'])
        return _tira_de_vista(F, 'r', e['r']) if e['de'] else e['r']
    return MARCA.sub(guarda, t)


def entre_aspas(F, t):
    i = 0
    while m := ENTRE_ASPAS.search(t, i):
        fica, fim, ao_lado = confere(F, t, *m.span(), m.group(1), True) or (_tira_de_vista(F, 't', m.group()), m.end(), None)
        t = t[:m.start()] + fica + t[fim:]; i = m.start() + len(fica)
        if ao_lado: de, ate, certo = ao_lado; t = t[:de] + certo + t[ate:]; i = 0      # o endereço ao lado era de outro versículo
    return t


def sem_aspas(F, t):
    """uma, duas ou três frases seguidas que são um versículo ("está escrito: …" · "Romanos 13:10 — …")"""
    for n in (3, 2, 1):
        P = [x.span() for x in re.finditer(r'[^.!?\n\ue000\ue001]*[^\s.!?\ue000\ue001][.!?]*|\ue000\d+\ue001', t)]
        for k in range(len(P) - n, -1, -1):
            x = _frases_sem_aspas(F, t, P[k][0], P[k + n - 1][1], n)
            if x: i, fica, fim = x; t = t[:i] + fica + t[fim:]; break
    return t


def _frases_sem_aspas(F, t, i, j, n):
    """→ (de onde, o que fica no lugar, até onde), ou None: não é um versículo, ou não se mexe"""
    s = t[i:j]
    if '\ue000' in s or '\n' in s: return None
    c = re.match(r'(?:.*?[^\d]:|.*?\d\s*[—–-])\s+', s); q = s[c.end():] if c else s.lstrip(); i = j - len(q); e = next(iter(enderecos(c.group())[-1:]), None) if c else None      # o que vem antes dos dois-pontos, ou do endereço, não é do texto
    if len(lista(q)) < (3 if c else 6): return None
    V = procura(q, 1); certo = V and V[0][0] >= SEM_DUVIDA and len(todas(q)) >= 0.6 * len(todas(V[0][2])) or e and e['de'] and not e['porque'] and _e_deste(F, q, e['r'])
    x = confere(F, t, i, j, q, False) if certo or n == 1 and c and CITA.search(c.group()) else None
    return x and (i, x[0], x[1])


# ── ◇ É MESMO DA BÍBLIA? ──────────────────────────────────────────────────────────────────────────────

def confere(F, t, i, j, q, aspas):
    """q = o que está escrito em t, de i a j, e pode ser da Bíblia → (o que fica no lugar, até onde, o endereço ao lado a trocar: (de, até, o certo), ou None); None: não se mexe"""
    comeca = max(t.rfind(x, 0, i) for x in '.!?\n') + 1; antes, depois = t[comeca:i], t[j:j + 40]
    if NEGA.search(antes) or NEGA.search(depois): return None
    colado = len(' '.join(todas(q))) and re.match(r'[\s.,;:—–-]*\(?', depois).end()
    A = [e for e in enderecos(antes)[-1:] if len(antes) - e['onde'][1] <= PERTO]; D = [e for e in enderecos(depois)[:1] if e['onde'][0] <= colado]
    e = next((e for e in A + D if not e['porque'] and e['de']), None); cita = bool(A or D or CITA.search(antes) or nao_e_livro(antes) or nao_e_livro(depois))
    if not cita and _esta_em(q, F.pergunta): return None      # as palavras dele, repetidas (e não como se fossem da Bíblia)
    r = _qual(F, q, e, cita)
    if not r and not cita: return None      # aspas que não são de versículo
    if r and aspas and not e and len(todas(q)) < 6 and _esta_em(q, versiculo(r, lingua_de(q, F.dela))['t']): return None      # umas palavras do texto, exatas, dentro da explicação
    fim = j + (D[0]['onde'][1] + (depois[D[0]['onde'][1]:][:1] == ')') if D and not A else 0)
    if not r and not e: return _tira_de_vista(F, 'x', ''), fim, None      # é dita da Bíblia, e não está nela
    no_meio = aspas and not A and re.search(r'\w\s*$', antes)      # Jesus disse "…", e → Jesus disse o que está em João 13:34, e
    fica = (('lo que está en ' if lingua(t) == 'es' else 'o que está em ') if no_meio else '') + _tira_de_vista(F, 'r', r or e['r'])
    return fica, fim, (comeca + A[0]['onde'][0], comeca + A[0]['onde'][1], r) if r and A and r != A[0]['r'] else None


def _qual(F, q, e, cita):
    """o versículo que é q: o do endereço ao lado (e), ou o mais parecido, se passa da nota → o endereço, ou None"""
    if e and _e_deste(F, q, e['r']): return e['r']
    V = procura(q, 1); return V[0][1] if V and V[0][0] >= (CERTO if cita else SEM_DUVIDA) and len(todas(q)) >= (3 if cita else 5) else None


def _e_deste(F, q, r): lg = lingua_de(q, F.dela); return versiculos(lg).mede(q)(versiculo(r, lg)['t']) >= CERTO
def _esta_em(q, t): return ' %s ' % ' '.join(todas(q)) in ' %s ' % ' '.join(todas(t))      # as mesmas palavras, juntas


# ── FRASE POR FRASE ────────────────────────────────────────────────────────────────────────────────

def frase_por_frase(F, t, lg):
    """a que traz o que não existe não sai, nem a que vem logo depois falando dela ("Isso explica tudo.") → (o que fica, por que a primeira saiu; None: nenhuma saiu)"""
    diz = NAO_ESTA[lg] if ('x', '') in F.fora and _perguntou_de_um_texto(F) else ''; fica, cortou, saiu = [], None, False      # diz = ele perguntou de uma frase: no lugar dela, ela conta que não está
    for f in re.split(r'((?<=[.!?…])\s+|\n+)', t):
        if not f.strip(): fica.append(f); continue
        ruim = _o_que_nao_existe(F, f)
        if ruim is not None: cortou = cortou or ruim; saiu = True; f = diz if diz not in fica else ''
        elif saiu and '\ue000' not in f and re.match(r'(?:isso|isto|ess[ae]|est[ae]|assim|ou seja|por isso|é por isso|eso|esto|así|por eso)\b', f, re.I): f = ''
        else: saiu = False
        fica.append(f)
    return ''.join(fica), cortou


def _o_que_nao_existe(F, f):
    """o que esta frase traz e não existe → o porquê ('' = a citação que não está na Bíblia), ou None. A frase que diz justamente que não existe fica"""
    ruim = next((x for tipo, x in (F.fora[int(n)] for n in A_MARCA_DE_FORA.findall(f)) if tipo == 'x'), None)
    return ruim if ruim is not None or NEGA.search(f) else next((e['porque'] for e in enderecos(f) if e['porque']), nao_e_livro(f) or None)


def _perguntou_de_um_texto(F): return bool(DE_UM_TEXTO & set(todas(F.pergunta)))


def nada_sobrou(F, cortou, lg):
    """ele tinha perguntado do endereço: não existe, e por quê · da frase: não está na Bíblia · de texto nenhum: ''"""
    de_um_texto = _perguntou_de_um_texto(F)
    if cortou and (de_um_texto or enderecos(F.pergunta) or nao_e_livro(F.pergunta)): return 'Ese versículo no existe, señor.' if lg == 'es' else 'Esse versículo não existe: %s.' % cortou
    return NAO_ESTA[lg] if de_um_texto and not cortou else ''


# ── CADA VERSÍCULO NO LUGAR ───────────────────────────────────────────────────────────────────────────

def poe_os_cartoes(F, t, lg):
    """o que estava fora de vista volta: cada versículo com a marca dele, uma vez só. No meio de uma frase fica o endereço, e o cartão vem depois dela"""
    saiu = []
    def volta(m):
        tipo, x = F.fora[int(m.group(1))]
        if tipo == 't': return x
        if x in saiu: return ''
        saiu.append(x); antes = A_MARCA_DE_FORA.sub('', re.split(r'[.!?\n]', t[:m.start()])[-1]).strip()
        return ' %s ' % marca(x) if not antes or antes[-1] in ':—–' else versiculo(x, lg)['r'] + '\ue002' + marca(x) + '\ue003'
    t = A_MARCA_DE_FORA.sub(volta, t)
    while m := re.search(r'\ue002(.*?)\ue003', t): t = _depois_da_frase(t, m)
    for r in saiu: t = re.sub(r'(^|[.!?\n]\s*)%s\s*[:.—–-]*\s*(?=VERSICULO\{%s\})' % (re.escape(r), re.escape(r)), r'\1', t)      # só o endereço, e logo o cartão: o cartão já o mostra
    t = re.sub(r'(VERSICULO\{[^{}]*\})[\s.]*(?:(?:Ele|Ela|Él|O texto|El texto|que)\s+)?(?:diz|dice)\s+que\b', lambda m: m.group(1) + (' Dice que' if lg == 'es' else ' Ele diz que'), t)      # depois do cartão começa outra frase
    t = re.sub(r'(VERSICULO\{[^{}]*\})(?:[\s.]*(?:(?:Ele|Ela|Él|O texto|El texto|que)\s+)?(?:diz|dice)\b)?\s*[:.]*(?=\s|$)', r'\1', t)      # "VERSICULO{…} diz:" copiado da mesa: o texto virou o cartão, e o "diz:" sobrava
    return re.sub(r'\b([Ss])enhor\b', r'\1eñor', MARCA.sub(lambda m: marca(enderecos(m.group(1))[0]['r'], lg), t)) if lg == 'es' else t      # a fala é em espanhol: o cartão também, e "señor"


def _depois_da_frase(t, m):
    """o cartão que caiu no meio de uma frase (m) vai para depois do fim dela"""
    resto = t[m.end():]; k = re.match(r'(?!\s+[A-ZÀ-Ú])[^.!?\n\ue002]*[.!?]?|', resto).end(); f = resto[:k].rstrip()
    return t[:m.start()] + f + ('' if f[-1:] in ('.', '!', '?') else '.') + ' ' + m.group(1) + ' ' + resto[k:].lstrip(' ')


def a_pergunta_continua(t, a, trouxe_a_marca, segue):
    """◇ a pergunta da aula continua no ar? A fala que diz que guardou acolheu a resposta; a que só mostra o versículo que liga, também, se não trouxe a marca"""
    if not pergunta_no_ar(a) or re.search(r'\bguard(?:ei|é)\b', t, re.I): return False
    fim = next(iter(re.findall(r'[^.!?\n]*\?', t)[-1:]), ''); de_novo = fim and any(parecidas(fim, q) for q in re.findall(r'[^.!?…]+\?', a.get('ajuda', '')) + [a['pergunta']])      # ela terminou fazendo a pergunta outra vez
    return trouxe_a_marca or a['liga'] not in marcados(t) and (segue or de_novo)


def _arruma(t):
    if not re.search(r'\bam[eé]n?m?\b', t, re.I): t = re.sub(r'(?<=, )(S)(?=enhor\b|eñor\b)', 's', t)      # no meio da frase, "senhor" é o dono: com letra grande, só na oração
    return re.sub(r' *\n *', '\n', re.sub(r'[ \t]{2,}', ' ', re.sub(r'\s+([.,;!?])', r'\1', t))).strip()
