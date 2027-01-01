"""O CORPO DO ARGUS NO APP DO DONO (dono 21/12 16:47–16:50: "o vigia tem que estar por padrão, sem a necessidade de uma mesa aberta";
o fluxograma aprovado: work/esbocos/vigia/vigia-proposta.png). O app do Teste aberto abre a sala sozinho e manda o pedido sala_entra com o
código → a ponte do PC liga este vigia, que entra na sala como ARGUS SÓ COMO CORPO: as mãos (cumprir os gestos no cômodo dele ou, com o
"Pode" do dono, na tela dele) e os olhos (a tela do dono, o vídeo). Ele NÃO CONVERSA na sala: toda fala, com a mesa aberta ou fechada, vai
pelo chat (caminho_da_fala.atende), onde a leitura decide quem responde. Sai quando a sala acaba ou uma sala nova chega."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, time, threading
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


def maos_na_mesa(S, log, para, pedidos=None):
    """AS MÃOS DO ARGUS NA SALA: o cômodo dele no app do dono, com o crachá do vigia (aparelho.na_mesa). E A ENTRADA DOS OLHOS (28/12): cada
    olho que trabalha entra NESTA sala com o crachá dele e ganha o cômodo dele — a mesma escuta ao vivo acorda as ordens de todos."""
    import aparelho
    def entra(quem):
        O = abre_sala(S.codigo, quem); O.entra(); O.vez, O.espera = S.vez, S.espera
        return O
    aparelho.na_mesa(S, log, para, 'ARGUS', pedidos, entra)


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
