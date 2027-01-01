"""☎ O ATENDIMENTO: as fichas de situação (os jeitos de dizer e a resposta já escrita) e como uma delas responde a uma fala. É o que atende o cliente (a Lulinet e a Laulinet). Com o dono não é atendimento: à mesa dele vai o
que os dois viveram (informacao), e daqui só sai a reserva, para quando o Intelecto está desligado.

    a fala → mesa: as fichas mais perto dela, para o Intelecto escolher (intelecto/leitura) → achados: a que ele leu, ou, sem ele, as que têm as palavras dela
           → pronta: o que a resolve? · as respostas que servem · ele monta, ou sai uma já escrita · entendeu tudo? · os fatos da loja · sai

De onde as fichas vêm: a colheita (colhe), e o que o dono ensina (licoes.ensina_resposta)."""
import json, random, re, time
import casa, bibliotecaria, cadernos, casos_da_conversa, fatos_da_loja, fichas, intelecto, licoes, o_que_resolve, para_a_montagem, fio_da_conversa
from intelecto import chave, leitura, palavras, perto

TRABALHO = 'trabalho'               # a categoria do pedido de trabalho (olhar uma tela, o preço): pede fazer, e não falar
MINIMO = 0.6                        # quanto das palavras de uma pergunta guardada a fala tem de ter, para a resposta dela servir
LACUNA = re.compile(r'(?<!VERSICULO)(?<!PERGUNTA)(?<!BIBLIA)\{([^{}]+)\}')       # o {nome} de uma resposta: um fato da loja, ou o que uma consulta diz agora. As marcas da Elia não são lacunas


# ── A MESA: as fichas que vão ao Intelecto ──────────────────────────────────────────────────────

def vai_a_mesa(f): return f.get('categoria') != TRABALHO            # o pedido de trabalho fica fora: os livros dele são de atendimento


def mesa(pergunta, robo, quem, M=None, da_conversa=True):
    """A MESA DE FICHAS DE UMA PERGUNTA, a mesma na conversa e na escola: as que a bibliotecária traz, a mais perto primeiro, de quem vai responder (robo: um nome, ou a mesa inteira) e para quem
    fala; até o dobro do que ele lê. Uma situação, uma ficha: a que um robô diz do jeito dele não vai, vai a de todos. da_conversa = False: a escola, que recebe todas
    → [fichas]; [] = é o dono conversando (o “Sim” dele virou elogio por causa de uma delas: 31/12); ou a bibliotecária não está nesta máquina, ou nenhuma está perto"""
    if quem == 'dono' and da_conversa: return []
    M = M or fichas.mapa()
    F = (M['chave'].get(chave(a)) for a in bibliotecaria.proximas(pergunta, robo, quem, 2 * intelecto.ouvir.DO_CATALOGO, da_conversa) or ())
    return [f for f in F if f and vai_a_mesa(f) and fichas.do_robo(f, robo) and fichas.para_quem(f, quem) and (f.get('oficio') == casa.TODOS or fichas.gemea(f, casa.TODOS, M) is None)]


# ── O QUE A MEMÓRIA RECONHECE NA FALA ───────────────────────────────────────────────────────────

def ditas(pergunta):
    """as palavras da pergunta, na ordem, com o erro de digitação perdoado: a de 5 letras ou mais que não é de ficha nenhuma, mas está a uma letra de uma que é, vale como ela"""
    M = fichas.mapa(); V, T = M['V5'], M['tam']
    def certa(w): return min((v for n in (len(w) - 1, len(w), len(w) + 1) for v in T.get(n, ()) if perto(w, v)), default=w) if len(w) >= 5 and w not in V else w
    return [certa(w) for w in intelecto.lista(pergunta)]


