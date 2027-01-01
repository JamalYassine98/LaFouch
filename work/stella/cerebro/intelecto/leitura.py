"""◉ O QUE O INTELECTO LEU NA FALA. Ela se lê uma vez só: quem responde, e quem mais entrar, usa a mesma leitura.

    pela_mesa: a quem o dono fala, e o que ele quis dizer → lida: a mesma, para quem responde · volta: a de uma fala que esperou, guardada com ela no histórico

O DONO é sempre ouvido, e com ele não há situação de atendimento: quem responde pensa. QUEM COMPRA é ouvido quando quem atende é uma das duas irmãs (DO_CLIENTE): a leitura acha a situação dele, ou
fica em dúvida (hesitou). Sem o Intelecto nesta máquina (a nuvem, ou ele desligado), valem as palavras (memoria/atendimento.achados)."""
import re, threading
import casa, atendimento, bibliotecaria, casos_da_conversa, fichas, intelecto, personalidade, quem_ouve, informacao, fio_da_conversa

DO_CLIENTE = ('lulinet', 'laulinet')        # quem atende quem compra
_FALAS = {}         # {a fala: {'quem', 'mesa': quem estava nela, 'ficha': a situação que ele leu | False | None, 'leu_como': com as coisas de quem ela foi lida, 'pegas': as respostas que alguém já pegou para montar a sua}}, as últimas
_HESITOU = {}       # robô → as fichas entre as quais ele ficou, na última fala lida para este robô
_PEGA = threading.Lock()
SEM_PENSAR = (None, 'Memória', 'Ferramenta')        # quem respondeu assim não estava elaborando nada com o dono
NAO_SEI = 'não sei'                         # de quem é o fato: a saída do livro 'de-quem-e' para a fala que não diz o nome


def pela_mesa(pergunta, robo, na_mesa, *, quem, aula=None):
    """A QUEM O DONO FALA. O Intelecto lê a fala uma vez, sabendo quem estava falando (robo): é com quem ele chamou; não chamou ninguém, é com quem já falava. A leitura fica guardada, e quem responde usa
    a mesma. na_mesa com um nome só: ele arrastou a fala desse. aula = a da Elia, aberta na tela dele → (quem responde, na ordem da mesa; a quem ele falou: () = ninguém em especial)"""
    na_mesa = tuple(na_mesa); _FALAS.pop(pergunta, None); F = _FALAS[pergunta] = {'quem': quem, 'mesa': na_mesa, 'ficha': None, 'leu_como': robo}
    while len(_FALAS) > 12: _FALAS.pop(next(iter(_FALAS)), None)
    F['ficha'] = le(pergunta, robo, quem, de=na_mesa, aula=aula)
    para, volta = (), None
    if len(na_mesa) > 1:
        try: para = tuple(n for n in na_mesa if n.capitalize() in (intelecto.para_quem() or ())); volta = intelecto.anotou(pergunta).get('volta')
        except Exception: para = ()
    if robo in casa.SO_DO_DONO or volta:        # o que ele conta à Elia não vai aos outros, e a resposta é de quem perguntou: só entra quem ele chamou pelo nome
        ditos = set(re.findall(r'\w+', casa.sem_acento(pergunta).lower())); para = tuple(n for n in para if n == robo or n in ditos)
    return (para or (robo,)), para


def lida(pergunta, robo, *, quem, aula=None):
    """a leitura desta fala serve a este robô? Não: ele a lê com as coisas dele → a situação de quem compra, com certeza, ou None"""
    return le(pergunta, robo, quem, aula=aula) or None


