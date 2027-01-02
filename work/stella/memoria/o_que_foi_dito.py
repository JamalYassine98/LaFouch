"""O QUE FOI DITO: a conversa inteira está guardada, palavra por palavra (conversa), e a mesa de quem pensa é pequena. Daqui vêm os MOMENTOS que batem com o que se quis lembrar e com a fala de agora.
    os momentos (a fala e a resposta; a mesma pergunta, feita outra vez, é um só, com a última resposta que não foi um “não sei”) → a nota de cada um (as palavras raras em comum) → fora a mesma pergunta → os que chegam perto do que mais bate → como foram ditos, dizendo de quem é cada frase"""
import calendar, collections, datetime, math, re, time
import casa, fio_da_conversa, conversa
from estudo import NAO_SEI

RARA = .35                       # o peso de uma palavra = o quanto ela é rara no histórico, de 0 (está em todo momento) a 1 (num só); abaixo disto ela é de toda hora, e não conta
MESMA, PERTO = .7, .6            # a fala de antes é a MESMA pergunta quando 7 em 10 palavras dela estão na de agora · só vem o que chega a 6 décimos do que mais bate
HORA_PERTO = 60                  # "às 13:05": os momentos até uma hora antes ou depois, o mais perto primeiro
DITO, DITO_SO_A_FALA = .6, 1.3   # quanto um momento tem de bater para vir: com o que se QUIS lembrar, uma palavra rara basta; só com a fala dele, duas


def acha(lembrar, frase='', n=3, robo=casa.STELLA):
    """→ [uma frase por momento], o mais antigo primeiro (a fonte vem antes das perguntas sobre ela). robo = quem lê: "eu respondi" é só a resposta DELE; a de outro vem com o nome de quem a deu"""
    from intelecto.porta import palavras
    wl, wf = palavras(lembrar or ''), palavras(frase or '')
    if not (wl or wf): return []
    L = _momentos(' '.join((frase or '').split())); dia, hora = o_dia(lembrar) if o_dia(lembrar)[0] else o_dia(frase)
    if dia and L:
        D = [x for x in L if _hora(x[0][1]).date() == dia]
        if not D: return [_sem_esse_dia(dia, min(_hora(x[0][1]) for x in L))]
        if hora is not None:
            longe = lambda x: abs(_hora(x[0][1]).hour * 60 + _hora(x[0][1]).minute - hora); D = sorted((x for x in D if longe(x) <= HORA_PERTO), key=longe)[:n] or D
            return [_como_foi_dito(*x, robo) for x in sorted(D, key=lambda x: str(x[0][1]))[:n]]
        L = D
    P = [palavras(' '.join(v)) for _, v in L]; conta = collections.Counter(k for p in P for k in p); lg = math.log(max(2, len(L)))
    nota = lambda w, p: sum(v for v in (math.log(len(L) / conta[k]) / lg for k in w & p) if v >= RARA)
    def a_mesma_pergunta(i): w = palavras(L[i][1][0]); return bool(wf) and len(w & wf) >= MESMA * max(1, len(w))
    N = sorted(((nota(wl, p) + nota(wf, p) / 2, len(L[i][1][0]), i) for i, p in enumerate(P) if (nota(wl, p) >= DITO or nota(wf, p) >= DITO_SO_A_FALA) and not a_mesma_pergunta(i)), reverse=True)
    return [_como_foi_dito(*L[i], robo) for _, _, i in sorted((x for x in N if x[0] >= PERTO * N[0][0]), key=lambda x: str(L[x[2]][0][1]))[:n]] or [_como_foi_dito(*x, robo) for x in sorted(L, key=lambda x: str(x[0][1]))[:n] if dia]