def achados(pergunta, robo=None, quem=None, aula=None):
    """as fichas de que a fala trata → [(a posição, a ficha, as palavras que casaram)], na ordem dita. O Intelecto leu? É a ficha dele, e cobre a fala inteira. Senão, as palavras: a ficha que tem um nome
    INTEIRO na fala, deste robô, para quem fala, na língua dela. robo None = todas: o dono ensinando"""
    if robo and quem is None: raise TypeError('diga QUEM FALA (quem=): quem sabe é a porta por onde a fala chegou — ninguém vira dono por esquecimento')
    L = ditas(pergunta); q = set(L); M = fichas.mapa(); leu = leitura.le(pergunta, robo, quem, aula=aula) if robo else None; A = []
    if leu: return [(0, leu, q)]
    lingua = (intelecto.lingua(pergunta, fio_da_conversa.fio(robo)) or 'pt') if robo else None        # a mesma conta da mesa
    for i in sorted({i for w in q for i in M['por'].get(w, ())}):
        f = M['A'][i]
        if leu is False and vai_a_mesa(f): continue                 # ele leu e não a escolheu: as palavras não escolhem no lugar dele
        if robo and not (fichas.do_robo(f, robo) and fichas.para_quem(f, quem)): continue
        if lingua and f.get('lingua') not in (None, lingua): continue
        p = max((p for p in M['nomes'][i] if p <= q), key=len, default=None)
        if p: A.append((min(L.index(w) for w in p), f, set(p)))
    return sorted(A, key=lambda x: x[0])


def do_assunto(pergunta, robo=None, quem=None):
    """os assuntos de que a pergunta fala; o que casa mais palavras vem primeiro ("armação para rosto redondo" é mais "formato de rosto" do que "armação")"""
    return [f['assunto'] for _, f, p in sorted(achados(pergunta, robo, quem), key=lambda x: -len(x[2]))]


def pedacos(A):
    """os achados, juntos por pedaço da fala: duas fichas que casaram as MESMAS palavras respondem juntas, num sorteio; a que casou menos palavras, dentro de um pedaço maior, sai
    ("para tudo" não responde a "tudo bem") → [(a posição, [fichas], as palavras, a chave do pedaço)], na ordem dita"""
    P = []
    for pos, f, p in sorted(A, key=lambda x: -len(x[2])):
        g = next((g for g in P if p <= g[2]), None)
        if g and p == g[2]: g[1].append(f)
        elif not g: P.append([pos, [f], set(p)])
    return [(pos, F, p, '|'.join(sorted(chave(f['assunto']) for f in F))) for pos, F, p in sorted(P, key=lambda g: g[0])]


# ── A RESPOSTA PRONTA ───────────────────────────────────────────────────────────────────────────

_ULTIMA = {}        # (robô, o pedaço) → a lição que respondeu da última vez: não se repete