def le(pergunta, robo, quem, de=None, aula=None):
    """O INTELECTO LÊ. de = a mesa inteira, quando ainda não se sabe quem responde
    → a situação da fala, nas palavras de quem responde · False: leu, e nenhuma é a da fala, ou ficou em dúvida · None: não há situação (é o dono), ou não leu"""
    F = _FALAS.get(pergunta) or {}
    if not de and _serve(F, pergunta, robo, quem): return fichas.a_dele(F['ficha'], robo)
    _HESITOU.pop(robo, None); intelecto.ouvir.vai_ler(pergunta)
    try: return _ouve_o_dono(pergunta, robo, de, aula) if quem == 'dono' else _ouve_quem_compra(pergunta, robo) if robo in DO_CLIENTE else None
    except Exception as e: intelecto.ouvir.nao_leu(pergunta, e); return None


def _serve(F, pergunta, robo, quem):
    """a leitura que a mesa já fez desta fala serve a este robô? Não, se a ficha não é dele; nem quando ela disse uma ferramenta, e só um dos dois (como quem ela foi lida, ou este) é a Elia: cada um tem as suas"""
    from fonte import o_que_fazer
    return 'mesa' in F and F['quem'] == quem and robo in F['mesa'] and (not F['ficha'] or fichas.do_robo(F['ficha'], robo)) and (
        intelecto.decidiu(pergunta) in (None, o_que_fazer.CONVERSAR) or (robo in casa.SO_DO_DONO) == (F['leu_como'] in casa.SO_DO_DONO))


# ── O DONO ──────────────────────────────────────────────────────────────────────────────────────

def _ouve_o_dono(pergunta, robo, de, aula):
    """com tudo na mesa: a conversa, quem o ouve, as ferramentas dele, e o que anotar a mais. Na mesma leitura ele diz o que o dono quis dizer, o que achou da última resposta, o que pareceu servir, e o que a fala contou"""
    from fonte.elia import o_que_ele_quer; from fonte import o_que_fazer; import vontade
    dela = robo in casa.SO_DO_DONO; ela = casa.STELLA in (de or (robo,)); fio = fio_da_conversa.fio(robo, aula=aula, citou=pergunta)
    pessoa = None if dela else _de_quem_e_o_fato(pergunta, robo, fio); mesa, chamou = _a_quem_ele_fala(pergunta, robo, de, fio)
    quem_le = robo if dela else next((x.lower() for x in chamou), robo)             # a fala se lê sendo quem ele chamou: com a ficha, as ferramentas e o fio dele
    if quem_le != robo: fio = fio_da_conversa.fio(quem_le, aula=aula, citou=pergunta); dela = quem_le in casa.SO_DO_DONO
    if pergunta in _FALAS: _FALAS[pergunta]['leu_como'] = quem_le
    antes = (casos_da_conversa.todos(quem_le) or [{}])[-1]
    intelecto.gaveta(pergunta, quem_responde=bibliotecaria.quem_responde(quem_le, aula) + (vontade.para_entender() if quem_le == casa.STELLA else ''), fio=fio, mesa=mesa, para=chamou,
                     faz=o_que_fazer.saidas(quem_le, aula), anota=tuple(o_que_ele_quer.leitura(aula, fio)) if dela else informacao.pergunta(pergunta) if ela else (),
                     pensada=antes['resposta'] if antes.get('degrau') not in SEM_PENSAR else '', quem='dono')
    if pessoa and not dela: _a_bibliotecaria_junta(pergunta, robo, chamou, ela, *pessoa)      # o que ele diz à Elia é pessoal: não se junta a nada


def _a_quem_ele_fala(pergunta, robo, de, fio):
    """com mais de um na mesa, uma leitura curta só disto, e a conversa fica sabendo o nome na hora → (os nomes da mesa, os que ele chamou); () = ninguém em especial"""
    mesa = tuple(x.capitalize() for x in de) if de and len(de) > 1 else (); chamou = ()
    if mesa:
        try: chamou = intelecto.com_quem(pergunta, mesa, robo, fio)
        except Exception: chamou = ()
        quem_ouve.conta('para', chamou)
    return mesa, chamou


