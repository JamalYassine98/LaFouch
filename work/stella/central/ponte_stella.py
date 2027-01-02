"""A PONTE: liga o app do dono ao PC.

    a escuta ao vivo (presenca.mjs) acorda a ponte → ◇ o PC está na conversa? → ela pega cada pedido novo, e ele fica anotado
    → a conversa ganha a linha dela (caminho_da_mensagem) · a ordem da Central é feita na hora (central_stella)
    e, numa linha ao lado, o resto: o que ficou no meio · o corpo volta à sala · as conversas em espera são olhadas · o PC conta o que faz

Ela mora dentro do plantão e dorme até um aviso: nada é olhado de tempo em tempo. O dono vem primeiro: nada do resto faz uma fala esperar, e o que a internet não deixou fazer é tentado de
novo. É a primeira metade da página "O CAMINHO DA MENSAGEM" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, subprocess, threading, time
import aviso, caminho_da_mensagem, central_stella, conversas_em_espera, cracha, pedido_do_app, saude, vigia

CONVERSA = ('conversa',)
ACORDA = threading.Event()                 # alguém tem trabalho para a ponte: a volta dela começa agora
AVISO = {'main': None, 'mapa': None, 'erros': None}   # o que a escuta ouviu, e o plantão trata: houve envio ao main (plantao.py) · as novidades de quem andou pelo app do Teste, e os erros que o app mandou (ciclo.py)
MAOS = {'v': 0, 'fim': '', 'sala': '', 'cond': threading.Condition()}   # a sala do corpo: v = quantas vezes algo mudou nela · fim = por que acabou ('' = viva). Quem espera uma ordem dorme até v mudar (vigia)
_ESCUTA = {}                               # robô → a escuta ao vivo dele: {proc, passe, fora: o que ela sabe, presente, ouvindo, ha: há pedido novo, erro}
_DE_NOVO = {'vezes': 0, 'marcada': False}  # quantas vezes seguidas não deu · a próxima já tem hora
LOGO = 10                                  # segundos: a escuta que cai antes disto nem abriu


# ── A ESCUTA AO VIVO ACORDA A PONTE ───────────────────────────────────────────────────────────────────

def escuta(robo='argus'): return _ESCUTA.setdefault(robo, {'proc': None, 'passe': None, 'fora': None, 'presente': False, 'erro': None, 'ouvindo': False, 'ha': False})


def diz_a_escuta(robo, **o_que):
    """→ True: ela está de pé, e recebeu"""
    p = escuta(robo)['proc']
    if p is None or p.poll() is not None: return False
    p.stdin.write(json.dumps(o_que) + '\n'); p.stdin.flush(); return True


def liga_a_escuta(CX, robo, log=print):
    """uma escuta por robô que tem corpo: marca o PC presente, e ouve os pedidos, a sala do corpo, o main, o mapa e os erros do app. Caiu: liga de novo. O dono tirou o PC da conversa: ela
    só muda a marca, e a nuvem atende; o resto ela continua a ouvir"""
    E = escuta(robo)
    if E['proc'] is None or E['proc'].poll() is not None:         # primeiro ela abre: o corpo espera por ela, e não pelo crachá
        modulos = os.environ.get('ARGUS_NODE_MODULES') or casa.robo('argus', 'setor_nuvem', 'node_modules')
        p = subprocess.Popen(['node', casa.central('presenca.mjs'), modulos, robo, 'pc'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        E.update(proc=p, passe=None, fora=None); threading.Thread(target=_ouve, args=(p, E, log), daemon=True).start()
    agora = fora(CX)
    if agora: aviso.na_hora('o PC volta à conversa', _fora_ate(CX), ACORDA.set)
    if agora != E['fora']:
        diz_a_escuta(robo, fora=agora)
        if E['fora'] is not None or agora: log('presença: o PC %s' % ('saiu da conversa por ordem do dono (a nuvem atende)' if agora else 'voltou à conversa'))
        E['fora'] = agora; E['ha'] = True                          # (o que chegou enquanto ele estava fora ainda pode esperar)
    passe = cracha.passe(robo)
    if passe == E['passe']: return
    diz_a_escuta(robo, token=passe); E['passe'] = passe            # o crachá renovou (ou ela acabou de abrir)
    if MAOS['sala'] and robo == 'argus': diz_a_escuta(robo, sala=MAOS['sala'])


def _ouve(p, E, log):
    """o que a escuta conta, uma linha por vez"""
    abriu, texto = time.time(), ''
    for linha in p.stdout:
        try: o = json.loads(linha)
        except ValueError: texto = texto if 'rror' in texto else linha.strip() or texto; continue      # (um aviso do SDK, ou por que ela não abriu: o que conta vem em JSON)
        if 'presente' in o:
            sim = o['presente'] is True
            if sim != E['presente']: log('presença: ' + ('o PC está ligado à nuvem' if sim else 'o PC ficou sem a nuvem'))
            if sim and not E['presente']: aviso.acorda()              # a internet voltou: o plantão tenta de novo o que falhou sem ela
            E['presente'] = sim
        if 'ouvindo' in o:
            sim = o['ouvindo'] is True
            if sim != E['ouvindo']: log('pedidos: ' + ('a escuta ao vivo ligou — o PC só busca quando ela avisa' if sim else 'a escuta ao vivo caiu — o PC busca a cada volta, até ela voltar'))
            E['ouvindo'] = sim
            if o.get('pedidos'): E['ha'] = True; ACORDA.set()
        if 'erro' in o:
            if o['erro'] != E['erro']: E['erro'] = o['erro']; log('presença: ' + o['erro'][:200])
            ACORDA.set()                                                # (o crachá vencido é renovado na volta)
        for k in AVISO:
            if k in o and o[k] != AVISO[k]: AVISO[k] = o[k]; aviso.acorda()
        if o.get('sala') == MAOS['sala']:
            if 'ordens' in o: pedido_do_app.sinal()                     # há ordem nova na sala: o app do dono a lê agora
            if 'respostas' in o or 'sala_fim' in o: _a_sala_mudou(o.get('sala_fim'), log)
    if E['proc'] is p: E['presente'] = E['ouvindo'] = False
    if time.time() - abriu > LOGO: ACORDA.set(); return               # ela caiu: a volta da ponte a liga de novo, já
    nao_abriu = 'a escuta não abriu (%s)' % (texto[:200] or 'sem dizer por quê')
    if nao_abriu != E['erro']: E['erro'] = nao_abriu; log('presença: ' + nao_abriu)
    _tenta_de_novo()


def _a_sala_mudou(fim, log):
    """o celular respondeu uma ordem, ou a sala do corpo acabou: quem espera acorda"""
    with MAOS['cond']:
        if fim is not None: MAOS['fim'] = str(fim)[:120]; log('mãos: a sala %s acabou (%s)' % (MAOS['sala'], MAOS['fim'])); ACORDA.set()
        MAOS['v'] += 1; MAOS['cond'].notify_all()


def o_corpo_volta(CX, log=print):
    """O CORPO SOBREVIVE AO PC RELIGAR: a última sala dele continua aberta, e ele não está lá → entra de novo. Quem diz se ela acabou é a própria
    sala; aí fica marcada, e só uma sala nova a desmarca (insistir contava como código errado)"""
    u = vigia.ultima(CX); codigo = str(u.get('codigo', ''))
    if u.get('fechada') or not (codigo.isdigit() and len(codigo) == 6) or vigia.vivo(codigo): return
    acabou = lambda: json.dump({'codigo': codigo, 'fechada': True}, open(vigia.ultima_arq(CX), 'w'))
    S = vigia.abre_sala(codigo)
    try: S.entra()
    except SystemExit: acabou(); raise
    if (S.sala() or {}).get('estado') != 'ligada': acabou(); return
    log('a sala %s continua aberta: o corpo do Argus volta sozinho' % codigo); vigia.liga(codigo, CX)


# ── ◇ O PC ESTÁ NA CONVERSA? ────────────────────────────────────────────────────────────────────────

def sai_da_conversa(CX, minutos=15):
    """O PC FORA DA CONVERSA, a pedido do dono, por um prazo: a nuvem atende, e o trabalho do PC continua. → até quando (na hora marcada ele volta: liga_a_escuta)"""
    ate = time.time() + max(1, min(int(minutos), 120)) * 60
    saude.grava(os.path.join(CX, 'fora.json'), {'ate': ate}); ACORDA.set(); return ate


def _fora_ate(CX):
    try: return float(json.load(open(os.path.join(CX, 'fora.json'))).get('ate') or 0)
    except Exception: return 0.0


def fora(CX): return _fora_ate(CX) > time.time()


# ── A PONTE PEGA O PEDIDO ──────────────────────────────────────────────────────────────────────────

def pega_os_novos(CX, log=print):
    """A PONTE PEGA O PEDIDO. Com a escuta viva e sem aviso dela, não há o que buscar. A busca falhou, ou um não deu para pegar: o aviso continua valendo, e a volta seguinte busca outra vez"""
    E = escuta()
    if E['ouvindo'] and not E['ha']: return
    E['ha'], falhou = False, None                                       # (o aviso que chegar durante a busca marca de novo)
    try:
        for doc in pedido_do_app.novos('argus', CONVERSA + central_stella.ORDENS):
            if doc['acao'] in CONVERSA and fora(CX): continue         # fica para a nuvem
            try: _um(CX, doc, log)
            except Exception as e: falhou = e                         # (um que não deu não trava os de depois)
        if falhou: raise falhou
    except Exception: E['ha'] = True; raise


def _um(CX, doc, log):
    if not pedido_do_app.pega(CX, doc): return                        # a nuvem pegou antes
    log('ponte: %s %s' % (doc['acao'], doc['_id']))
    try: (caminho_da_mensagem.abre if doc['acao'] in CONVERSA else central_stella.faz)(CX, doc, log)
    except Exception as e: pedido_do_app.falhou(CX, doc, e, log); raise


def retoma_os_pedidos(CX, log=print):
    """O QUE FICOU NO MEIO. A resposta que a nuvem não tinha recebido vai agora. O PC religou: a conversa é atendida de novo, uma vez; na segunda — e a ordem da Central, que não se repete
    sozinha — ele avisa que não terminou"""
    for doc, vezes in pedido_do_app.no_meio(CX, log):
        if doc.get('acao') in CONVERSA and not vezes: log('o PC religou no meio de %s: atendo de novo' % doc.get('_id')); pedido_do_app.anota(CX, doc, 1); caminho_da_mensagem.abre(CX, doc, log)
        else: log('o PC religou no meio de %s (%s): aviso que não terminou' % (doc.get('_id'), doc.get('acao'))); pedido_do_app.falhou(CX, doc, 'o PC religou no meio deste pedido', log)


# ── O LAÇO ──────────────────────────────────────────────────────────────────────────────────

def laco(CX, avisa=print):
    """roda enquanto o plantão viver: a cada aviso, uma volta. O que acontece vai também ao ponte.log da caixa (as últimas 200 linhas, pelo menos)"""
    def log(t): avisa(t); saude.anota(os.path.join(CX, 'ponte.log'), t, 200)
    log('ponte da Stella ligada'); pedido_do_app._SINAL['log'] = log
    for ao_lado in (lambda: aquece(CX, log), lambda: _o_canal_dos_olhos(log)): threading.Thread(target=ao_lado, daemon=True).start()
    while True: ACORDA.clear(); volta(CX, log); ACORDA.wait()


def volta(CX, log=print):
    """UMA VOLTA. Primeiro o dono: a escuta de pé, e os pedidos novos. O resto anda numa linha ao lado, e nada dele faz uma fala esperar. Cada parte por si: a que falha não para as outras"""
    deu = [saude.parte('a escuta', lambda: [liga_a_escuta(CX, robo, log) for robo in casa.CORPOS], log), saude.parte('os pedidos', lambda: pega_os_novos(CX, log), log)]
    if not all(deu): _tenta_de_novo()
    aviso.ao_lado('o resto da ponte', lambda: _o_resto(CX, log, all(deu)))


def _o_resto(CX, log, deu):
    """o que é do dono e não deu, a ponte tenta de novo sozinha; o que é só da tela espera a próxima volta"""
    deu = saude.parte('o que ficou no meio', lambda: retoma_os_pedidos(CX, log), log) and deu
    for o_que, faz in (('o corpo volta à sala', lambda: o_corpo_volta(CX, log)), ('as conversas em espera', lambda: conversas_em_espera.olha(CX, lambda doc: caminho_da_mensagem.abre(CX, doc, log), log)),
                       ('o PC conta o que faz', lambda: central_stella.conta_o_que_faz(CX, log)), ('os controles', lambda: central_stella.conta_os_controles(CX)), ('a escola', lambda: central_stella.conta_a_escola(CX, log))):
        saude.parte(o_que, faz, log)
    if deu and not pedido_do_app.por_entregar(CX) and not any(c.get('resposta') for c in conversas_em_espera.lista(CX)): _DE_NOVO['vezes'] = 0
    else: _tenta_de_novo()


def _tenta_de_novo():
    """NÃO DEU (a internet, o crachá, a nuvem fora do ar): a ponte tenta outra vez daqui a pouco, e cada vez mais longe: 5 segundos, 10, 20… até 5 minutos. O que acontecer antes (a internet
    voltou, o dono falou) a acorda já"""
    if _DE_NOVO['marcada']: return
    def vai(): _DE_NOVO['marcada'] = False; ACORDA.set()
    _DE_NOVO['marcada'] = True; aviso.na_hora('a ponte tenta de novo', time.time() + min(300, 5 * 2 ** min(_DE_NOVO['vezes'], 10)), vai); _DE_NOVO['vezes'] += 1


def aquece(CX, log=print):
    """ELA LIGA QUENTE: a memória, as fichas, o Haiku pelo plano e a Bíblia já prontos — a primeira fala não paga a partida"""
    t = time.time()
    try:
        import escada, cadernos, fichas, casos_da_conversa, informacao, licoes; from fonte.elia import a_historia, a_busca; from vontade import lembrar
        cadernos.na_caixa(CX); fichas.mapa(); casos_da_conversa.todos('argus'); [licoes.mapa(r) for r in casa.mesa('dono')]
        if escada.plano_livre(): escada.deixa_aberta('haiku')
        informacao.antes_de_ler('oi'); lembrar.da_fala('oi', casa.STELLA, CX=CX); a_historia.indice(); a_busca.versiculos()
        log('a ponte está quente (a memória, as fichas, o Haiku pelo plano e a Bíblia prontos) em %.1f s' % (time.time() - t))
        import arrumacao; threading.Thread(target=arrumacao.arruma, args=(log,), daemon=True).start()      # ficou pasta por arrumar? a segunda cadeira continua de onde parou
    except Exception as e: log('aquecer (segue frio): %s' % str(e)[:160])


def _o_canal_dos_olhos(log=print):
    """a sessão da cabeça e os olhos dela, que são outro processo, pedem os gestos por aqui (maos/canal): o corpo mora neste"""
    try: import canal; canal.atende(log)
    except Exception as e: log('o canal dos olhos não abriu: %s' % str(e)[:160])