def pronta(robo, pergunta, conta=True, *, quem, aula=None):
    """A MEMÓRIA RESPONDE, sem pensar. Só quando entendeu a fala toda; cada pedaço dela (o cumprimento, a pergunta) com uma resposta, na ordem em que foi dito. quem = 'dono' ou 'cliente' · aula = a da Elia,
    aberta na tela dele · conta = False: só conferir, sem contar uso nem lembrar da última
    → {'resposta', 'licao', 'juntou', 'consultas'} · {'resposta': None, 'falta': [o que a loja ainda não sabe], 'licao'} · None: não há, e quem pensa responde"""
    from fonte.elia import a_trava; from fonte import ferramentas
    A = achados(pergunta, robo, quem, aula); lido = _a_que_ele_leu(A, pergunta, robo, quem, aula); R = licoes.mapa(robo)['resp']
    por, nome = o_que_resolve.decide(lido, pergunta) if quem == 'dono' else (None, None); consulta = por == 'ferramenta'
    if por == 'sobe' or consulta and not ferramentas.so_consulta(nome, robo, aula): return None             # o que nenhuma faz; ou a que faz, e quem atende a põe para rodar
    if consulta and not (lido and R.get(chave(lido['assunto']))):                                           # ela traz o que dizer, e nem precisa de ficha
        m = monta(pergunta, lido, (), robo, quem=quem, aula=aula); texto = intelecto.junta([m[0]], {'lingua': intelecto.lingua(pergunta)}, pergunta) if m else None
        return {'resposta': texto, 'licao': None, 'consultas': [nome]} if texto else None
    if not A or robo in casa.SO_DO_DONO and not lido: return None                                           # a Elia nunca responde pelas palavras soltas
    faladas = set(ditas(pergunta)); q = faladas | {w for _, f, _ in A for w in palavras(f['assunto'])}      # disse "frete": vale como "entrega"
    saem, de, montada, cobre = [], [], {}, set()
    for _, F, p, k in pedacos(A):
        boas = as_que_servem(F, R, q)
        if not boas or _acabou_de_dizer(robo, lido, boas, consulta): return None
        uma = _escolhe(robo, pergunta, boas, k, lido, consulta, conta, quem=quem, aula=aula)
        if not uma: return None
        l, fala = uma; cobre |= p; cobre.update(*(w for _, w in boas))
        if fala is not None: montada[id(l)] = fala
        if l not in saem: saem.append(l); de.append((k, l))
    resto = faladas - cobre - licoes.NAO_MUDA
    if len(resto) > 1 or len(resto) > 0.25 * len(faladas): return None                                      # sobrou coisa que a memória não entendeu
    falas, falta = _poe_os_fatos([montada.get(id(l)) or l['resposta'] for l in saem], robo, pergunta, quem)
    if falta: return {'resposta': None, 'falta': falta, 'licao': saem[0]}
    texto = intelecto.junta(falas, {'lingua': None if all(l.get('de') == 'dono' for l in saem) else intelecto.lingua(pergunta)}, pergunta)         # o que o dono ensinou sai na língua em que ele ensinou. Pedaços de línguas diferentes não se juntam
    if texto and robo in casa.SO_DO_DONO and not montada: texto = a_trava.trava(texto, pergunta, a=aula, segue=True)
    if not texto: return None
    if conta: licoes.usou(saem); _ULTIMA.update({(robo, k): l for k, l in de})
    return {'resposta': texto, 'licao': saem[0], 'juntou': falas if len(falas) > 1 else None, 'consultas': [nome] if consulta else None}


def _a_que_ele_leu(A, pergunta, robo, quem, aula):
    """a única ficha achada é a que o Intelecto leu na fala inteira? → ela, ou None: foram as palavras que a acharam"""
    f = leitura.lida(pergunta, robo, quem=quem, aula=aula) if len(A) == 1 else None
    return f if A and f is A[0][1] else None


def as_que_servem(F, R, q):
    """as respostas destas fichas que são para esta pergunta → [(a lição, as palavras da pergunta dela)]. A colhida não diz qual pergunta responde: serve sempre. A colhida de um pedido de trabalho não
    serve: ela só confirma, e quem resolve é a ferramenta"""
    boas = []
    for f in F:
        for l, P in R.get(chave(f['assunto']), ()):
            if f.get('categoria') == TRABALHO and l.get('de') == 'colheita': continue
            nota, w = max(((len(q & w) / len(w), w) for w in P), key=lambda x: x[0]) if P else (MINIMO, frozenset())
            if nota >= MINIMO: boas.append((l, w))
    return boas


def _acabou_de_dizer(robo, lido, boas, consulta):
    """a única resposta desta ficha acabou de ser dada, e ele voltou ao assunto: não era ela"""
    return bool(lido) and len(boas) == 1 and not consulta and (casos_da_conversa.todos(robo) or [{}])[-1].get('gaveta') == lido['assunto']


def _escolhe(robo, pergunta, boas, k, lido, consulta, conta, *, quem, aula):
    """UMA DAS QUE SERVEM, sorteada, e nunca a da última vez. O Intelecto leu a fala inteira? É ele quem monta a fala com elas → (a lição, a fala montada, ou None: sai como está) · None: sobe"""
    ult = (_ULTIMA.get((robo, k)) or {}).get('resposta'); outras = [l for l, _ in boas if l.get('resposta') != ult]
    pecas = list(outras if not consulta else [l for l, _ in boas]) if lido else []                          # com uma consulta, o que se diz é o que ela trouxe: as peças só dão o jeito
    random.shuffle(pecas)
    if pecas and conta: leitura.pega(pergunta, pecas, intelecto.montar.PECAS)
    m = monta(pergunta, lido, pecas, robo, quem=quem, aula=aula) if pecas else None
    if m is False or consulta and not m: return None
    return (pecas[0], m[0]) if m else (random.choice(outras or [l for l, _ in boas]), None)


