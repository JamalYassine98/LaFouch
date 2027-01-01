"""A PROVA DA CONVERSA: a situação de conversa que espera na folha só entra se ela a reconhece, e se não rouba a frase de outra.

    separa GUARDADOS jeitos de cada uma: são as perguntas, e ela não os vê → põe as novas no índice da bibliotecária, só nesta conta
    → o Intelecto lê cada jeito com a mesa que a conversa montaria, em ordem sorteada → ◇ reconheceu na maioria?
    → e lê uma frase de cada uma das VIZINHAS mais perto dela → ◇ escolheu a nova onde acertava a velha? a nova é ladra
    → entram as que passaram; as outras voltam, com o que ela errou · o Intelecto não respondeu: a linha espera, e não se diz que ela errou

Nem a memória nem o índice de verdade são tocados. Quem lê é o dono da situação. A prova da escolha de ficha (prova_da_escolha) é a mesma, com outras perguntas. É a página "PROVA UMA
CONVERSA NOVA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import random
import numpy as np
import bibliotecaria, fichas as as_fichas, atendimento, intelecto, indice_do_sentido, saber_novo, leitor

GUARDADOS = 3                   # quantos jeitos de cada uma ficam de fora: as perguntas da prova dela
VIZINHAS = 2                    # quantas fichas de agora, as mais perto de cada nova, são perguntadas
CAMPOS = ('nomes', 'oficio', 'para', 'centro', 'contexto')      # o que o índice guarda de cada ficha

_lingua = lambda v: v['ficha'].get('lingua') or 'pt'


def que_se_perguntam(jeitos):
    """os jeitos que servem de pergunta, sozinhos: os de 3 palavras ou mais; não há nenhum ("buenas noches"), os de 2. Uma palavra só não diz de que se fala"""
    return [j for j in jeitos if len(j.split()) >= 3] or [j for j in jeitos if len(j.split()) == 2]


class NaoLeu(Exception): pass    # o Intelecto não respondeu
class Parou(Exception): pass     # mandaram parar


# ── A MONTAGEM ──────────────────────────────────────────────────────────────────────────────

def a_bibliotecaria():
    B = bibliotecaria.ligado()
    if not B: raise RuntimeError('sem a bibliotecária nesta máquina: a linha espera')
    return B


def nova(item, ficha, respostas, perguntas, vizinhas=None):
    """uma ficha como ela ficaria na memória, e o que se pergunta dela. vizinhas = as fichas que não podem perder a frase delas (sem dizer: as mais perto dela)"""
    dito = str(ficha.get('situacao') or ficha['assunto']).replace('-', ' ')
    return {'item': item, 'ficha': ficha, 'prova': perguntas, 'vizinhas': vizinhas, 'robo': casa.quem_le(ficha['oficio']), 'quem': 'cliente' if ficha.get('para') == 'cliente' else 'dono', 'certas': 0, 'errou': [], 'ladra': False, 'espera': None,
            'como_se_le': ({'oficio': ficha['oficio'], 'para': ficha.get('para') or '', 'situacao': dito, 'respostas': respostas[:2]}, ficha['nomes'] or [dito])}      # igual ao do índice de verdade (indice_do_sentido)


def ja_responde():
    """{a ficha: as respostas que ela já tem}"""
    return {x['ficha']: x['respostas'] for x in indice_do_sentido.ficha_a_ficha()}


def separa_as_perguntas(linhas, fichas):
    """de cada conversa da folha, os jeitos separados para a prova, e a ficha dela sem eles → [nova(…)]"""
    N, R = [], ja_responde()
    for it in linhas:
        x = saber_novo.frase(dict({k: v for k, v in it.items() if k != 'novo'}, colhido=it['novo']['colhido']), it['novo'].get('guarda'))
        J = [j for j in map(as_fichas.jeito, x['colhido'].get('jeitos') or []) if j]; servem = que_se_perguntam(J); perguntas = servem[::max(1, len(servem) // GUARDADOS)][:GUARDADOS]
        nome = as_fichas.nome_da_situacao(x); velha = fichas.get(intelecto.chave(nome)) or {}
        N.append(nova(it, {'assunto': nome, 'oficio': x['area'], 'nomes': sorted({*velha.get('nomes', ()), *(j for j in J if j not in perguntas)}), **{c: x[c] for c in atendimento.DA_COLHEITA if x.get(c)}},
                      list(R.get(nome) or []) + list(x['colhido'].get('respostas') or []), perguntas))
    return N


def monta_o_indice(B, novas):
    """B = a bibliotecária ligada → {a língua: (o índice de agora, o de ensaio, só o das novas)}. Numa língua que ainda não tem ficha nenhuma, o de ensaio são elas"""
    I = {}
    for lg in {_lingua(v) for v in novas}:
        delas = indice_do_sentido.gavetas(B['m'], {v['ficha']['assunto']: v['como_se_le'] for v in novas if _lingua(v) == lg}); agora = B['gavetas'].get(lg)
        if agora is None or not len(agora['nomes']): I[lg] = {k: delas[k][:0] for k in CAMPOS}, delas, delas; continue
        ficam = ~np.isin(agora['nomes'], delas['nomes'])
        I[lg] = agora, {k: np.concatenate([agora[k][ficam], np.asarray(delas[k], dtype=agora[k].dtype if agora[k].dtype.kind == 'f' else None)]) for k in CAMPOS}, delas
    return I


def a_de_todos(f, fichas):
    """a situação que ele diz do jeito dele (fichas.a_dele): na mesa vai a de todos, e reconhecê-la é acertar"""
    return as_fichas.gemea(f, casa.TODOS, {'chave': fichas}) or f


def _ele_ve(f, v):
    """quem lê a nova `v` tem esta ficha? As ordens de trabalho só vão à mesa de quem prova uma delas"""
    return (not atendimento.vai_a_mesa(v['ficha']) or atendimento.vai_a_mesa(f)) and as_fichas.do_robo(f, v['robo']) and as_fichas.para_quem(f, v['quem'])


# ── A LEITURA ───────────────────────────────────────────────────────────────────────────────

def le(frase, fichas, robo, quem):
    """o Intelecto lê a frase com estas fichas na mesa, como na conversa → a que ele escolheu, ou None: nenhuma, ou dúvida. O cliente não tem ferramentas: só a situação dele"""
    from fonte import o_que_fazer; from intelecto import ouvir
    if not fichas: return None
    i = ouvir.gaveta(frase, [as_fichas.candidata(f) for f in fichas], quem_responde=bibliotecaria.quem_responde(robo), teto=ouvir.DO_CATALOGO, faz=o_que_fazer.saidas(robo) if quem == 'dono' else (), quem=quem)
    if i is None: raise NaoLeu(ouvir.ultima())
    return None if i is False else fichas[i]


class _Leituras:
    """as leituras de uma prova: o índice de agora e o de ensaio, e quantas já se fizeram"""

    def __init__(p, novas, velhas, B, para):
        p.novas, p.velhas, p.B, p.para = novas, velhas, B, para; p.I = monta_o_indice(B, novas); p.com_elas = dict(velhas, **{intelecto.chave(v['ficha']['assunto']): v['ficha'] for v in novas})
        p.sorteia, p.vistas, p.n = random.Random(24), set(), 0

    def mesa(p, frase, v, indice, fichas):
        """as fichas que a conversa poria diante dele para esta frase, em ordem sorteada"""
        from intelecto import ouvir
        s = indice_do_sentido.notas(indice, leitor.le(p.B['m'], [frase])[0], v['robo'], v['quem'])
        F = [fichas.get(intelecto.chave(str(indice['nomes'][i]))) for i in np.argsort(-s)[:2 * ouvir.DO_CATALOGO] if s[i] > -9]
        F = [f for f in F if f and _ele_ve(f, v) and (f['oficio'] == casa.TODOS or a_de_todos(f, fichas) is f)][:ouvir.DO_CATALOGO]
        p.sorteia.shuffle(F); return F

    def le(p, frase, v, fichas):
        if p.para(): raise Parou()
        p.n += 1; return le(frase, fichas, v['robo'], v['quem'])

    def as_dela(p, v):
        """◇ RECONHECEU A NOVA?"""
        certa = a_de_todos(v['ficha'], p.com_elas)
        for j in v['prova']:
            g = p.le(j, v, p.mesa(j, v, p.I[_lingua(v)][1], p.com_elas))
            if g is certa: v['certas'] += 1
            else: v['errou'].append({'caso': j, 'disse': g['assunto'] if g else 'nenhuma'})

    def as_das_vizinhas(p, v):
        """◇ ROUBOU? a frase de uma ficha de hoje, que ela acertava, e agora escolhe uma nova"""
        agora, ensaio, _ = p.I[_lingua(v)]
        for w, j in p.vizinhas(v):
            na_mesa = p.mesa(j, v, ensaio, p.com_elas)
            if not any(f is y['ficha'] for f in na_mesa for y in p.novas): continue      # nenhuma nova foi à mesa desta frase: nada mudou para ela
            g = p.le(j, v, na_mesa); ladras = [y for y in p.novas if g is y['ficha']]
            antes = p.le(j, v, p.mesa(j, v, agora, p.velhas)) if ladras else None
            if antes and antes['assunto'] == w['assunto']:
                for y in ladras: y['ladra'] = True; y['errou'].append({'caso': j, 'disse': 'era de "%s" e ela escolheu a nova' % w['assunto']})

    def vizinhas(p, v):
        """as VIZINHAS fichas de agora mais perto dela (ou as que a linha diz), e a frase mais comprida de cada uma → [(a ficha, a frase)]. A que outra nova já perguntou não conta"""
        agora, _, delas = p.I[_lingua(v)]; f, R, n = v['ficha'], [], 0; centro = delas['centro'][list(delas['nomes']).index(f['assunto'])]
        for i in np.argsort(-(agora['centro'] @ centro)):
            if n == VIZINHAS: break
            w = p.velhas.get(intelecto.chave(str(agora['nomes'][i])))
            if not w or w['assunto'] == f['assunto'] or w['assunto'] in p.vistas or v['vizinhas'] and w['assunto'] not in v['vizinhas'] or not _ele_ve(w, v): continue
            n += 1; p.vistas.add(w['assunto']); j = max(que_se_perguntam(w.get('nomes') or []), key=len, default=None)
            if j: R.append((w, j))
        return R


# ── A PROVA ────────────────────────────────────────────────────────────────────────────────

def passou(v): return bool(v['prova']) and 2 * v['certas'] > len(v['prova']) and not v['ladra']      # reconheceu na maioria das perguntas dela, e não roubou


def faz(novas, velhas, B, para, log=print):
    """→ {'entram': [as linhas], 'voltam': {id: [{'caso', 'disse'}]}, 'esperam': {id: por que não deu para provar}, 'perguntas': quantas leituras, 'certas', 'de'}, ou None: mandaram parar"""
    p = _Leituras(novas, velhas, B, para)
    for v in novas:
        try: p.as_dela(v); p.as_das_vizinhas(v)
        except Parou: return None
        except NaoLeu as e: v['espera'] = 'o Intelecto não leu (%s): a linha espera o próximo estudo' % (str(e) or '?')[:120]
    lidas = [v for v in novas if not v['espera']]; nada = [{'caso': 'a prova', 'disse': 'só tem jeitos de uma palavra: não há o que perguntar'}]
    R = {'entram': [v['item'] for v in lidas if passou(v)], 'voltam': {v['item']['id']: v['errou'] or nada for v in lidas if not passou(v)}, 'esperam': {v['item']['id']: v['espera'] for v in novas if v['espera']},
         'perguntas': p.n, 'certas': sum(v['certas'] for v in lidas), 'de': sum(len(v['prova']) for v in lidas)}
    log('a prova: %d de %d perguntas certas · %d passaram · %d voltam · %d leituras%s' % (R['certas'], R['de'], len(R['entram']), len(R['voltam']), p.n, ' · %d esperam: o Intelecto não leu' % len(R['esperam']) if R['esperam'] else '')); return R


def prova(linhas, para=lambda: False, log=print):
    """as conversas da folha → o resultado (faz)"""
    B, velhas = a_bibliotecaria(), as_fichas.mapa()['chave']; return faz(separa_as_perguntas(linhas, velhas), velhas, B, para, log)