def o_dia(t):
    """O DIA E A HORA QUE A FALA DIZ: "29/12", "dia 29", "ontem", "às 13:05" → (o dia, os minutos desde a meia-noite); (None, None) = não diz dia nenhum. Sem o ano, é o mais perto que já passou. "1/2 xícara" não é dia"""
    t = (t or '').lower(); hoje = _hoje(); d = None
    if re.search(r'\banteontem\b', t): d = hoje - datetime.timedelta(2)
    elif re.search(r'\bontem\b', t): d = hoje - datetime.timedelta(1)
    elif m := re.search(r'(?:\b(?:dia|em|no|do|de) |\b(?=\d\d/|\d/\d+/))(\d{1,2})/(\d{1,2})(?:/(\d{4}|\d{2}))?(?![/\d])', t) or re.search(r'\bdia (\d{1,2})\b()()(?! de )', t):
        for volta in range(13):
            mes = int(m[2]) if m[2] else (hoje.month - volta - 1) % 12 + 1; ano = int(m[3]) % 100 + 2000 if m[3] else hoje.year - (volta if m[2] else (hoje.month - volta - 1) // 12 * -1)
            try: d = datetime.date(ano, mes, int(m[1]))
            except ValueError: continue
            if d <= hoje or m[3]: break
            d = None
    h = re.search(r'\b([01]?\d|2[0-3])(?::|h)([0-5]\d)?\b', t) if d else None
    return d, int(h[1]) * 60 + int(h[2] or 0) if h else None


def _hoje(): return datetime.date.today()
def _hora(em): return datetime.datetime.fromtimestamp(calendar.timegm(time.strptime(str(em)[:19], '%Y-%m-%dT%H:%M:%S')))


def _sem_esse_dia(dia, comeco):
    """não há nada desse dia, e ela tem de saber por quê: sem isto, dizia que não tem acesso ao próprio histórico, ou ia perguntar a outro (01/01)"""
    return 'no histórico da conversa não há nada de %s: %s' % (dia.strftime('%d/%m'), 'ele começa em %s, porque recomeçou nesse dia. O que foi dito antes eu não tenho, e é isso que digo a ele; outro robô também não tem' % comeco.strftime('%d/%m às %H:%M') if dia < comeco.date() else 'nesse dia ninguém conversou')


def _momentos(agora):
    """→ [((o robô, a hora, quem falou), [a fala, a resposta])], sem a fala de agora; a mesma fala em dois cadernos é um momento só. O que o robô disse sem ninguém perguntar é um momento dele.
    A resposta vem CONTADA por quem a deu ("sugeri um misto quente"); a que ninguém contou vem entre aspas, com as palavras dela"""
    from vontade import lembrar
    M, Q = {}, {}
    for r in fio_da_conversa.cadernos(casa.STELLA):
        for x in conversa.todas(r):
            if x.get('de') != 'dono': Q[r, x.get('em')] = (x.get('caso') or {}).get('quem')
            if (x.get('texto') or '').strip():
                t = ' '.join(re.sub(r'ARQUIVO\{[^}]*\}', '(uma foto)', x['texto']).split())
                M.setdefault((r, x.get('em')), ['', ''])[x.get('de') != 'dono'] = t if x.get('de') == 'dono' else lembrar.separa((x.get('caso') or {}).get('pensou'))[2] or '"%s"' % t[:250]
    U = {}
    for k, v in M.items():
        c = v[0] or k
        if (v[0] != agora or not v[0]) and not (c in U and U[c][1][1] and _nao_soube(v[1])): U[c] = ((*k, 'cliente' if Q.get(k) == 'cliente' else 'dono'), v)
    return list(U.values())


def _nao_soube(resposta): return not resposta or any(n in resposta.lower() for n in NAO_SEI)


def _quando(em):
    try: return time.strftime('%d/%m às %H:%M', time.localtime(calendar.timegm(time.strptime(str(em)[:19], '%Y-%m-%dT%H:%M:%S'))))
    except ValueError: return str(em)[:16]


def _como_foi_dito(chave, ditos, robo):
    """a linha diz de quem é cada parte: sem isso, o gosto que ELA disse voltava como coisa que ELE contou"""
    (r, em, quem), (dele, resposta) = chave, ditos; minha = r == robo; ele = 'o senhor' if quem == 'dono' else 'um cliente'
    partes = ['%s disse: "%s"' % (ele, dele[:600])] * bool(dele) + ['%s: %s' % ('eu respondi' if minha else '%s respondeu' % r.capitalize(), resposta)] * bool(resposta)
    return 'no histórico da conversa, em %s, %s%s' % (_quando(em), ' e '.join(partes), ' (a primeira fala é %s; a segunda é %s)' % ('DELE' if quem == 'dono' else 'de um cliente', 'MINHA: fui eu que disse, com palavras minhas, e ele já leu' if minha else 'de %s, e não minha nem dele' % r.capitalize()) if dele and resposta else '')