def _de_quem_e_o_fato(pergunta, robo, fio):
    """de quem é o que a fala conta: uma leitura curta, ao mesmo tempo que a da fala, com a conversa de antes ("ele", "ela": o nome está lá) → (a linha que lê, onde ela escreve)"""
    P = {}; fio = [(robo.capitalize() if q == 'robô' else q, t) for q, t in fio]
    def pergunta_a_ele():
        try: P.update(intelecto.de_quem(pergunta, informacao.conhecidas(), fio) or {})
        except Exception: pass
    t = threading.Thread(target=pergunta_a_ele, daemon=True); t.start(); return t, P


def _a_bibliotecaria_junta(pergunta, robo, chamou, ela, le_a_pessoa, P):
    """o que ele anotou da fala vai à bibliotecária, que acha a ficha e a separa para quem pensa. Com quem foi: quem o dono chamou; ninguém em especial, quem já falava; vários, todos (''). A fala conta de alguém
    e não diz quem é: quem pensa fica sabendo, e pergunta"""
    le_a_pessoa.join(90); assunto = intelecto.assunto(pergunta); nomes = [str(x).lower() for x in chamou]
    if P.get('de_quem') == NAO_SEI: intelecto.ouvir.falta_o_nome(pergunta)
    informacao.junta(pergunta, intelecto.anotou(pergunta), assunto[0] if assunto else '', ela, dict(P), com=nomes[0] if len(nomes) == 1 else '' if nomes else robo)


def volta(robo, em):
    """A LEITURA DE UMA FALA QUE ESPEROU (a cabeça trabalhava, ou o PC religou) volta à mão: ela ficou com a fala, no histórico, e não se lê outra vez. robo = quem a ouviu · em = a hora dela"""
    c = next((c for c in reversed(casos_da_conversa.todos(robo)) if c.get('em') == em), {})
    intelecto.ouvir.volta(c.get('pedido'), c.get('leu'), c.get('assunto'))


# ── QUEM COMPRA ─────────────────────────────────────────────────────────────────────────────────

def _ouve_quem_compra(pergunta, robo):
    """a situação dele, entre as que a memória tem, a mais perto na frente. Ele não manda em ferramenta nenhuma, e nada do que conta vai à ficha do dono"""
    C = atendimento.mesa(pergunta, robo, 'cliente')
    i = intelecto.gaveta(pergunta, [fichas.candidata(f) for f in C], quem_responde='%s\n%s' % (robo.upper(), personalidade.para_falar(robo)), teto=intelecto.ouvir.DO_CATALOGO, fio=fio_da_conversa.fio(robo, citou=pergunta), quem='cliente')
    if i is False and intelecto.hesitou(): _HESITOU[robo] = [C[k]['assunto'] for k in intelecto.hesitou()]
    if i is None or i is False: return i
    f = fichas.a_dele(C[i], robo); return _segue(robo, f) or f


def _segue(robo, f):
    """a ficha que ele leu diz que a fala CONTINUA a conversa ("sim", "quis dizer X")? O assunto é o do caso anterior → a ficha dele, ou None"""
    c = (casos_da_conversa.todos(robo) or [{}])[-1] if f.get('continua') else {}; g = fichas.acha(fichas.todas(), c['gaveta']) if c.get('gaveta') else None
    return g if g and fichas.do_robo(g, robo) and fichas.para_quem(g, 'cliente') else None


def hesitou(robo):
    """as fichas da dúvida dele na última fala: a que escolheu sem certeza e, se houve, a outra mais forte; uma só = “é esta, ou nenhuma?” → [até duas], ou None"""
    return list(dict.fromkeys(_HESITOU.get(robo) or []))[:2] or None


def pega(pergunta, pecas, quantas):
    """QUEM RESPONDE JUNTO NÃO REPETE: os da mesa montam ao mesmo tempo, sem um ouvir o outro. As respostas que alguém já pegou para esta fala vão para o fim da fila"""
    with _PEGA: J = _FALAS.setdefault(pergunta, {}).setdefault('pegas', set()); pecas.sort(key=lambda l: l['resposta'] in J); J.update(l['resposta'] for l in pecas[:quantas])
