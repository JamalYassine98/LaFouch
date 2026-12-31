"""O CORPO DO ARGUS NO APP DO DONO (dono 21/12 16:47–16:50: "o vigia tem que estar por padrão, sem a necessidade de uma mesa aberta";
o fluxograma aprovado: work/esbocos/vigia/vigia-proposta.png). O app do Teste aberto abre a sala sozinho e manda o pedido sala_entra com o
código → a ponte do PC liga este vigia, que entra na sala como ARGUS SÓ COMO CORPO: as mãos (cumprir os gestos no cômodo dele ou, com o
"Pode" do dono, na tela dele) e os olhos (a tela do dono, o vídeo). Ele NÃO CONVERSA na sala: toda fala, com a mesa aberta ou fechada, vai
pelo chat (ponte_stella._conversa → atende, abaixo), onde a leitura decide quem responde. Sai quando a sala acaba ou uma sala nova chega.
O ATENDIMENTO ÚNICO (atende) mora aqui: o circuito de toda fala do chat."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, re, time, threading
sys.path.append(casa.robo('argus', 'setor_app'))
QUEM = 'ARGUS'
ATIVO = globals().get('ATIVO', {})   # código → a linha do vigia que roda nesta ponte (sobrevive ao 'código novo sem religar': o reload não pode esquecer quem está na mesa)
CORPO = globals().get('CORPO', {})   # a sala onde o corpo está agora ('S'): por ela o chat sabe se o Claudinho está na mesa e lhe passa a fala


def vivo(codigo):
    """há um vigia VIVO nesta ponte para esta mesa? A verdade é a linha (thread), não a batida: uma resposta longa não faz o vigia 'sumir'."""
    th = ATIVO.get(str(codigo)); return bool(th and th.is_alive())


def ultima_arq(CX): return os.path.join(CX, 'sala', 'ultima.json')   # a sala mais nova do corpo {codigo, fechada?} (o sala_entra a escreve)


def ultima(CX):   # → {codigo, fechada?} ou {}
    try: return json.load(open(ultima_arq(CX), encoding='utf-8'))
    except Exception: return {}


def abre_sala(codigo, quem=QUEM):
    import ao_vivo as A
    return A.SalaNuvem(codigo, sessao=quem)


def _olhos(pedidos):
    """o que está na tela do aparelho DELE agora (aparelho.olha, pela mesma fila das mãos): (tela, [textos]) ou (None, []). Sem prazo: a mão
    sempre responde — o que viu, o erro, ou que o corpo saiu (aparelho.na_mesa) — 21/12, "POR LÓGICA não por TEMPO"."""
    import queue
    volta = queue.Queue(); pedidos.put(({'faz': 'olha'}, volta)); r = volta.get()
    return (r.get('tela'), r.get('textos') or []) if isinstance(r, dict) else (None, [])


sys.path.insert(0, casa.cerebro()); from intelecto import TOQUE, ANUNCIA, mandou_mexer   # A RÉGUA DA FRASE mora no intelecto (13/12)


def toque_pedido(mensagem, acao, textos, historico=()):
    """AS MÃOS SÓ COM ORDEM (dono 06/12 20:00: "Eu não solicitei isso Argus"): o gesto vale só se a mensagem do dono MANDA mexer
    (um verbo de toque) e o alvo está na tela dele — nunca o texto de uma fala da conversa (ele tentou tocar na própria mensagem)."""
    if not acao: return None
    if not mandou_mexer(mensagem): return None
    if acao.get('faz') in ('vem', 'sai'): return {'faz': acao['faz']}   # ir à tela do DONO / sair dela (a vez é dele: o "Pode" — aparelho.no_comodo)
    if acao.get('faz') == 'vai':   # B2: ir até uma tela — o caminho é do código (cerebro/fonte/caminhos.py), nunca inventado
        sys.path.insert(0, casa.cerebro()); from fonte import caminhos
        return acao if isinstance(acao.get('tela'), str) and caminhos.plano(acao['tela']) else None
    alvo = (acao.get('texto') or '').strip().lower()
    aspas = lambda t: t.replace('"', "'").replace('“', "'").replace('”', "'")
    # o alvo é um texto da TELA dele (um botão), nunca uma fala da conversa. Antes bastava o nome aparecer em QUALQUER fala para barrar
    # (06/12 23:25: "Argus, aperte o botão ajuste" → "Abrindo Ajustes" sem tocar, porque o Argus tinha escrito "aperte Ajustes" no chat).
    # O que sobra é: a fala INTEIRA nunca é alvo, e o alvo tem de estar na tela.
    if not alvo or not textos or any(aspas(alvo) == aspas((m.get('texto') or '').strip().lower()) for m in historico): return None
    if not any(alvo in t.lower() for t in textos): return None   # o alvo é um texto da tela (um botão), nunca maior que ele
    return acao


def _aprende(CX=None):   # o aprendizado da Stella (memoria/aprende.py), na caixa do PC (CX/aprendizado); sem ele, o Argus segue como antes
    try:
        sys.path.insert(0, casa.memoria()); import aprende
        if CX: aprende.PASTA = os.path.join(CX, 'aprendizado')   # a caixa de quem chamou (a prova passa uma de mentira: nunca escreve no PC)
        return aprende
    except Exception: return None


def _anota(pasta, log):   # POR MOTIVO (10/12): a conversa foi guardada → a lista do que ela não sabe, na hora, no corpo que atendeu
    try:
        sys.path.insert(0, casa.cerebro()); import ciclo
        r = ciclo.conversa_guardada(pasta)
        if r.get('novos'): log('fila do estudo: %d item(ns) novo(s) desta conversa' % r['novos'])
    except Exception as e: log('fila do estudo (segue): %s' % str(e)[:160])


def _elogio(ap, q, texto, em, log):   # o elogio ensina (aprende.veredito) ao caso que era o último ANTES desta fala, com a resposta já dada: gravar os cadernos (dezenas de MB) levava segundos na espera de um "obrigado"
    try: ap.veredito(q, texto, cita=em)
    except Exception as e: log('aprendizado: %s' % str(e)[:160])


EXERCICIO = re.compile(r'^\s*(?:argus[\s,:]+)?(?:faz|faça|faca|começa|comece)?\s*(?:o|um)?\s*(exerc[ií]cio|estuda|estude)\b', re.I)


def _exercicio(CX, log):
    """B6 · o exercício do bug com os olhos e as mãos DELE (aparelho.exercicio: dois aparelhos novos no PC) → o que dizer ao dono."""
    try:
        sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]
        import aparelho
        return aparelho.exercicio(os.path.join(CX, 'aprendizado'), log)[:500]
    except BaseException as e:
        log('estudo: %s: %s' % (type(e).__name__, str(e)[:200])); return 'O exercício parou no meio, senhor: %s' % str(e)[:200]


def fala_final(mensagem, texto, quis, acao, textos, sem_maos=False):
    """O QUE CHEGA AO DONO quando o cérebro quis mexer (dono 07/12, achado do Argus na prova de raciocínio 10/12): a trava das mãos só
    troca a resposta quando ela ANUNCIA um gesto que não vai acontecer ("Abrindo Ajustes" com a mão parada, 06/12 23:25) ou quando o dono
    MANDOU mexer e não deu. Sem ordem e sem anúncio, o toque é descartado calado e a resposta certa do cérebro vai inteira."""
    if acao: return None if ANUNCIA.search(texto or '') else texto   # o gesto VAI acontecer: quem conta é o resultado das mãos, depois dele (02:16: "Toquei,
    # senhor. Tentei, senhor, mas as minhas mãos não responderam" — o anúncio saía antes e o resultado o desmentia)
    if not quis: return texto
    mandou = mandou_mexer(mensagem)
    if not mandou and not ANUNCIA.search(texto or ''): return texto
    if sem_maos: return 'Não toquei, senhor: o meu aparelho não abriu agora.'   # as mãos: o cômodo pela sala, o aparelho do olho na câmera ou o DELE (aparelho.abre); sem nenhum, só se o aparelho falhou
    return nao_toquei(mensagem, quis, textos)


def nao_toquei(mensagem, acao, textos):
    """o cérebro quis mexer e a trava não deixou: ele diz a verdade (e por quê), em vez do "Abrindo X" que não aconteceu."""
    if not mandou_mexer(mensagem): return 'Não toquei, senhor: o senhor não mandou mexer.'
    if not textos: return 'Não toquei, senhor: não consegui ver a minha tela agora.'
    alvo = acao.get('tela') if acao.get('faz') == 'vai' else acao.get('texto')
    return ('Não toquei, senhor: não achei "%s" na minha tela.' % alvo) if alvo else 'Não toquei, senhor: não entendi em qual botão.'


# B2 · VÁRIOS PASSOS NUM PEDIDO (work/esbocos/cerebro-final, dono 08/12; LIGADO na conversa 09/12, com a nota do cérebro 19/19 no PC).
# O cérebro pode pedir até MAX_PASSOS gestos em ordem ({"acoes": [{"faz": "vai", "tela": "Despesas"}, {"faz": "toca", "texto": "Nova"}]});
# o aparelho faz UM de cada vez e o CÓDIGO confere cada um (o "vai" só vale se chegou; o toque, se não falhou): no primeiro que não deu,
# PARA e conta onde parou. O "Feito" só sai quando TUDO deu — antes saía "Feito: parei…" mesmo quando o caminho não chegava.
MAX_PASSOS = 4
NAO_DEU = re.compile(r'^(parei|n[ãa]o conhe[çc]o|n[ãa]o entendi|n[ãa]o fui|n[ãa]o sa[íi]|o toque em|achei .* mas o toque falhou|fiz o caminho de .* mas a tela diz)|recus|n[ãa]o achei', re.I)
def deu(resultado):
    """um passo DEU? (o texto que o aparelho devolveu: aparelho.faz/vai) — o "vai" só quando chegou; o toque, quando não falhou."""
    r = str(resultado or '').strip()
    return bool(r) and not NAO_DEU.search(r) and (not r.lower().startswith('fiz o caminho'))
def executa(acoes, faz_um):
    """faz os gestos em ordem, conferindo cada um → (o que dizer ao dono, se deu tudo, [(gesto, resultado)])."""
    feitos = []
    for a in list(acoes or [])[:MAX_PASSOS]:
        r = faz_um(a); feitos.append((a, r))
        if not deu(r):
            antes = '; '.join(str(x) for _, x in feitos[:-1])
            return ('Não consegui tudo, senhor: %s%s.' % (r, (' (antes: %s)' % antes) if antes else '')), False, feitos
    if len(list(acoes or [])) > MAX_PASSOS: return 'Fiz os %d primeiros passos, senhor (mais que isso, peço de novo): %s.' % (MAX_PASSOS, '; '.join(str(x) for _, x in feitos)), False, feitos
    return ('Feito: %s.' % '; '.join(str(x) for _, x in feitos)) if feitos else '', bool(feitos), feitos


def pensa_argus(mensagem, tela, textos, historico, lugar='laboratorio', imagens=(), caminho_='conversa', foto_de='dono', maos_de=None):   # a Stella pensa no jeito do Argus (um cérebro só); a prova troca por uma de mentira
    sys.path.insert(0, casa.robo('argus', 'motor')); import pede_stella   # (o código novo chega pelo plantão religando — uma atualização só, 14/12)
    return pede_stella.conversa(mensagem, tela, textos, historico, lugar=lugar, imagens=imagens, caminho_=caminho_, foto_de=foto_de, maos_de=maos_de)


def _ultima_do_intelecto():
    try: sys.path.insert(0, casa.cerebro()); import intelecto; return intelecto.ultima()
    except Exception as e: return 'sem o intelecto (%s)' % type(e).__name__


def pela_escada(m, tl, tx, h, lugar, log, pensa=None, imagens=(), foto_de='dono', maos_de=None):
    """A ESCADA ESCOLHE O MOTOR DE PENSAR (parte 2; o fluxograma confirmado 13/12 14:16), DEPOIS DA MEMÓRIA (o atende só chega aqui quando
    ela não sabia — o circuito: comunica → guarda → escada) e IGUAL NOS DOIS LUGARES (dono 13/12 23:15: "as capacidades deviam ser atreladas
    ao robô e não à mesa"): a pergunta difícil vai direto ao Claude; a conversa, ao Groq. O que FAZER o cérebro decide pelas ferramentas
    (14/12, a parte A: o trabalho no PC é a última delas, rp['chama'] com a sessão ARGUS — pedido_do_olho)."""
    sys.path.insert(0, casa.cerebro()); import escada
    via, pes = escada.decide(m)
    import intelecto
    log('a escada decidiu (depois da memória; o intelecto: %s): %s (peso %s) — "%s"' % (intelecto.ultima(), via, pes, str(m)[:60]))
    if pensa: return pensa(m, h)
    return pensa_argus(m, tl, tx, h, lugar=lugar, imagens=imagens, caminho_=via, foto_de=foto_de, maos_de=maos_de)   # foto_de: a foto do chat ('dono') ou a TELA dele agora ('tela')


def maos_na_mesa(S, log, para, pedidos=None):
    """AS MÃOS DO ARGUS NA SALA: o cômodo dele no app do dono, com o crachá do vigia (aparelho.na_mesa). E A ENTRADA DOS OLHOS (28/12): cada
    olho que trabalha entra NESTA sala com o crachá dele e ganha o cômodo dele — a mesma escuta ao vivo acorda as ordens de todos."""
    sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]
    import aparelho
    def entra(quem):
        O = abre_sala(S.codigo, quem); O.entra(); O.vez, O.espera = S.vez, S.espera
        return O
    aparelho.na_mesa(S, log, para, 'ARGUS', pedidos, entra)


# UM ARGUS SÓ (dono 07/12 04:21: "EU FALEI desde o princípio que é um Argus só"). O atendimento de UMA mensagem do dono, igual em todo
# lugar onde ele está — o chat (a ponte, pelo pedido de conversa; com a mesa aberta ou fechada: 21/12), no PC ou na nuvem: os comandos de aprender
# ("Argus, aprende/esquece…"), o veredito do caso anterior (o erro vai ao Estuda sozinho — ele não pede mais lição para aprovar: dono 18/12), o exercício, o cérebro,
# as mãos (só onde ele tem o aparelho), o caso gravado e a MEMÓRIA ÚNICA — a da Stella (memoria/conversa.py): o que se falou num lugar ele sabe no outro.
# fala(texto) = como ele responde ali (a resposta do pedido). Volta a resposta do cérebro (rp).
def _memoria(CX=None):   # a MEMÓRIA DA STELLA (memoria/conversa.py): o cérebro é dela, o Argus é um pedaço (dono 07/12 04:45)
    sys.path.insert(0, casa.memoria()); import conversa
    if CX: conversa.PASTA = os.path.join(CX, 'memoria')   # a caixa de quem chamou (a prova passa uma de mentira: nunca escreve no PC)
    return conversa


def _o_que_fez(ela):
    """o que a Stella FEZ nesta fala (as ferramentas que fazem, e não as que só leem), como a ferramenta contou → uma linha, para o caso ('resultado': a verdade do que aconteceu), ou None"""
    from fonte import ferramentas
    return ' · '.join(re.sub(r'ARQUIVO\{[^}]*\}\s*', '', v) for n, v in ela['usou'] if n in ferramentas.FAZEM) or None


def _ela_segue(CX, log, conversa=None):
    """DEPOIS DE RESPONDER, A STELLA OUVE: o que ela pediu ou perguntou pode ter sido respondido agora (livre.ouviu). NA CONVERSA, UMA BOCA SÓ (dono 28/12 05:01–05:08: "esse o que você quer fazer está mal estruturado" · "querer fazer com
    propósito"): até 28/12 ela ficava livre e queria de novo depois de CADA resposta, sem motivo, e daí saía a segunda fala. Só segue livre (cerebro/livre.vive) quando há MOTIVO: a aula que ela escolheu abrir nesta conversa
    (livre._ABRE). conversa = (o que ela entendeu, o que respondeu); None = não foi a vontade dela que respondeu (a reserva)"""
    try:
        import livre; r = livre.vive(CX, log, conversa=conversa) if conversa and livre._ABRE.get('q') else livre.ouviu(CX, log)
        if r: log(r)
    except Exception as e: log('o que ela faz depois da conversa (segue): %s' % str(e)[:160])
    try:   # E A SEGUNDA CADEIRA OLHA AS FICHAS QUE GANHARAM LINHAS NESTA CONVERSA (dono 28/12 15:47 · 29/12 07:03): depois de ela responder, sem ocupar a placa da conversa
        import bibliotecaria
        for n in bibliotecaria.mexidas(): bibliotecaria.o_que_vale(n, log)
    except Exception as e: log('a segunda cadeira (segue): %s' % str(e)[:160])


def _pela_vontade(ap, texto, quem, log, para=lambda: False, cumpre=None, q=casa.STELLA, aula=None):
    """QUEM RESPONDE (q), RESPONDE PELA VONTADE DELE — o MESMO Intelecto para todos (dono 29/12 22:49; até aqui só a Stella: os outros iam à frase pronta da ficha e, sem ela, subiam ao Claude toda vez).
    A STELLA RESPONDE PELA VONTADE DELA (dono 26/12; o desenho: o circuito, COMO FICARIA): o cartão, a frase pronta e a marca da ficha não decidem por ela → o que ela quis (cerebro/livre.responde), ou None = o caminho de
    reserva: não é o dono (a vontade e o diário são só para ele), o Intelecto não leu esta fala (a nuvem, o PC sem ele), ou a fala é de PERIGO, e aí a resposta é a que já está escrita, com quem chamar.
    A ELIA TAMBÉM (dono 30/12 07:25): com a aula que ele tem aberta (aula) e as ferramentas da Bíblia; a fala que ela escreve passa pela TRAVA do versículo (biblia.trava) antes de sair — a que a fonte já tinha escrita sai como está."""
    try:
        sys.path[:0] = [casa.cerebro(), casa.memoria()]; import intelecto, bibliotecaria, livre
        if quem != 'dono' or not intelecto.entendeu(texto): return None
        f = ap.lida(texto, q, quem=quem, aula=aula)
        if f and f.get('grupo') == bibliotecaria.PERIGO: return None
        r = (f or {}).get('resolve') or {}; from fonte import ferramentas; v = livre.responde(texto, bibliotecaria.fio(q, texto), ferramentas.ganha_de(f) or (r.get('ferramenta') if r.get('passos') else ''),   # a receita que virou ferramenta DELA tem o nome dela (28/12 20:44: a dica dizia "mãos", e ela, com a pesquisa na lista, pedia ajuda)
                                log=log, para=para, cumpre=cumpre and (lambda e: cumpre(e, f)), robo=q, aula=aula)
        if v and q in casa.SO_DO_DONO and v.get('escolha') == 'falar' and not v.get('da_fonte'):
            from fonte import biblia; t = biblia.trava(v.get('fala'), texto, a=aula, segue=True)
            if not t: log('a fala de %s não passou pela trava do versículo (segue pela reserva)' % q); return None
            v = dict(v, fala=t)
        return v and dict(v, entendeu=intelecto.entendeu(texto), lida=f)
    except Exception as e: log('a vontade de %s não veio (segue pela reserva): %s' % (q, str(e)[:200])); return None


# O CORPO DIZ QUEM É (dono 10/12 08:51, "um Argus só" parte 1): o Argus vive em dois lugares (o PC e a nuvem) e ninguém sabia qual tinha
# respondido nem com que código. "Argus, onde você está?" → o lugar, a versão, desde quando está de pé e — o que denuncia o "atualizou
# mas usou código antigo" — que partes em uso são mais velhas que o arquivo do disco. Sem cérebro: responde na hora, sempre.
_NASCI = globals().get('_NASCI') or time.time()   # quando ESTE corpo ficou de pé (a troca de código sem religar mantém a hora)
ONDE_ORDEM = re.compile(r'^\s*(?:argus[\s,:]+)?(?:onde\s+(?:voc[eê]|vc|c[eê])\s+(?:est[aá]|t[aá])|qual\s+(?:[eé]\s+)?(?:a\s+)?(?:sua|tua)\s+vers[aã]o)\b', re.I)


NUVEM_ORDEM = re.compile(r'^\s*(?:argus[\s,:]+)?(?:vai|v[aá]|muda|passa|troca)\s+(?:para|pra|pro)\s+(?:a\s+)?nuvem\b(?:.*?\b(\d{1,3})\s*min)?', re.I)


def vai_para_a_nuvem(CX, minutos=None):
    """'Argus, vai para a nuvem [por N minutos]': o corpo do PC sai da conversa pelo prazo (ponte_stella.sai_da_conversa) e a nuvem atende."""
    if os.environ.get('STELLA_TRABALHO'): return 'Já estou na nuvem, senhor. O PC volta sozinho quando o prazo dele acabar.'
    import ponte_stella
    ate = ponte_stella.sai_da_conversa(CX, minutos or 15)
    return ('Saindo da conversa, senhor: até as %s quem atende é a nuvem (a primeira resposta demora um pouco, ela precisa acordar). '
            'Volto sozinho nessa hora.' % time.strftime('%H:%M', time.localtime(ate)))


def quem_sou():
    import platform, subprocess
    nuvem = bool(os.environ.get('STELLA_TRABALHO')); stella = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try: versao = open(os.path.join(stella, 'VERSAO')).read().strip()   # a imagem da nuvem traz a versão escrita (central/nuvem/sobe.sh)
    except OSError:
        try: versao = subprocess.run(['git', '-C', stella, 'rev-parse', '--short', casa.ref(stella)], capture_output=True, text=True, timeout=10).stdout.strip()
        except Exception: versao = ''
    velhos = []   # o arquivo mudou depois que este corpo nasceu: o plantão religa assim que ninguém estiver trabalhando nem conversando
    for nome, m in list(sys.modules.items()):
        f = getattr(m, '__file__', None)
        if not f or not os.path.abspath(f).startswith(stella + os.sep): continue
        try:
            if os.path.getmtime(f) > _NASCI + 1: velhos.append(nome)
        except OSError: pass
    return ('Estou %s, senhor: versão %s, de pé desde %s. ' % ('na nuvem' if nuvem else 'no PC (%s)' % platform.node(), versao or 'desconhecida',
                                                               time.strftime('%d/%m %H:%M', time.localtime(_NASCI)))
            + ('Em uso, mais velho que o arquivo do disco: %s — preciso nascer de novo para ficar inteiro.' % ', '.join(sorted(velhos)[:12]) if velhos
               else 'Todo o meu código em uso é o do disco.'))


def cabeca(q): return q.upper() if q == casa.STELLA or q in casa.SO_DO_DONO else 'ARGUS'   # a sessão da cabeça de quem responde (a conversa do Claude no PC é uma só: central/trabalho.PAPEIS)
def _no_registro(q, t):
    """o que vai ao registro (ponte.log) de uma conversa: com quem é só do dono (a Elia), o caminho e os tempos, e não as palavras dele nem as dela, nem o assunto"""
    return re.sub(r'^".*"$|(?<=\()".*?"(?=\))|"[^"]*"|“[^”]*”|(?<=o assunto: ).*?(?= \((?:continua|novo)\))', '"…"', str(t), flags=re.S) if q in casa.SO_DO_DONO else str(t)   # (com aspas dentro da fala, também: sai a fala inteira)


# A CONVERSA É "DE MESA" quando a ficha lida é de TODOS e de uma destas categorias da memória: aí quem mais está na mesa pode entrar POR VONTADE
# (dono 20/12: "imagina eu chego no trabalho e dou bom dia, geralmente responde quem quer"). Pedido de trabalho nunca: é de quem responde.
DE_MESA = ('cumprimento', 'dia a dia', 'datas')
MAIS = 2   # quantos, além de quem respondeu, podem entrar por vontade numa fala (três balões no total) — o dono muda aqui
_ENTROU = {}   # quem entrou por vontade na última conversa de mesa: quem tem vontade MÉDIA entra uma sim, uma não (a variação: nunca os mesmos sempre)


def com_vontade(respondeu, na_mesa, ap, gaveta, texto, ocupado=lambda v: False, log=print):
    """QUEM MAIS QUER RESPONDER a esta fala → os nomes, na ordem da mesa (até MAIS). Só quando a ficha lida é de todos e a conversa é de mesa
    (DE_MESA). A vontade de cada um é LIDA NA FICHA DE PERSONALIDADE dele pelo Intelecto (intelecto.vontade — uma vez por ficha; dono: "existe
    literalmente a personalidade de cada robô"): alta = entra · média = uma sim, uma não · baixa = só chamado ou no assunto dele. Quem está
    OCUPADO (um trabalho dele rodando) fica quieto. Na conversa com quem é só do dono (a Elia) ninguém entra: é dos dois. E SÓ QUANDO ELE ABRE
    UMA CONVERSA, não quando continua uma (dono 29/12: "tá atrapalhando na conversa, como se alguém se intrometesse"): quem diz se a fala
    continua o assunto ou abre um novo é a leitura do Intelecto (intelecto.assunto) — continua, ou ele não leu = ninguém entra."""
    if respondeu in casa.SO_DO_DONO: return []
    f = ap._ficha(ap.fichas(), gaveta or '') if ap and gaveta else None
    if not f or (f.get('oficio') or casa.TODOS) != casa.TODOS or f.get('categoria') not in DE_MESA: return []
    sys.path.insert(0, casa.cerebro()); import intelecto
    a_ = intelecto.assunto(texto)
    if not a_ or a_[1]: log('a conversa de mesa: ele continua a conversa com %s (o assunto %s) — ninguém entra por vontade' % (respondeu, 'segue' if a_ else 'não foi lido')); return []
    out, R = [], []
    for v in na_mesa:
        if v == respondeu: continue
        if ocupado(v): R.append('%s está trabalhando: quieto' % v); continue
        vt = intelecto.vontade(casa.personalidade(v, falar=True))   # só o jeito dele (quem é, o que faz, a personalidade) — a mesma parte que vai à mesa do Intelecto em toda fala
        entra = len(out) < MAIS and (vt == 'alta' or (vt == 'media' and not _ENTROU.get(v)))
        if entra: out.append(v)
        R.append('%s: vontade %s → %s' % (v, vt or 'não lida', 'entra' if entra else 'fica calado'))
    for v in na_mesa: _ENTROU[v] = v in out
    log('a conversa de mesa ("%s", de todos): respondeu %s · %s' % (f.get('situacao') or f['assunto'], respondeu, ' · '.join(R) or 'ninguém mais na mesa'))   # o registro diz quem quis entrar e por quê (como o "quem respondeu" de toda fala)
    return out


def tambem(v, texto, em, lugar, CX, log=print, *, quem, vale=None):
    """OUTRO DA MESA TAMBÉM RESPONDE À MESMA FALA — quem entrou por vontade (com_vontade) e os outros a quem o dono falou junto: SÓ PELA MEMÓRIA (a mesma
    leitura da frase, a fala montada com a ficha DELE; nunca sobe à cabeça: custo zero). QUEM O DONO CHAMOU RESPONDE JUNTO (dono 25/12: todos ao
    mesmo tempo, sem fila): a ponte o chama assim que a leitura diz a quem ele fala, ao lado do primeiro, e cada um pega outras palavras da ficha
    (aprende.pronta); vale() = a fala do primeiro fechou, e saiu? (uma fala seguida pode ter levado esta: o que não saiu não se guarda). Quem entra por
    VONTADE fala depois, para comentar: o fio já traz o que os outros disseram.
    → a fala dele, ou None (a memória dele não tem as palavras, ou a situação é trabalho: fica calado)."""
    ap = _aprende(CX)
    try:
        ela = _pela_vontade(ap, texto, quem, log, q=v) if ap else None
        if ela:   # fala se quis falar; o resto é de quem respondeu primeiro
            if ela['escolha'] != 'falar' or vale and not vale(): return None
            import intelecto; t_ = intelecto.junta(ela['fala'], dele=texto); ap.caso(v, texto, None, t_, em=em, degrau='Vontade', lugar=lugar, consultas=[n for n, _ in ela['usou']], resultado=_o_que_fez(ela), pensou=ela.get('pensou'), quem=quem); log('cérebro respondeu (Vontade): quem respondeu: %s · entrou na conversa de mesa' % v.upper()); return t_
        pr = ap.pronta(v, texto, quem=quem) if ap else None
        if vale and not vale(): return None
        if not (pr and pr.get('resposta')): log('%s na conversa de mesa: a memória dele não tem as palavras desta fala — fica calado (%s)' % (v, _no_registro(v, _ultima_do_intelecto()))); return None
        f = None if pr.get('juntou') else ap._ficha(ap.fichas(), (pr.get('licao') or {}).get('assunto') or '')
        if f and ap.resolve_de(f, texto)[0] == 'sessao': return None   # trabalho não se faz por vontade
        ap.caso(v, texto, None, pr['resposta'], em=em, degrau='Memória', juntou=pr.get('juntou'), lugar=lugar, gaveta=None if pr.get('juntou') else (pr.get('licao') or {}).get('assunto'), licao=pr.get('licao'), consultas=pr.get('consultas'), quem=quem)   # o caso e a conversa dele (o caderno: é dali que sai o fio do próximo)
        log('cérebro respondeu (Memória) a %s: quem respondeu: %s · entrou na conversa de mesa (a mesma leitura; a fala montada com a ficha dele)' % (_no_registro(v, '"%s"' % str(texto)[:60]), v.upper()))
        return pr['resposta']
    except Exception as e: log('%s na conversa de mesa (fica calado): %s' % (v, str(e)[:160])); return None


def atende(texto, em, hist, fala, CX, log, lugar='sala', pedidos=None, tela=None, pensa=None, com_foto=False, cita=None, responde=None, mesa=None, junta=None, trocada=None, ao_claudinho=None, aula=None, *, quem):
    """O ATENDIMENTO ÚNICO — o circuito de toda fala: os comandos → A MEMÓRIA RESPONDE PRIMEIRO → só o que ela não sabe sobe (pensa) → o caso e a
    conversa ficam guardados. quem = QUEM FALA, dito pela PORTA por onde a fala chegou (dono 20/12: "eu sou O DONO, não sou CLIENTE" · "imagina um
    cliente com poderes administrativos de dono?"): 'dono' só com o carimbo que a nuvem dá pelo login dele (ponte_stella._conversa)
    — qualquer outro é cliente. O PODER VEM SÓ DESSE CARIMBO: sem ele não há ordens, veredito, "aprende", exercício,
    tela, mãos, escada nem cabeça — só a parte da memória escrita para o cliente. Obrigatório: ninguém vira dono por esquecimento.
    responde = QUEM RESPONDE (20/12, dono: "eu quero que respeite o circuito dela"): o Argus (o padrão) ou a STELLA
    (casa.STELLA) — o MESMO circuito, com a ficha, as respostas, os casos e o caderno das conversas de quem responde.
    mesa = quem está na mesa (casa.mesa): a LEITURA diz quem responde (a memória lê a frase uma vez com as fichas da mesa — aprende.
    pela_mesa: a quem o dono fala, ou quem estava falando) e `quem` é só quem estava falando. rp['quem'] = quem respondeu
    de fato · rp['para'] = a quem o dono falou (() = ninguém em especial) · rp['tambem'] = os outros a quem ele falou (respondem junto: tambem, pela ponte).
    AS FALAS SEGUIDAS (a conversa do app, 20/12 — quem as conhece é quem chama: ponte_stella._conversa): junta(quem responde) → o texto desta
    fala junto com a anterior DELE que ainda pensava (None = segue sozinha); é chamada aqui porque só depois da leitura se sabe para quem a
    fala é · trocada(fecha) = uma fala seguida levou esta: ela para onde está e não deixa resposta, caso nem caderno (rp['trocada'] — o
    texto dela já vai dentro da outra); fecha = a resposta dela vai sair agora, nenhuma a leva mais.
    ao_claudinho(texto) = o CLAUDINHO está na mesa (a mesa aberta: dono 21/12 16:41 — "a mesa aberta SÓ PARA VOCÊ ENTRAR"): ele está na
    `mesa` da leitura como os outros, e a fala que a leitura diz ser para ele vai a ele (rp['claudinho']); se era só para ele, ninguém
    daqui responde.
    aula = a aula da Elia aberta na tela dele (cerebro/fonte/biblia.aula, do pedido do app): vai com a fala até a leitura e a montagem. QUEM É SÓ DO DONO
    (casa.SO_DO_DONO: ela) não tem mãos, as ferramentas dela são a Bíblia e a aula, e o que ele lhe diz não vira veredito, jeito de dizer nem ordem de aprender."""
    q = (responde or QUEM).lower(); dono_ = quem == 'dono'
    if not dono_: pedidos = tela = None   # sem o carimbo de dono: nem as mãos nem a tela
    disse, elogio, ela = [], None, None
    def diz(t): disse.append(t); fala(t)
    rp = {'texto': None, 'degrau': None, 'caminho': [], 'tela': None, 'textos': [], 'para': (), 'tambem': []}
    t0 = time.time(); TT = []   # O CRONÔMETRO (dono 14/12 11:54: "por que o Argus demora TANTO?"): o tempo de cada etapa vai ao registro
    g_ = sys.modules.get('guarda'); g_ and g_.medida(True)   # quanto desta fala é a memória indo à nuvem: somado, ao lado de cada marca (guarda.medida)
    def marca(n): s_, n_ = g_.medida() if g_ else (0, 0); TT.append('%s %.1f' % (n, time.time() - t0) + (' (na nuvem %.1f em %d idas)' % (s_, n_) if n_ else ''))
    def levada(fecha=False): rp['trocada'] = bool(trocada and trocada(fecha)); return rp['trocada']
    if dono_ and ONDE_ORDEM.match(texto or ''): diz(quem_sou()); return rp
    mn = NUVEM_ORDEM.match(texto or '') if dono_ else None
    if mn: diz(vai_para_a_nuvem(CX, int(mn.group(1)) if mn.group(1) else None)); return rp
    try:
        ap = _aprende(CX)   # B5 (dono 06/12 23:55): o veredito do caso anterior, e "Argus, aprende/esquece: …"
        # A FRASE É LIDA UMA VEZ SÓ (dono 21/12 00:09 "Concordo" — a lentidão: a frase era lida para o veredito e de novo para a mesa, ~4 s a
        # mais por fala): a leitura da mesa vem PRIMEIRO e o veredito, logo abaixo, usa essa MESMA leitura (aprende.lida acha a da mesa: a ficha
        # lida já diz se é elogio ou bronca). O que ela decide — quem responde, a quem o dono falou — só vale depois do veredito e dos comandos.
        Q = None; apontou = None
        if cita and dono_:
            sys.path[:0] = [casa.memoria(), casa.cerebro()]; import bibliotecaria as apontou; apontou.CITOU[texto] = cita   # a fala que ele arrastou vai com esta (bibliotecaria.fio)
            while len(apontou.CITOU) > 12: apontou.CITOU.pop(next(iter(apontou.CITOU)))
        if ap and not com_foto:   # (com foto, nunca a resposta pronta: ela não viu a foto) — antes de QUALQUER cérebro (o de verdade ou o que quem chama passou — a ponte do chat sempre passa o dela)
            try: Q, para_ = ap.pela_mesa(texto, q, mesa or (q,), quem=quem, aula=aula)   # A LEITURA DIZ QUEM RESPONDE (a conversa de mesa, 20/12): a quem o dono fala, ou quem estava falando (o assunto não troca quem responde: 29/12) — uma leitura só; sem mesa (ele arrastou a fala de alguém) = só ele
            except Exception as e: log('a leitura da mesa (segue com quem estava falando): %s' % str(e)[:160])
            marca('a leitura')
            cl_ = casa.SESSAO.lower()
            if Q and cl_ in Q and ao_claudinho:   # a fala é (também) para o Claudinho: vai a ele; quem responde daqui é o resto
                try: ao_claudinho(texto); rp['claudinho'] = True; log('a leitura: a fala é para o Claudinho — foi à mesa')
                except Exception as e: log('a fala ao Claudinho não foi (%s)' % str(e)[:160])
                Q = tuple(x for x in Q if x != cl_); para_ = tuple(x for x in para_ if x != cl_)
                if not Q: return rp
            # QUEM RESPONDE, JÁ (dono 21/12 07:15: o balão do app nasce sem dono e espera este nome): quem a conversa pôs para ouvir
            # (escada.escrevendo — a ponte) fica sabendo aqui, no fim da leitura, sem esperar o veredito nem os comandos
            ouve_ = getattr(sys.modules.get('escada'), 'ouvinte', lambda: None)()
            if ouve_: ouve_('para', Q or (q,))
        if ap and dono_ and not {q, *(Q or ())} <= set(casa.SO_DO_DONO):   # julgar e ensinar são do DONO — do último caso de quem ESTAVA falando (q ainda é ele)
            try:
                if q not in casa.SO_DO_DONO and ap.julga(texto, q) == 'bom': elogio = (q, texto, cita or (ap.casos(q) or [{}])[-1].get('em'))   # o elogio não muda esta resposta: ensina depois dela (_elogio)
                elif q not in casa.SO_DO_DONO: ap.veredito(q, texto, cita=cita)   # citou uma fala dele: o veredito vai a ELA. A reclamação vem antes: o que ela desfaz não pode voltar já nesta resposta
                marca('veredito'); ensinou = ap.comando(q if q not in casa.SO_DO_DONO else Q[0], texto)
            except Exception as e: ensinou = None; log('aprendizado: %s' % str(e)[:160])
            if ensinou: diz(ensinou); return rp
        marca('veredito e comandos')
        if dono_ and EXERCICIO.match(texto):   # B6 (dono 07/12 00:00): o exercício, com os aparelhos dele no PC (uns 2 minutos; o balão pensa)
            diz(_exercicio(CX, log)); return rp
        tl, tx, pr = None, [], None   # a tela: só quando alguém a usa (abaixo)
        # A MEMÓRIA RESPONDE PRIMEIRO (dono 10/12 09:59: "precisamos consertar isso primeiro" — o bom-dia ia à IA nos dois corpos, e na
        # nuvem cada um custava o Claude): a resposta pronta da memória (aprende.pronta) sai sem pensar; só o que ela não sabe sobe a escada.
        if Q: q, rp['tambem'], rp['para'] = Q[0], list(Q[1:]), para_   # o que a leitura (lá em cima) disse: quem responde e a quem o dono falou
        junto = junta(q, rp['tambem']) if junta else None
        if junto and apontou: apontou.CITOU[junto] = cita
        if junto: texto = junto   # esta fala levou a anterior de quem responde: o texto passa a ser o das duas
        if ap and not com_foto:
            if junto:
                try: ap.pela_mesa(texto, q, (q,), quem=quem, aula=aula)   # lido de novo, uma vez, o texto junto (só ele à mesa: quem responde já está dito)
                except Exception as e: log('a leitura das falas juntas (segue): %s' % str(e)[:160])
            # O INTELECTO DISSE O QUE FAZER, E ISSO SE FAZ PRIMEIRO (dono 26/12 00:37, em todos os robôs · 21/12 08:17–08:52: "NUNCA DIGA que vai verificar
            # com palavras se suas ações não irão fazer isso"; o circuito: "a escada segue a memória", 15/12): na mesma leitura em que entendeu ele disse uma
            # das três saídas (aprende.resolve_de), e quem a cumpre é um lugar só, para a memória e para o motor (pede_stella._segue_a_memoria): a ferramenta
            # que FAZ roda já e o que ela fez é a resposta (a memória não fala por cima); a da SESSÃO sobe à cabeça de quem responde, com o "recebido" da
            # memória. A que só CONSULTA entra na mesa da montagem (bibliotecaria.para_montar): a fala sai com o que ela trouxe. O resto é conversa, ou sobe
            # A STELLA NÃO PASSA POR AQUI (dono 26/12): ela quer e escolhe (_pela_vontade), e o que escolheu se cumpre no mesmo lugar (_segue_a_memoria, com o que ela disse)
            seguiu, aula_ = None, aula if q in casa.SO_DO_DONO else None; como = []
            def cumpre(e, f): sys.path.insert(0, casa.robo('argus', 'motor')); import pede_stella; return pede_stella._segue_a_memoria(texto, f, None, como, quem=QUEM, sessao=cabeca(q), dito=e)
            ela = _pela_vontade(ap, texto, quem, log, levada, cumpre, q, aula_)   # todos (a Elia também, desde 30/12, com a aula dela)
            if levada(): return rp
            if ela:
                rp['lida'] = (ela['lida'] or {}).get('assunto'); seguiu = ela.get('seguiu'); pr = hes = None; como.insert(0, 'a vontade de quem responde: %s%s · o intelecto: %s' % (''.join('%s → ' % n for n, _ in ela['usou']), ela['escolha'], _ultima_do_intelecto()))
                if ela['escolha'] == 'falar': pensa = lambda *a: {'texto': ela['fala'], 'degrau': 'Vontade', 'caminho': como, 'consultas': [n for n, _ in ela['usou']], 'resultado': _o_que_fez(ela), 'pensou': ela.get('pensou')}
                elif seguiu: pensa = lambda *a: seguiu   # o trabalho da sessão
                # pediu ajuda: sobe a quem pensa (pensa, o de quem chamou)
            elif dono_:   # o poder (ferramenta, cabeça) só com o carimbo de dono — e com ele vale para QUEM responder (21/12 22:28: com a Stella as ferramentas não recebiam o carimbo, e "começa os seus estudos" não fazia nada); o corpo é um só (aparelho.fila)
                try: sys.path.insert(0, casa.robo('argus', 'motor')); import pede_stella; seguiu = pede_stella._segue_a_memoria(texto, ap.lida(texto, q, quem=quem, aula=aula_), None, [], quem=QUEM, sessao=cabeca(q))
                except Exception as e: log('o que o Intelecto disse para fazer (segue): %s' % str(e)[:160])
            if ela: pass
            elif seguiu and seguiu.get('degrau') == 'Ferramenta': pr = hes = None; pensa = lambda *a: dict(seguiu, caminho=list(seguiu.get('caminho') or []) + ['o intelecto: %s' % _ultima_do_intelecto()])
            else:
                try: pr = ap.pronta(q, texto, quem=quem, aula=aula_); hes = ap.hesitou(q)   # a dúvida do intelecto nesta frase (as palavras podem ter respondido no lugar dele)
                except Exception as e: pr = hes = None; log('memória (segue para o cérebro): %s' % str(e)[:160])
                if pr and pr.get('falta'): log('a memória tem a resposta de "%s", mas a loja ainda não sabe: %s — sobe' % ((pr.get('licao') or {}).get('assunto'), ', '.join(pr['falta'])[:200]))
                if seguiu and not (pr and pr.get('resposta')): pensa = lambda *a: dict(seguiu, caminho=list(seguiu.get('caminho') or []) + ['o intelecto: %s' % _ultima_do_intelecto()])   # vai à sessão: a memória não tinha o "recebido"
            sobe = (seguiu or {}).get('chama')
            if pr and pr.get('resposta'): pensa = lambda *a: {'texto': pr['resposta'], 'degrau': 'Memória', 'juntou': pr.get('juntou'), **({'chama': sobe} if sobe else {}), 'caminho': ['a memória respondeu (resposta pronta), sem pensar · o intelecto: %s' % _ultima_do_intelecto()],
                                                              'gaveta': None if pr.get('juntou') else (pr.get('licao') or {}).get('assunto'), 'licao': pr.get('licao'), 'consultas': pr.get('consultas') or [], 'hesitou': hes}   # a gaveta que respondeu (F1: o veredito ensina a ela)
        if not dono_ and not (pr and pr.get('resposta')): pensa = lambda *a: {'texto': None, 'degrau': None, 'caminho': ['sem o carimbo de dono: só a memória responde (nem a escada nem a cabeça)']}   # (pr: só existe com a memória ligada)
        falou = bool(ap and not com_foto and (pr and pr.get('resposta') or ela and ela['escolha'] == 'falar'))   # já há fala: ninguém mais pensa, nem olha a tela
        if ap and not com_foto and ouve_ and not falou: ouve_('Memória', '')   # a fala que ele começou a escrever não é a que sai (prometia, ou sobe): o balão a tira (24/12)
        marca('resposta pronta')
        # A TELA SÓ QUANDO ALGUÉM A USA (dono 21/12 00:05–00:11: "não faz sentido a mesa fazer ele mais lento só por que tá aberta" · "isso é por
        # lógica né? … o intelecto entende perfeitamente o que tô pedindo, não precisa de comandos"): até aqui ele olhava a tela do aparelho dele
        # em TODA fala, antes de saber para onde ela ia — com a mesa aberta, uma volta pela nuvem até o celular do dono, de até 5 s, num "pode
        # fazer". Agora primeiro entende e só então olha: a memória respondeu → ninguém usa a tela, não olha; a fala segue para quem toca ou
        # confere (a escada) → olha agora, uma vez. Quem chama só passa `tela` quando o caminho dele a usa (a ponte: junto com a escada).
        if tela and not falou: tl, tx = tela() or (None, []); marca('a tela')
        rp['tela'], rp['textos'] = tl, tx
        # O MESMO FIO PARA TODOS (o ponto 2, item 5 — dono 21/12: "o fio da conversa parece que tem duas ou mais saídas, se fosse uma única
        # lógica CORRETA, ele se confundiria menos"): o motor recebe o MESMO fio da leitura, da montagem e da cabeça — as falas do assunto de
        # agora, de toda a mesa, com quem disse (bibliotecaria.fio). Antes eram as 12 últimas deste robô, de qualquer assunto (conversa.recente)
        sys.path.insert(0, casa.memoria()); import bibliotecaria
        pessoa = ('dono', 'cliente')
        h = [{'de': 'dono' if a_ in pessoa else 'claude', 'sessao': None if a_ in pessoa else (q.upper() if a_ == 'robô' else a_.upper()), 'texto': t_}
             for a_, t_ in bibliotecaria.fio(q, texto)] + list(hist)
        sys.path.insert(0, casa.cerebro()); import intelecto; dito = intelecto.por_extenso(texto)   # ao cérebro, a frase com as abreviações por inteiro ("kd vc" → "cade voce"); guardado fica o original
        if levada(): return rp   # antes de pensar: a trocada não gasta motor
        try: r = (pensa or (lambda m_, tl_, tx_, h_: pela_escada(m_, tl_, tx_, h_, lugar, log, maos_de=QUEM if pedidos is not None else None)))(dito, tl, tx, h + [{'de': 'dono', 'texto': dito, 'em': em}])   # o MESMO passo nos dois lugares (13/12); na mesa, a ferramenta das mãos usa as dele (15/12)
        except Exception as e: r = {'texto': None, 'degrau': None, 'caminho': ['%s: %s' % (type(e).__name__, e)]}
        marca('a conversa lida + o cérebro')
        if levada(fecha=True): return rp   # trocada enquanto pensava: a resposta dela não sai
        rp.update(r or {}); rp['quem'] = q
        if not dono_:
            for k_ in ('acao', 'acoes', 'chama', 'recado'): rp.pop(k_, None)   # o poder vem só do carimbo: nada de gesto, sessão ou recado
        if rp.get('chama') and not rp['chama'].get('sessao'): rp['chama'] = dict(rp['chama'], sessao=cabeca(q))   # a fala que sobe vai à cabeça de QUEM RESPONDE (quem a mandou subir não sabia ainda quem era)
        # O CAMINHO VAI AO REGISTRO EM TODA CONVERSA (dono 09/12: a falha diz o motivo; 11/12: "talvez a cota do groq acabou, temos que
        # verificar" — um "bom dia" saía pelo Haiku e o registro só dizia QUEM respondeu, não por quê): quem foi pulado, quem subiu, quem resolveu
        log('cérebro %s a %s: quem respondeu: %s · %s' % ('respondeu (%s)' % rp.get('degrau') if rp.get('texto') else 'sem resposta', _no_registro(q, '"%s"' % str(texto)[:60]), q.upper(),   # QUEM RESPONDEU vai ao registro (dono 20/12: "vale você ter a informação de quem falou")
                                     ' | '.join(_no_registro(q, x)[:420] for x in (rp.get('caminho') or ['(a escada não disse o caminho)']))[:1600]))
        acoes = rp.pop('acoes', None) or []   # B2: vários passos — a ORDEM do dono e o 1º alvo passam pela trava; os outros, o aparelho confere
        quis = rp.get('acao') or (acoes[0] if acoes else None)
        rp['acao'] = toque_pedido(texto, quis, tx, hist) if pedidos is not None else None   # as mãos só com ordem do dono, e só onde ele as tem
        if not rp['acao']: acoes = []
        rp['texto'] = fala_final(texto, rp.get('texto'), quis, rp['acao'], tx, sem_maos=pedidos is None)   # nunca dizer que fez o que não fez
        if rp['texto'] and rp.get('degrau') != 'Memória': rp['texto'] = intelecto.junta(rp['texto'], dele=texto)   # A JUNÇÃO (12/12): a fala do motor também passa por ela (a da memória já veio juntada)
        if rp['texto'] != (r or {}).get('texto'): rp.pop('lingua', None)   # a fala mudou (uma frase do código, não a do motor): a língua que o motor disse não é a dela
        if rp.get('texto'): diz(rp['texto'])
        elif rp.get('acao'): pass   # o anúncio do gesto saiu: o resultado das mãos é a fala (abaixo)
        elif rp.get('chama'): pass   # no CHAT, quem responde é a sessão chamada (a ponte pede e a resposta chega pelas pendentes): não é falta de motor
        else: diz(casa.sem_motor(q)); rp['espera_motor'] = dono_   # A FICHA ÚNICA (14/12): sem motor, ele diz o da ficha; no chat a pergunta espera um motor (ponte_stella)
        if rp.get('acao') and len(acoes) > 1:   # B2: os passos em ordem, cada um conferido; o "Feito" só quando todos deram
            import queue
            def um(g):
                volta = queue.Queue(); pedidos.put((g, volta)); return volta.get()   # a mão sempre responde (o feito, o erro, ou que o corpo saiu)
            rp['resultado'], _, rp['passos'] = executa(acoes, um); rp['acao'] = acoes
            if any((a or {}).get('faz') == 'vem' for a in acoes): um({'faz': 'sai'})   # foi à tela do dono para estes passos: terminou, devolve a vez
            diz(rp['resultado'])
        elif rp.get('acao'):   # o cérebro pediu um gesto: o aparelho DELE faz e ele conta o que aconteceu
            import queue; volta = queue.Queue(); pedidos.put((rp['acao'], volta))
            res_ = volta.get(); rp['resultado'] = ('Feito: %s.' if deu(res_) else 'Não deu, senhor: %s.') % res_   # o "Feito" só quando deu (o mesmo deu dos vários passos)
            diz(rp['resultado'])
        elif quis: rp['resultado'] = rp.get('texto')   # a trava não deixou: o "Não toquei" é o resultado
        if ap:
            try:
                ap.caso(q, texto, tl, ' '.join(disse), rp.get('acao') or quis, rp.get('resultado'), em=em, estranhos=rp.get('estranhos'), degrau=rp.get('degrau') if r and r.get('texto') else ap.NINGUEM, juntou=rp.get('juntou'), lugar=lugar, consultas=rp.get('consultas'), gaveta=rp.get('gaveta'), herdou=rp.get('herdou'), tipo=rp.get('tipo'), hesitou=rp.get('hesitou'), licao=rp.get('licao'), pensou=rp.pop('pensou', None), quem=quem)   # o caso vai à CONVERSA (14/12), com o que ele disse; o cérebro fora = 'ninguém' · quem = o carimbo da porta por onde a fala chegou (18/12; lido de verdade desde 20/12)
                if ela and disse: import bibliotecaria; bibliotecaria.guarda_momento(texto, q)   # A ENTREGA (28/12; 31/12: só a INFORMAÇÃO — o que foi dito mora no histórico): o que a fala trouxe vai à ficha do assunto, só quando foi ela quem respondeu; o fato de uma pessoa que dura vai à ficha da pessoa, quem quer que responda (30/12)
                threading.Thread(target=_anota, args=(ap.PASTA, log), daemon=True).start()   # quem atendeu anota o que ela não soube (a fila do estudo), sem atrasar a conversa
            except Exception as e: log('aprendizado: %s' % str(e)[:160])
        return rp
    finally:
        if elogio and elogio[2]: threading.Thread(target=_elogio, args=(ap, *elogio, log), daemon=True).start()
        if not rp.get('trocada'):
            try: _memoria(CX).lembra(q, lugar, em, texto, ' '.join(disse))   # o mesmo momento do caso: a fala inteira, o caso fica
            except Exception as e: log('memória: %s' % str(e)[:160])
            # (pediu ajuda: ela espera a explicação chegar — ponte_stella.fecha_pendentes — e só então segue; livre antes disso, perguntava outra vez o que tinha acabado de perguntar: 26/12 23:27)
            if dono_ and q == casa.STELLA: threading.Thread(target=_ela_segue, args=(CX, log, ela and disse and (ela['entendeu'], ' '.join(disse))), daemon=True).start()
        marca('guardou'); log('tempos (s, somados desde a chegada): ' + ' · '.join(TT))


ORDEM_TAREFA = ('O dono escreveu ao Argus (%s do app LaFouch): "%s".%s É uma ORDEM DE FAZER: faça (repartindo entre os olhos), confira e '
                'responda ao dono em português simples, sem código.')


def pedido_do_olho(ch, pergunta, junto=''):
    """O PEDIDO AO ARGUS NO PC quando o cérebro chamou uma sessão (rp['chama']), no chat (a ponte):
    a sessão ARGUS = a ORDEM DE FAZER, a última ferramenta do cérebro (14/12: o cérebro escolhe, não o verbo).
    junto = a foto do chat (o caminho do arquivo), que a sessão lê, e o fio. A HORA DELE vai junto (dono 25/12: "os robôs usarem o relógio, para saber quando
    dar bom dia, boa tarde, e boa noite"): a cabeça não a sabia — o que a memória e o motor dizem acerta sozinho (intelecto/juncao.pela_hora)."""
    junto += ' (Agora, para ele, são %s: se cumprimentar, é pela hora dele.)' % time.strftime('%H:%M')
    if ch['sessao'] == casa.STELLA.upper():   # ONDE O DONO ESTÁ vai junto (20/12, "ele não consegue pegar automaticamente?"): o fuso que o celular dele manda em cada fala (casa.fuso) — a cidade de referência da região; ele acompanha se o dono viajar
        return 'O dono falou com a Stella no chat do app LaFouch: "%s".%s%s' % (pergunta, junto, (' (Onde ele está, pelo celular: o fuso %s — use a cidade desse fuso quando o pedido depender do lugar, como o tempo, e DIGA qual cidade usou; se ele disser outra, vale a dele.)' % casa.fuso()) if casa.fuso() else '')   # a memória dela não tinha as palavras: a fala sobe à cabeça dela (trabalho._pedidos_txt diz "a Stella é você", com a ficha)
    if ch['sessao'].lower() in casa.SO_DO_DONO: return 'O dono disse à %s, no chat do app LaFouch: "%s".%s' % (ch['sessao'].capitalize(), pergunta, junto)
    return ORDEM_TAREFA % ('no chat', pergunta, junto)   # a sessão ARGUS (nenhum pedido vai direto a um olho: é ela que reparte — 28/12)


def para_o_dono(txt):
    """a parte do resumo de uma sessão que é DO DONO: a linha "PARA O DONO: …" sem o "— TÉCNICO: …" (um lugar só: a fala do olho chamado pelo
    Argus e a resposta da sessão chamada pelo nome no chat — 15/12 02:28: o "TÉCNICO" aparecia no chat). Sem a marca, o texto inteiro."""
    txt = str(txt or ''); m = re.search(r'PARA O DONO:\s*(.+?)(?:\s+—\s+TÉCNICO:|$)', txt, re.S)
    return (m.group(1) if m else txt).strip().strip('"')


def quem_faz(s):
    """como o Argus diz ao dono QUEM está fazendo: a sessão dele, ou um olho (sem nome: são oito, iguais — 28/12) — um lugar só"""
    return 'a minha sessão' if s == 'ARGUS' else 'um olho meu'


def fala_do_olho(s, r):
    """o que quem recebeu o pedido diz quando o trabalho termina (s = de quem era; r = o resultado), no chat (as pendentes do chamado,
    ponte_stella.fecha_pendentes) — a linha "PARA O DONO" do resumo. A fala é dele, inteira (13/12): nenhum pedido vai direto a um olho
    (28/12), então não há "o olho tal terminou"."""
    if r.get('estado') == 'pronto': return ao_dono(para_o_dono(r.get('resumo')))
    if r.get('estado') == 'parado' and not r.get('motivo'): return 'Parei, senhor.'   # o dono mandou (trabalho.para)
    return ao_dono('não consegui terminar: %s' % str(r.get('motivo') or r.get('resumo') or r.get('estado'))[:300])


def ao_dono(frase):
    """o "senhor" UMA vez por fala (dono 21/12: "o Argus repete o pronome de tratamento"): a frase que já chama o dono de senhor vai como
    está; a que não chama ganha o "Senhor, " na frente — um lugar só para toda fala montada aqui."""
    frase = str(frase or '').strip()
    if re.search(r'\bsenhor\b', frase, re.I): return frase
    return 'Senhor, ' + frase[:1].lower() + frase[1:]


def vigia(S, CX, log):
    """O CORPO na sala até ela acabar (ou uma sala nova do dono chegar: aparelho.na_mesa manda a mão velha parar — um corpo só): as MÃOS (a
    fila que o chat usa para pedir um gesto ou a tela: aparelho.fila → a da sala). Não conversa. TUDO POR LÓGICA (dono 21/12 18:08–18:10:
    "eu quero que as ordens sejam disparadas POR LÓGICA não por TEMPO" · "elimine tudo"): sem batida de relógio — a ponte sabe que o corpo
    está vivo pela linha dele (vivo); a escuta ao vivo do PC (presenca.mjs) avisa quando o celular responde e quando a sala acaba
    (ponte_stella.MAOS), e é por isso que a ordem acorda (S.espera) e que o corpo sai."""
    if not getattr(S, 'porta', None): log('vigia: esta sala não tem porta para as mãos; o corpo não entra'); return
    import ponte_stella as P_, queue
    if not P_._pres(QUEM.lower()).get('proc'): log('vigia: sem a escuta ao vivo aqui (presenca.mjs) o corpo não entra — esperar o celular seria relógio'); return
    if not getattr(S, 'token', None): S.entra()   # quem chama (liga) já entrou: um crachá só
    M = P_.MAOS; cod = getattr(S, 'codigo', '')
    with M['cond']: M['sala'], M['fim'] = cod, ''
    p = P_._pres(QUEM.lower())['proc']; p.stdin.write(json.dumps({'sala': cod}) + '\n'); p.stdin.flush()   # a escuta passa a ouvir esta sala
    def espera(v):   # dorme até algo mudar na sala (v = a vez que quem espera viu) → '' (mudou: olhe de novo) ou o motivo de a sala ter acabado
        with M['cond']:
            M['cond'].wait_for(lambda: M['v'] != v or M['fim'] or M['sala'] != cod)
            return M['fim'] or ('outra sala' if M['sala'] != cod else '')
    S.vez, S.espera = (lambda: M['v']), espera
    # O APP SÓ LÊ AS ORDENS QUANDO HÁ ORDEM: a escuta ao vivo vê cada ordem nova na sala (a do corpo e a do Claudinho) e a ponte marca o
    # sinal do Argus (ponte_stella._ouve → sinal) — o app o escuta
    log('vigia: o corpo do Argus entrou na sala')
    para, pedidos = threading.Event(), queue.Queue()
    def acaba():   # a sala acabou (a escuta disse) ou outra sala chegou: a mão acorda e sai
        motivo = ''
        while not motivo: motivo = espera(M['v'])
        para.set(); pedidos.put(None)
    threading.Thread(target=acaba, daemon=True).start()
    CORPO['S'] = S
    try: maos_na_mesa(S, log, para, pedidos)
    finally:
        para.set(); log('vigia: o corpo saiu da sala')
        if CORPO.get('S') is S: CORPO.pop('S', None)


def claudinho_na_mesa():
    """A MESA É SÓ PARA O CLAUDINHO ENTRAR (dono 21/12 16:41): ele está na sala agora? (a própria sala diz quem entrou pela porta)"""
    S = CORPO.get('S')
    try: return bool(S) and casa.SESSAO in ((S.sala() or {}).get('sessoes') or {})
    except BaseException: return False


def ao_claudinho(texto):
    """a fala do dono que a leitura disse ser para o Claudinho vai à mesa, com o nome dele no começo (a escuta dele acorda: tools/mesa.py)."""
    S = CORPO.get('S')
    if S: S.fala('%s, o senhor disse: %s' % (casa.SESSAO, texto))


def liga(codigo, CX, log=None, abre=None, roda=None):
    """liga o corpo numa linha própria (no plantão do PC: é lá que mora a escuta ao vivo). Todo erro da linha fica escrito no vigia.log."""
    def registra(t):
        try: open(os.path.join(CX, 'sala', 'vigia.log'), 'a', encoding='utf-8').write(time.strftime('%d/%m %H:%M:%S ') + t + '\n')
        except Exception: pass
    log, abre = log or registra, abre or abre_sala
    S = abre(codigo)
    def corre():
        try: S.entra(); (roda or vigia)(S, CX, log)   # ENTRAR ANTES DE LER (06/12 18:16: sem o crachá a linha morria calada)
        except BaseException as e:
            log('vigia: parou com erro: %s: %s' % (type(e).__name__, str(e)[:300])); raise
    th = threading.Thread(target=corre, daemon=True); th.start(); ATIVO[codigo] = th; return th