def monta(pergunta, f, L, robo=None, *, quem, aula=None):
    """O INTELECTO MONTA A FALA com o que a bibliotecária põe na mesa: o que a ferramenta trouxe agora e as respostas da ficha (L), sabendo quem ele é e com quem fala. O que a fonte da Elia já tem escrito e inteiro sai
    como está, e a fala dela passa pela trava do versículo → (a fala, o tipo) · False: sobe · None: o Intelecto não está nesta máquina"""
    try:
        ficha = bibliotecaria.quem_responde(robo, aula); P = para_a_montagem.monta(pergunta, f, [l['resposta'] for l in L], robo, aula, quem)
        if not P: return False
        situacao, R, mais, certa = P; dela = robo in casa.SO_DO_DONO; fio = fio_da_conversa.fio(robo, pergunta, aula)
        from fonte.elia import a_trava, a_fala
        so = certa and a_fala.sozinha(certa, pergunta, fio)
        if so: intelecto.ouvir.conta_a_montagem(' · a fonte já tinha a resposta escrita: saiu como está'); return so, 'resposta'
        if certa and dela: return a_fala.noutra_lingua(certa, lambda t: intelecto.passa(t, 'es')), 'resposta'
        m = intelecto.monta(pergunta, situacao, R, mais=mais, quem_responde=ficha, fio=fio, quem=quem)
        if not dela or not m: return m
        t = a_trava.trava(m[0], pergunta, a=aula, segue=True); return (t, m[1]) if t else False
    except Exception as e: intelecto.ouvir.conta_a_montagem(' · não montou (%s: %s)' % (type(e).__name__, str(e)[:120])); return None


def _poe_os_fatos(falas, robo, pergunta, quem):
    """o {nome} de cada fala vira o fato da loja, ou o que uma consulta diz agora → (as falas, os nomes que ninguém sabe)"""
    F = {chave(n): v for n, v in fatos_da_loja.da_pergunta(pergunta, robo, quem).items()}; falta = []
    def poe(m):
        v = F.get(chave(m.group(1)))
        if v is None: from fonte import ferramentas; v = ferramentas.viva(m.group(1), robo)
        if v is None: falta.append(m.group(1).strip())
        return str(v or '')
    return [LACUNA.sub(poe, t) for t in falas], falta


# ── A COLHEITA ──────────────────────────────────────────────────────────────────────────────────

DA_COLHEITA = ('lingua', 'para', 'categoria', 'grupo', 'situacao', 'veredito', 'erro', 'continua', 'da_voz', 'resolve', 'em_palavras')         # o que a situação colhida passa à ficha. em_palavras: o que o Intelecto lê dela na mesa


