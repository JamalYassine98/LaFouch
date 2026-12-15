"""O VIGIA DA SALA (Stella passo 3, aprovado pelo dono 05/12 12:00; esboço work/esbocos/stella-passo3/ESBOCO.md).
O dono liga o laboratório → o app manda o pedido sala_entra (com o código) → a ponte do PC liga este vigia, que entra na sala como
ARGUS (o crachá é o nome: ninguém fala com o nome de outro), diz que entrou e responde NA HORA cada mensagem nova do dono, com a tela
que vê; guarda o pacote (a mensagem + a tela) na caixa do PC para as sessões do Claude, que chegam quando acordam. Só olha e fala:
as mãos na sala esperam o vazamento fechado (passo 5). Sai quando a SALA diz que acabou (a mesa não tem prazo: dono 06/12 23:40 — só o Fechar mesa dele ou 1 h parada, quem conta é a nuvem).
CONVERSA (dono 05/12 15:10: "finalmente posso falar com meu primeiro robô"): a resposta é pensada pela STELLA no jeito do Argus
(robos/argus/motor/pede_stella.conversa: a ficha dele, a tela que o dono vê e a conversa recente; só os degraus grátis). A Stella
fora do ar = a resposta de sempre ("Recebido… estou vendo a tela…") — a sala nunca fica sem resposta."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, re, time, threading
sys.path.append(casa.robo('argus', 'setor_app'))
QUEM = 'ARGUS'
MAOS = globals().get('MAOS', {})   # código da sala → a fila das mãos do Argus nela (o cômodo dele; com a vez, a tela do dono)
def maos_vivas():   # as mãos do Argus agora (a sala mais nova com o vigia vivo) ou None — o chat usa as MESMAS (um corpo só)
    return next((m for c, m in reversed(list(MAOS.items())) if vivo(c)), None)
ATIVO = globals().get('ATIVO', {})   # código → a linha do vigia que roda nesta ponte (sobrevive ao 'código novo sem religar': o reload não pode esquecer quem está na mesa)


def vivo(codigo):
    """há um vigia VIVO nesta ponte para esta mesa? A verdade é a linha (thread), não a batida: uma resposta longa não faz o vigia 'sumir'."""
    th = ATIVO.get(str(codigo)); return bool(th and th.is_alive())


def bate_arq(CX, cod): return os.path.join(CX, 'sala', 'vigia-%s.json' % cod)   # a batida de UM vigia (uma por mesa: nunca se pisam)
def ultima_arq(CX): return os.path.join(CX, 'sala', 'ultima.json')   # a mesa mais nova que chamou o Argus (o sala_entra)


def ultima(CX):
    try: return str(json.load(open(ultima_arq(CX), encoding='utf-8')).get('codigo', ''))
    except Exception: return ''


def abre_sala(codigo):
    import ao_vivo as A
    return A.SalaNuvem(codigo, sessao=QUEM)


def _tela(S, n, prazo=3, falas=()):   # 3 s no máximo (06/12 18:41: a mesa lenta — sem a tela a tempo, ele responde com o que tem)
    """a tela que o celular mostra agora, em texto (a "coleta retrato" do laboratório): (nome, [textos de cima para baixo])."""
    try:
        S.manda(n, {'faz': 'coleta', 'modo': 'retrato'}); t = time.time(); r = None
        while time.time() - t < prazo:
            r = S.resposta(n)
            if r: break
            time.sleep(0.5)
    except BaseException: return None, []
    if not r: return None, []
    ps = (r.get('coleta') or {}).get('pecas') or []
    tx = [p['texto'].strip() for p in sorted(ps, key=lambda p: (p.get('caixa') or [0, 0])[1]) if (p.get('texto') or '').strip() and not p.get('fixo')]
    conversa = [(m.get('texto') or '').strip().lower() for m in falas if (m.get('texto') or '').strip()]
    # a CONVERSA não é a tela (dono 06/12 20:00): sai o que é uma fala da mesa (os rótulos curtos, como 'Reunião', ficam)
    tx = [t for t in tx if not (len(t) >= 12 and any(t.lower() in c or c in t.lower() for c in conversa))]
    return r.get('tela'), tx[:6]


def _olhos(pedidos, prazo=5):
    """o que está na tela do aparelho DELE agora (aparelho.olha, pela mesma fila das mãos): (tela, [textos]) ou (None, [])."""
    import queue
    volta = queue.Queue(); pedidos.put(({'faz': 'olha'}, volta))
    try: r = volta.get(timeout=prazo)
    except queue.Empty: return None, []
    return (r.get('tela'), r.get('textos') or []) if isinstance(r, dict) else (None, [])


def _numero(sala, antes):
    """o número da próxima ordem do Argus. A regra da sala só aceita ARGUS-0001…9999 e nunca o mesmo número duas vezes: conta-se em
    segundos desde que a sala abriu (uma sala dura menos de 1 h, menos de 3.600), sempre acima do anterior — sobe sozinho, também
    quando o vigia religa na mesma sala."""
    import calendar
    c = (sala or {}).get('criada') or ''
    try: s = int(time.time() - calendar.timegm(time.strptime(c[:19], '%Y-%m-%dT%H:%M:%S')))
    except ValueError: s = 0
    return min(9999, max(antes + 1, s, 1))


def _frase(tela, tx):
    if not tela and not tx: return 'a tela (não consegui ler agora)'
    return 'a tela %s' % (tela or '?') + (' (%s)' % ' · '.join(tx[:3]) if tx else '')





def para_mim(texto, historico=()):
    """PARA QUEM É: a MESMA regra das sessões (central/quem.py para_quem — a conversa de grupo, aprovada 07/12 04:16): o nome que abre
    a frase, o vocativo do fim, a resposta arrastada e o fio (quem o dono chamou por último); mesa sem ninguém = o Argus."""
    import quem   # a mesma regra das sessões (central/quem.py), na casa da Stella: existe no PC e na nuvem
    h = [dict(x, em=x.get('em') or '%06d' % i) for i, x in enumerate(historico)]
    m = texto if isinstance(texto, dict) else {'de': 'dono', 'texto': texto}
    m = dict(m, em=m.get('em') or '~')   # depois de todo o histórico
    return QUEM in quem.para_quem(m, lambda: h)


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
    # (06/12 23:25: "Argus, aperte o botão ajuste" → "Abrindo Ajustes" sem tocar, porque a ESBOCO tinha escrito "aperte Ajustes" no chat).
    # As falas já saem dos textos da tela (_tela, falas=); o que sobra é: a fala INTEIRA nunca é alvo, e o alvo tem de estar na tela.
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


EXERCICIO = re.compile(r'^\s*(?:argus[\s,:]+)?(?:faz|faça|faca|começa|comece)?\s*(?:o|um)?\s*(exerc[ií]cio|estuda|estude)\b', re.I)


def _exercicio(S, CX, log):
    try:
        sys.path[:0] = [casa.robo('argus', 'maos'), casa.robo('argus', 'motor'), casa.kit()]
        import aparelho
        S.fala(aparelho.exercicio(os.path.join(CX, 'aprendizado'), log)[:500])
    except BaseException as e:
        log('estudo: %s: %s' % (type(e).__name__, str(e)[:200])); S.fala('O exercício parou no meio, senhor: %s' % str(e)[:200])


def _pensa_licao(p):   # a Stella pensa a lição (trabalho de dentro: a escada diz o motor)
    sys.path.insert(0, casa.cerebro()); import escada
    r = escada.pensa(p, (), aceita=lambda j: isinstance(j.get('licao'), str) and bool(j['licao'].strip()), uso='dentro', prazo=25)
    return r['resposta']





def fala_final(mensagem, texto, quis, acao, textos, sem_maos=False):
    """O QUE CHEGA AO DONO quando o cérebro quis mexer (dono 07/12, achado da NUVEM na prova de raciocínio 10/12): a trava das mãos só
    troca a resposta quando ela ANUNCIA um gesto que não vai acontecer ("Abrindo Ajustes" com a mão parada, 06/12 23:25) ou quando o dono
    MANDOU mexer e não deu. Sem ordem e sem anúncio, o toque é descartado calado e a resposta certa do cérebro vai inteira."""
    if acao: return None if ANUNCIA.search(texto or '') else texto   # o gesto VAI acontecer: quem conta é o resultado das mãos, depois dele (02:16: "Toquei,
    # senhor. Tentei, senhor, mas as minhas mãos não responderam" — o anúncio saía antes e o resultado o desmentia)
    if not quis: return texto
    mandou = mandou_mexer(mensagem)
    if not mandou and not ANUNCIA.search(texto or ''): return texto
    if sem_maos: return 'Não toquei, senhor: o meu aparelho não abriu agora.'   # as mãos: o cômodo pela sala, o aparelho do olho na câmera ou o DELE (aparelho.abre); sem nenhum, só se o aparelho falhou
    return nao_toquei(mensagem, quis, textos)


def maos_espera(g):
    """quanto esperar as mãos num gesto (dono 14/12): o "vem" espera o "Pode" do dono (aparelho.VEM_ESPERA); andar até uma tela tem vários
    toques (e o toque num nome de tela anda até ela). Até 14/12 eram 20 s para tudo: o "vem" sempre "não respondeu a tempo"."""
    return 70 if (g or {}).get('faz') == 'vem' else 60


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


def no_jeito(ap, robo, texto, pr, log=print):
    """A FICHA ÚNICA (0b, dono 14/12 14:00): a memória achou uma resposta COLHIDA PARA TODOS que este robô ainda não disse no jeito dele —
    o motor a reescreve UMA vez com a ficha de personalidade dele (casa.personalidade) e ela vira lição dele (aprende.no_jeito): daí em
    diante sai da memória, sem motor. Sem motor agora = None (a pergunta segue o caminho de sempre: o cérebro pensa)."""
    sys.path.insert(0, casa.cerebro()); import escada
    q = ('QUEM VOCÊ É (a sua ficha de personalidade):\n%s\n\nA memória tem esta resposta, escrita para TODOS os robôs: "%s". Diga a MESMA '
         'ideia no SEU jeito, para quem fala com você (até 2 frases curtas, na mesma língua dela). Responda SÓ com JSON: {"resposta": "…"}.'
         '\n\nA frase a que ela responde: "%s"' % (casa.personalidade(robo), pr['texto_cru'], texto[:300]))
    try:
        r = escada.soma(q, aceita=lambda j: isinstance(j.get('resposta'), str) and j['resposta'].strip(), prazo=30)
        j = r.get('resposta') or {}
        if not j.get('resposta'): return None
        ap.no_jeito(robo, pr['crua'], j['resposta'])
        log('a ficha única: a resposta colhida "%s" agora é do %s no jeito dele (%s)' % (pr['texto_cru'][:60], robo, r.get('degrau')))
        return {'resposta': j['resposta'].strip(), 'licao': pr['crua']}
    except Exception as e: log('a ficha única (segue para o cérebro): %s' % str(e)[:160]); return None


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
    """AS MÃOS DO ARGUS NA SALA: o cômodo dele no app do dono, com o crachá do vigia (aparelho.na_mesa)."""
    sys.path[:0] = [casa.robo('argus', 'maos'), casa.robo('argus', 'motor'), casa.kit()]
    import aparelho
    aparelho.na_mesa(S, log, para, 'ARGUS', pedidos)


# UM ARGUS SÓ (dono 07/12 04:21: "EU FALEI desde o princípio que é um Argus só"). O atendimento de UMA mensagem do dono, igual em todo
# lugar onde ele está — a Reunião (o vigia, com a sala) e o escritório dele (a ponte, pelo pedido de conversa): os comandos de aprender
# ("Argus, aprende/esquece/aprova…"), o veredito do caso anterior, a lição que ele mesmo rascunha quando errou, o exercício, o cérebro,
# as mãos (só onde ele tem o aparelho), o caso gravado e a MEMÓRIA ÚNICA — a da Stella (memoria/conversa.py): o que se falou num lugar ele sabe no outro.
# fala(texto) = como ele responde ali (S.fala na sala; a resposta do pedido no escritório). Volta a resposta do cérebro (rp).
def _memoria(CX=None):   # a MEMÓRIA DA STELLA (memoria/conversa.py): o cérebro é dela, o Argus é um pedaço (dono 07/12 04:45)
    sys.path.insert(0, casa.memoria()); import conversa
    if CX: conversa.PASTA = os.path.join(CX, 'memoria')   # a caixa de quem chamou (a prova passa uma de mentira: nunca escreve no PC)
    return conversa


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


def atende(texto, em, hist, fala, CX, log, lugar='reuniao', pedidos=None, tela=None, pensa=None, S=None, com_foto=False, cita=None):
    disse = []
    def diz(t): disse.append(t); fala(t[:500])
    rp = {'texto': None, 'degrau': None, 'caminho': [], 'tela': None, 'textos': []}
    t0 = time.time(); TT = []   # O CRONÔMETRO (dono 14/12 11:54: "por que o Argus demora TANTO?"): o tempo de cada etapa vai ao registro
    def marca(n): TT.append('%s %.1f' % (n, time.time() - t0))
    if ONDE_ORDEM.match(texto or ''): diz(quem_sou()); return rp
    mn = NUVEM_ORDEM.match(texto or '')
    if mn: diz(vai_para_a_nuvem(CX, int(mn.group(1)) if mn.group(1) else None)); return rp
    try:
        import estuda
        if estuda.PARA_ORDEM.match(texto or ''):   # "Stella, para os estudos" (pedido-estudar, dono 08/12): a placa livre na hora
            estuda.pede_parar(CX, 'dono (conversa)'); diz('Parando os estudos agora, senhor. A placa fica livre.'); return rp
        ap = _aprende(CX)   # B5 (dono 06/12 23:55): o veredito do caso anterior, e "Argus, aprende/esquece: …"
        ruim = False
        if ap:
            try:
                sys.path.insert(0, casa.cerebro()); import intelecto; intelecto.ligado(); marca('o intelecto pronto')
                ruim = ap.veredito(QUEM.lower(), texto, cita=cita) == 'ruim'   # citou uma fala dele: o veredito vai a ELA
                marca('veredito'); ensinou = ap.comando(QUEM.lower(), texto) or ap.decide(QUEM.lower(), texto)
            except Exception as e: ensinou = None; log('aprendizado: %s' % str(e)[:160])
            if ensinou: diz(ensinou); return rp
        marca('veredito e comandos')
        if EXERCICIO.match(texto):   # B6 (dono 07/12 00:00): o exercício precisa das mãos e da câmera — só na Reunião
            if S is None: diz('O exercício é na Reunião, senhor: lá eu tenho as minhas mãos e a câmera. Abra a mesa e diga "Argus, exercício".'); return rp
            diz('Começando o exercício, senhor: abro uma cópia do app com um defeito escondido e procuro tela por tela. Uns 2 minutos.')
            threading.Thread(target=_exercicio, args=(S, CX, log), daemon=True).start(); return rp
        if ruim and ap:   # B5 parte 3: errou → ele mesmo escreve a lição e pede a aprovação do dono (pendente até lá)
            try:
                lic = ap.rascunha(QUEM.lower(), ap.ultimo_ruim(QUEM.lower()), _pensa_licao)
                if lic: diz('Anotei o meu erro, senhor. Lição para o senhor aprovar: "%s" — diga "Argus, aprova" ou "Argus, recusa".' % lic)
            except Exception as e: log('aprendizado: %s' % str(e)[:160])
        tl, tx = (tela() if tela else None) or (None, [])
        rp['tela'], rp['textos'] = tl, tx
        # A MEMÓRIA RESPONDE PRIMEIRO (dono 10/12 09:59: "precisamos consertar isso primeiro" — o bom-dia ia à IA nos dois corpos, e na
        # nuvem cada um custava o Claude): a resposta pronta da memória (aprende.pronta) sai sem pensar; só o que ela não sabe sobe a escada.
        if ap and not com_foto:   # (com foto, nunca a resposta pronta: ela não viu a foto) — antes de QUALQUER cérebro (o de verdade ou o que quem chama passou — a ponte do chat sempre passa o dela)
            try: pr = ap.pronta(QUEM.lower(), texto); hes = ap.hesitou(QUEM.lower())   # a dúvida do intelecto nesta frase (as palavras podem ter respondido no lugar dele)
            except Exception as e: pr = hes = None; log('memória (segue para o cérebro): %s' % str(e)[:160])
            if pr and pr.get('crua'): pr = no_jeito(ap, QUEM.lower(), texto, pr, log)   # a ficha única: a colhida de todos sai no jeito dele (uma vez)
            if pr and pr.get('resposta'): pensa = lambda *a: {'texto': pr['resposta'], 'degrau': 'Memória', 'juntou': pr.get('juntou'), 'caminho': ['a memória respondeu (resposta pronta), sem pensar'],
                                                              'gaveta': None if pr.get('juntou') else (pr.get('licao') or {}).get('assunto'), 'hesitou': hes}   # a gaveta que respondeu (F1: o veredito ensina a ela)
        marca('resposta pronta')
        mem = _memoria(CX).recente(QUEM.lower(), lugar); vistos = {(x.get('em'), x.get('texto')) for x in hist}
        h = sorted([x for x in mem if (x['em'], x['texto']) not in vistos] + list(hist), key=lambda x: x.get('em', ''))
        sys.path.insert(0, casa.cerebro()); import intelecto; dito = intelecto.por_extenso(texto)   # ao cérebro, a frase com as abreviações por inteiro ("kd vc" → "cade voce"); guardado fica o original
        try: r = (pensa or (lambda m_, tl_, tx_, h_: pela_escada(m_, tl_, tx_, h_, lugar, log)))(dito, tl, tx, h + [{'de': 'dono', 'texto': dito, 'em': em}])   # o MESMO passo nos dois lugares (13/12)
        except Exception as e: r = {'texto': None, 'degrau': None, 'caminho': ['%s: %s' % (type(e).__name__, e)]}
        marca('a conversa lida + o cérebro')
        rp.update(r or {})
        # O CAMINHO VAI AO REGISTRO EM TODA CONVERSA (dono 09/12: a falha diz o motivo; 11/12: "talvez a cota do groq acabou, temos que
        # verificar" — um "bom dia" saía pelo Haiku e o registro só dizia QUEM respondeu, não por quê): quem foi pulado, quem subiu, quem resolveu
        log('cérebro %s a "%s": %s' % ('respondeu (%s)' % rp.get('degrau') if rp.get('texto') else 'sem resposta', str(texto)[:60],
                                       ' | '.join(str(x)[:160] for x in (rp.get('caminho') or ['(a escada não disse o caminho)']))[:1200]))
        acoes = rp.pop('acoes', None) or []   # B2: vários passos — a ORDEM do dono e o 1º alvo passam pela trava; os outros, o aparelho confere
        quis = rp.get('acao') or (acoes[0] if acoes else None)
        rp['acao'] = toque_pedido(texto, quis, tx, hist) if pedidos is not None else None   # as mãos só com ordem do dono, e só onde ele as tem
        if not rp['acao']: acoes = []
        rp['texto'] = fala_final(texto, rp.get('texto'), quis, rp['acao'], tx, sem_maos=pedidos is None)   # nunca dizer que fez o que não fez
        if rp['texto'] and rp.get('degrau') != 'Memória': rp['texto'] = intelecto.junta(rp['texto'])   # A JUNÇÃO (12/12): a fala do motor também passa por ela (a da memória já veio juntada)
        if rp['texto'] != (r or {}).get('texto'): rp.pop('lingua', None)   # a fala mudou (uma frase do código, não a do motor): a língua que o motor disse não é a dela
        if rp.get('texto'): diz(rp['texto'])
        elif rp.get('acao'): pass   # o anúncio do gesto saiu: o resultado das mãos é a fala (abaixo)
        elif S is not None: diz('Recebido: "%s". Estou vendo %s. O Claude responde quando chegar.' % (texto[:200], _frase(tl, tx)))
        else: diz(casa.sem_motor(QUEM.lower())); rp['espera_motor'] = True   # A FICHA ÚNICA (14/12): sem motor, ele diz o da ficha; no chat a pergunta espera um motor (ponte_stella)
        if rp.get('recado') and S is not None:   # na MESA: o recado sai com o NOME da sessão no começo — a escuta dela acorda (tools/mesa.py);
            diz('%s, recado do senhor: %s' % (rp['recado']['sessao'], rp['recado']['texto']))   # no CHAT, quem entrega é a ponte (ponte_stella.responde)
        if rp.get('chama') and S is not None:   # na MESA: o Argus chamou o olho certo e a resposta chega na mesa quando a sessão conferir
            # (no CHAT e no escritório, quem pede é a conversa — ponte_stella.conversa — e a resposta chega pelas pendentes, como a do recado)
            threading.Thread(target=chama_olho, args=(rp['chama'], texto, fala, log), daemon=True).start()
        if rp.get('acao') and len(acoes) > 1:   # B2: os passos em ordem, cada um conferido; o "Feito" só quando todos deram
            import queue
            def um(g):
                volta = queue.Queue(); pedidos.put((g, volta))
                try: return volta.get(timeout=maos_espera(g))
                except queue.Empty: return 'não achei: as minhas mãos não responderam a tempo'
            rp['resultado'], _, rp['passos'] = executa(acoes, um); rp['acao'] = acoes
            if any((a or {}).get('faz') == 'vem' for a in acoes): um({'faz': 'sai'})   # foi à tela do dono para estes passos: terminou, devolve a vez
            diz(rp['resultado'])
        elif rp.get('acao'):   # o cérebro pediu um gesto: o aparelho DELE faz e ele conta o que aconteceu
            import queue; volta = queue.Queue(); pedidos.put((rp['acao'], volta))
            try: res_ = volta.get(timeout=maos_espera(rp['acao'])); rp['resultado'] = ('Feito: %s.' if deu(res_) else 'Não deu, senhor: %s.') % res_   # o "Feito" só quando deu (o mesmo deu dos vários passos)
            except queue.Empty: rp['resultado'] = 'Tentei, senhor, mas as minhas mãos não responderam a tempo.'
            diz(rp['resultado'])
        elif quis: rp['resultado'] = rp.get('texto')   # a trava não deixou: o "Não toquei" é o resultado
        if ap:
            try:
                ap.caso(QUEM.lower(), texto, tl, ' '.join(disse), rp.get('acao') or quis, rp.get('resultado'), em=em, estranhos=rp.get('estranhos'), degrau=rp.get('degrau') if r and r.get('texto') else ap.NINGUEM, juntou=rp.get('juntou'), lugar=lugar, consultas=rp.get('consultas'), gaveta=rp.get('gaveta'), herdou=rp.get('herdou'), tipo=rp.get('tipo'), hesitou=rp.get('hesitou'))   # o caso vai à CONVERSA (14/12), com o que ele disse; o cérebro fora = 'ninguém'
                nova = ap.aprende_do_uso(QUEM.lower(), texto)   # respondi igual em 3 ocasiões e o dono não reclamou: da próxima vez sai da memória
                if nova and nova.get('estado') == 'pendente':   # um fato que repeti: não guardo sozinho, pergunto (o silêncio não é aprovação)
                    diz('Senhor, a "%s" já respondi %d vezes "%s". Guardo essa resposta na memória? (sim ou não)' % (nova['pergunta'][:80], ap.APRENDE_EM, nova['resposta'][:200]))
                elif nova: log('aprendi com o uso: "%s" → "%s"' % (' / '.join(nova.get('perguntas') or [])[:80], nova.get('resposta', '')[:80]))
                threading.Thread(target=_anota, args=(ap.PASTA, log), daemon=True).start()   # quem atendeu anota o que ela não soube (a fila do estudo), sem atrasar a conversa
            except Exception as e: log('aprendizado: %s' % str(e)[:160])
        return rp
    finally:
        try: _memoria(CX).lembra(QUEM.lower(), lugar, em, texto, ' '.join(disse))   # o mesmo momento do caso: a fala inteira, o caso fica
        except Exception as e: log('memória: %s' % str(e)[:160])
        marca('guardou'); log('tempos (s, somados desde a chegada): ' + ' · '.join(TT))


ORDEM_TAREFA = ('O dono escreveu ao Argus (%s do app LaFouch): "%s".%s É uma ORDEM DE FAZER: faça (repartindo entre os olhos), confira e '
                'responda curto ao dono (até 4 frases, em português, sem código).')
OLHO_TAREFA = ('O Argus está na mesa com o dono e precisa de um FATO do projeto para responder. O dono perguntou: "%s". O que achar: %s. '
               'Leia o que precisar (CLAUDE.md, docs/, work/esbocos/…) e NÃO mude nada no projeto. Termine o resumo com UMA linha assim: '
               '"PARA O DONO: <a resposta em até 2 frases, em português, dizendo de onde tirou>".')


def pedido_do_olho(ch, pergunta, lugar, junto=''):
    """O PEDIDO AO ARGUS NO PC quando o cérebro chamou uma sessão (rp['chama']), num lugar só — a mesa (chama_olho) e o chat (a ponte):
    a sessão ARGUS = a ORDEM DE FAZER, a última ferramenta do cérebro (14/12: o cérebro escolhe, não o verbo); um olho = o FATO que ele acha.
    junto = a foto do chat (o caminho do arquivo), que a sessão lê."""
    if ch['sessao'] == 'ARGUS': return ORDEM_TAREFA % ('no chat' if lugar == 'chat' else 'na mesa', pergunta, junto)
    return OLHO_TAREFA % (str(pergunta)[:300], ch['tarefa'])


def para_o_dono(txt):
    """a parte do resumo de uma sessão que é DO DONO: a linha "PARA O DONO: …" sem o "— TÉCNICO: …" (um lugar só: a fala do olho chamado pelo
    Argus e a resposta da sessão chamada pelo nome no chat — 15/12 02:28: o "TÉCNICO" aparecia no chat). Sem a marca, o texto inteiro."""
    txt = str(txt or ''); m = re.search(r'PARA O DONO:\s*(.+?)(?:\s+—\s+TÉCNICO:|$)', txt, re.S)
    return (m.group(1) if m else txt).strip().strip('"')


def fala_do_olho(s, r):
    """o que o Argus diz quando o olho `s` termina (r = o resultado dele), num lugar só: na mesa (chama_olho) e no chat (as pendentes
    do chamado do Argus, ponte_stella.fecha_pendentes) — a linha "PARA O DONO" do olho, dizendo quem conferiu."""
    if r.get('estado') == 'pronto':
        dito = para_o_dono(r.get('resumo'))
        return (('Senhor, ' + dito[:1].lower() + dito[1:]) if s == 'ARGUS' else 'A %s conferiu, senhor: %s' % (s, dito))[:500]   # ARGUS = a ordem que ele mesmo fez (13/12)
    return ('Senhor, não consegui terminar: %s' if s == 'ARGUS' else 'Senhor, a ' + s + ' não conseguiu conferir: %s') % str(r.get('motivo') or r.get('resumo') or r.get('estado'))[:300]


def chama_olho(ch, pergunta, fala, log=print, pede=None, resultado=None, raiz=None, espera=20, prazo=1800):
    """O ARGUS CHAMA O OLHO (dono 08/12 18:17: "o exemplo PERFEITO"): o pedido ao Argus no PC da sessão (pelo plano primeiro; o plantão
    roda), espera o resultado e fala na mesa o que ela achou, dizendo quem conferiu. Nunca fica mudo: erro e demora também são ditos."""
    import trabalho as T
    s = ch['sessao']; nuvem = bool(os.environ.get('STELLA_TRABALHO')) and pede is None   # na nuvem não há plantão: o corpo dá a volta (lugar.volta)
    try: pid = (pede or T.pede_local)(s, pedido_do_olho(ch, pergunta, 'mesa'), 'ARGUS')
    except Exception as e: fala('Senhor, não consegui chamar a %s agora (%s).' % (s, str(e)[:120])); return None
    log('o Argus chamou o olho %s: %s' % (s, pid))
    fim = time.time() + prazo
    while time.time() < fim:
        if nuvem: import lugar; lugar.volta(log)
        time.sleep(espera)
        r = (resultado or T.resultado)(raiz or casa.raiz(), {'id': pid, 'papel': s})
        if not r or r.get('estado') not in T.ESTADOS_FIM: continue
        fala(fala_do_olho(s, r)); return pid
    fala('Senhor, a %s ainda não terminou de conferir (o PC pode estar ocupado ou desligado). Pergunte de novo daqui a pouco.' % s)
    return pid


ENTREI = 'Entrei. Estou olhando a tela.'
SEM_PC = 'Senhor, o PC está desligado. Sigo assim, um pouco mais lento.'   # B8 (dono 05/12 23:50): um Argus só — onde ele trabalha não vira outro Argus


def respondido_ate(S):   # a troca PC ↔ nuvem é do MOLDE da Stella (central/lugar.py); aqui só o nome do Argus na sala
    import lugar
    return lugar.respondido_ate(S, QUEM)


def _primeira(S, texto):   # a 1ª fala troca o "pensando…" que a nuvem deixou enquanto a máquina ligava (B8), se a sala souber trocar
    (getattr(S, 'chegou', None) or S.fala)(texto)


def vigia(S, CX, log, dorme=time.sleep, pensa=None, maos=True, abertura=ENTREI, desde=None, troca=None, ao_sair=None, ao_entrar=None):
    """roda até a sala dizer que acabou. Responde só o dono (as sessões falam por si).
    B8 (aprovado 05/12 23:54) — a mesa passa de um lugar ao outro sem parecer outro Argus: abertura=None entra calado (o PC que recebe
    a mesa da nuvem); desde = a última mensagem já respondida por quem saiu (nada do dono fica sem resposta na troca); troca() = True
    quando o PC voltou e quer a mesa: termina as respostas em curso e sai; ao_sair(visto) avisa até onde respondeu."""
    pasta = os.path.join(CX, 'sala'); os.makedirs(pasta, exist_ok=True)
    bat, pac = bate_arq(CX, getattr(S, 'codigo', '')), os.path.join(pasta, 'pacote.jsonl')
    if not getattr(S, 'token', None): S.entra()   # quem chama (liga) já entrou para ler a conversa: um crachá só
    if ao_entrar: ao_entrar()
    visto = desde if desde is not None else max([m.get('em', '') for m in S.mensagens()] or [''])   # o que já estava no chat antes de entrar não é respondido
    if abertura: _primeira(S, abertura)
    log('vigia: entrou na sala')
    para = threading.Event()
    def pulsa():   # a BATIDA é do relógio, não do laço: durante uma resposta longa (a Stella pensando) o laço não passa por aqui e a batida
        while not para.is_set():   # parava >30 s → a ponte achava a mesa abandonada, entrava de novo (derrubando o crachá dele e das mãos) e abria um 2º vigia
            try: json.dump({'codigo': getattr(S, 'codigo', ''), 'batida': time.time()}, open(bat, 'w'))
            except Exception: pass
            para.wait(5)
    threading.Thread(target=pulsa, daemon=True).start()
    import queue; pedidos = None
    if maos and getattr(S, 'porta', None):   # a câmera dele na Reunião + as MÃOS (a fila que o cérebro usa para pedir um gesto)
        pedidos = queue.Queue(); threading.Thread(target=maos_na_mesa, args=(S, log, para, pedidos), daemon=True).start()
        MAOS[getattr(S, 'codigo', '')] = pedidos   # O CORPO DELE (14/12): as mesmas mãos servem a conversa do chat (ponte_stella) — minha tela / a sua pela vez
    n = 0; ultimas, fechou = [], False
    while True:
        try:
            sala = S.sala() or {}
            if sala.get('estado') != 'ligada': fechou = True; break
            ultimas = S.mensagens() or ultimas   # a conversa da mesa (a ata usa a última que conseguiu ler)
            for m in sorted((m for m in ultimas if m.get('de') == 'dono' and m.get('em', '') > visto), key=lambda m: m['em']):
                visto = m['em']
                import dono; dono.falou(CX, 'mesa')   # o dono está trabalhando (o estudo sozinho espera) — escreva ele para quem for
                hist =[x for x in S.mensagens() if x.get('em', '') < m['em']]
                if not para_mim(m, hist): continue   # falou com outro da mesa: o Argus fica quieto
                n = _numero(sala, max(n, getattr(S, 'inicio', 0)))   # o número vem depois das ordens passadas pela faxina
                def tela(n=n, hist=hist):   # a tela DELE (onde as mãos tocam); sem o aparelho dele, a do celular do dono, como antes
                    tl, tx = _olhos(pedidos) if pedidos is not None else (None, [])
                    return (tl, tx) if tl is not None else _tela(S, n, falas=hist)
                rp = atende(m.get('texto') or '', m['em'], hist, S.fala, CX, log, lugar='reuniao', pedidos=pedidos, pensa=pensa, S=S, tela=tela)
                with open(pac, 'a', encoding='utf-8') as f: f.write(json.dumps({'em': m['em'], 'texto': m.get('texto'), 'tela': rp.get('tela'), 'textos': rp.get('textos'), 'argus': rp.get('texto'), 'degrau': rp.get('degrau'), 'caminho': rp.get('caminho')}, ensure_ascii=False) + '\n')
            json.dump({'codigo': getattr(S, 'codigo', ''), 'batida': time.time()}, open(bat, 'w'))
            if ultima(CX) not in ('', getattr(S, 'codigo', '')): log('vigia: o senhor abriu outra mesa; o Argus vai para ela'); break   # um corpo só: as mãos já foram
            if troca and troca(): log('vigia: o PC voltou; a mesa passa a ele'); break   # depois de responder tudo o que já estava escrito
        except SystemExit as e:   # a sala fechou para o Argus (desligada, vencida ou sem permissão): sai
            log('vigia: %s' % str(e)[:200]); break
        except (TimeoutError, ConnectionError, OSError) as e:   # a internet piscou (20:05: um 'read timed out' derrubou o Argus da mesa):
            log('vigia: a internet falhou (%s: %s); sigo na mesa' % (type(e).__name__, str(e)[:120])); dorme(3); continue   # tenta de novo
        dorme(1)
    para.set(); MAOS.pop(getattr(S, 'codigo', ''), None); log('vigia: saiu da sala')
    if fechou:   # A ATA (ponto 3, aprovado pelo dono 07/12): a mesa fechou → a Stella escreve o que foi decidido, o que ficou e quem fez
        try:
            sys.path.insert(0, casa.memoria()); import ata
            a = ata.escreve(getattr(S, 'codigo', ''), ultimas); ata.guarda_ata(a, CX)
            log('ata: %s — %d decididos, %d pendentes' % ((a or {}).get('titulo'), len((a or {}).get('decidido') or []), len((a or {}).get('pendente') or [])))
        except Exception as e: log('ata: %s: %s' % (type(e).__name__, str(e)[:160]))
    if ao_sair: ao_sair(visto)


def liga(codigo, CX, log=None, nuvem=None, abre=None, roda=None, dorme=time.sleep):
    """liga o vigia numa linha própria (dentro do plantão do PC).
    B8 · a mesa passa da nuvem ao PC (lado do PC): nuvem() = o mesmo Argus está trabalhando na nuvem (presenca/argus/nuvem.on, que a
    ponte lê ao vivo). Ela sai sozinha ao ver o PC presente, depois de terminar a resposta em curso — o PC espera ela apagar (lógica,
    sem relógio: nunca os dois falando juntos). Se o Argus já falou nesta sala (lá ou aqui), o PC entra CALADO e segue de onde ele
    parou (respondido_ate: nada do dono fica sem resposta, nada é respondido duas vezes); sala nova = entra como sempre."""
    def registra(t):
        try: open(os.path.join(CX, 'sala', 'vigia.log'), 'a', encoding='utf-8').write(time.strftime('%d/%m %H:%M:%S ') + t + '\n')
        except Exception: pass
    log, abre = log or registra, abre or abre_sala
    espera = bool(nuvem and nuvem())
    S0 = None if espera else abre(codigo)   # sem esperar, a sala abre aqui mesmo: o erro volta no pedido (como sempre)
    def corre(S=S0):
        # ENTRAR ANTES DE LER (teste da v655, 06/12 18:16): ler a conversa sem o crachá dava 403 e a linha morria CALADA — o Argus
        # nunca chegava e o vigia.log não dizia nada. Agora entra primeiro, e todo erro da linha fica escrito no vigia.log.
        try:
            if espera:
                log('vigia: o Argus está na mesa pela nuvem; espero ela sair')
                while nuvem(): dorme(1)   # se a mesa acabar nesse meio-tempo, a sala recusa a entrada logo abaixo e ele não fica
                S = abre(codigo)
            S.entra()
            ja = any(m.get('sessao') == QUEM for m in S.mensagens())
            (roda or vigia)(S, CX, log, **({'abertura': None, 'desde': respondido_ate(S)} if ja else {}))
        except BaseException as e:
            log('vigia: parou com erro: %s: %s' % (type(e).__name__, str(e)[:300])); raise
    th = threading.Thread(target=corre, daemon=True); th.start(); ATIVO[codigo] = th; return th