def colhe(itens):
    """A ENTRADA ÚNICA DO QUE SE COLHE: cada situação vira uma ficha (os jeitos de dizer são os nomes dela), e cada resposta, uma lição colhida. A mesma de novo soma só o que é novo. O jeito que está em duas que o
    mesmo robô vê não entra em nenhuma: volta como dúvida, e a escola as separa. itens = [{area, lingua, para, situacao, categoria, grupo, colhido: {jeitos, respostas}}]
    → {'fichas': novas, 'licoes': novas, 'duvidas': [{'jeito', 'lingua', 'area', 'fichas'}]}"""
    agora = time.strftime('%Y-%m-%dT%H:%M:%S'); S = [(x, fichas.nome_da_situacao(x), [j for j in map(fichas.jeito, (x.get('colhido') or {}).get('jeitos') or []) if j]) for x in itens]
    tira, duvidas = _em_duas(S); novas, nome_de = {'fichas': 0, 'licoes': 0}, {}
    def nas_fichas(A):
        P = {chave(a['assunto']): a for a in A}; novas['fichas'] = 0
        for x, nome, J in S:
            k = chave(nome); f = P.get(k)
            if not f: f = P[k] = fichas.nasce(A, nome[:120], x['area'], 'colheita'); novas['fichas'] += 1
            f.update({c: x[c] for c in DA_COLHEITA if x.get(c) and not (c == 'resolve' and (f.get('resolve') or {}).get('caso'))}); f['de'] = 'colheita'         # o que o elogio do dono ensinou que a resolve (tem o caso) vale mais do que a marca do professor
            fichas.poe_jeitos(f, [j for j in J if chave(j) not in tira.get(nome, ())]); nome_de[k] = f['assunto']
        return A
    def nas_licoes(L):
        from folha import so_palavras
        tem = {(l.get('robo'), chave(l.get('assunto')), so_palavras(l.get('resposta'))) for l in L if l.get('resposta')}; novas['licoes'] = 0
        for x, nome, _ in S:
            k = chave(nome)
            for r in (x.get('colhido') or {}).get('respostas') or []:
                t = (x['area'], k, so_palavras(r))
                if not r.strip() or t in tem: continue
                tem.add(t); novas['licoes'] += 1
                L.append({'robo': x['area'], 'texto': r.strip(), 'de': 'colheita', 'estado': licoes.COLHIDA, 'assunto': nome_de[k], 'perguntas': [], 'resposta': r.strip(), 'em': agora})
        return L if novas['licoes'] else None
    if S: fichas.muda(nas_fichas); cadernos.muda(licoes.CADERNO, nas_licoes)
    return dict(novas, duvidas=duvidas)


def _em_duas(S):
    """o mesmo jeito em duas situações que um robô vê juntas (as dele e as de todos), na mesma língua → ({a ficha: as chaves dos jeitos que não entram nela}, [as dúvidas])"""
    onde, tira, duvidas = {}, {}, []
    for x, nome, J in S:
        for j in J: onde.setdefault((x.get('lingua'), chave(j)), {}).setdefault((x['area'], nome), j)
    for (lg, k), O in onde.items():
        if len(O) < 2: continue
        juntos = set()
        for r in casa.ROBOS:
            ve = {n for of, n in O if of in (r, casa.TODOS)}
            if len(ve) > 1: juntos |= ve
        for n in juntos: tira.setdefault(n, set()).add(k)
        if juntos: duvidas.append({'jeito': next(iter(O.values())), 'lingua': lg, 'area': next((of for of, _ in O if of != casa.TODOS), casa.TODOS), 'fichas': sorted(juntos)})
    return tira, duvidas


def tira_colhida(nomes):
    """FICHAS COLHIDAS SAEM DA MEMÓRIA, com as respostas colhidas delas. Só o que veio da colheita: a ficha e a lição do dono nunca saem por aqui. Antes, os dois cadernos são copiados ao lado (backup-<caderno>-<a
    hora>.jsonl, só nesta máquina). nomes = os nomes inteiros → {'fichas': (antes, depois), 'licoes': (antes, depois), 'copias'}"""
    K = {chave(n) for n in nomes}; hora = time.strftime('%Y-%m-%d-%H%M%S'); copias = []; A, L = fichas.todas(), cadernos.le(licoes.CADERNO)
    for nome, X in (('assuntos', A), ('licoes', L)):
        c = cadernos.pasta('backup-%s-%s.jsonl' % (nome, hora)); copias.append(c)
        open(c, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in X)
    def sem_elas(X): Y = [x for x in X if not (chave(x.get('assunto')) in K and x.get('de') == 'colheita')]; return Y if len(Y) != len(X) else None
    return {'fichas': (len(A), len(fichas.muda(sem_elas))), 'licoes': (len(L), len(cadernos.muda(licoes.CADERNO, sem_elas))), 'copias': copias}
