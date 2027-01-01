"""A PONTE: liga o app do dono ao PC.

    a escuta ao vivo (presenca.mjs) acorda a ponte → ◇ o PC está na conversa? → ela pega cada pedido novo, e ele fica anotado
    → a conversa ganha a linha dela (caminho_da_mensagem) · a ordem da Central é feita na hora (central_stella)
    a cada volta, também: o corpo volta à sala · o PC conta o que faz · as conversas em espera são olhadas

Ela mora dentro do plantão e dorme até um aviso: nada é olhado de tempo em tempo. É a primeira metade da página "O CAMINHO DA MENSAGEM" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, subprocess, threading, time
import aviso, caminho_da_mensagem, central_stella, conversas_em_espera, cracha, pedido_do_app, vigia

CONVERSA = ('conversa',)
ACORDA = threading.Event()                 # alguém tem trabalho para a ponte: a volta dela começa agora
AVISO = {'main': None}                     # houve envio ao main: o plantão busca o código e os pedidos (plantao.py)
MAOS = {'v': 0, 'fim': '', 'sala': '', 'cond': threading.Condition()}   # a sala do corpo: v = quantas vezes algo mudou nela · fim = por que acabou ('' = viva). Quem espera uma ordem dorme até v mudar (vigia)
_ESCUTA = {}                               # robô → a escuta ao vivo dele: {proc, passe, presente, ouvindo, ha: há pedido novo, erro}


# ── A ESCUTA AO VIVO ACORDA A PONTE ───────────────────────────────────────────────────────────────────

def escuta(robo='argus'): return _ESCUTA.setdefault(robo, {'proc': None, 'passe': None, 'presente': False, 'erro': None, 'ouvindo': False, 'ha': False})


def diz_a_escuta(robo, **o_que):
    """→ True: ela está de pé, e recebeu"""
    p = escuta(robo)['proc']
    if p is None or p.poll() is not None: return False
    p.stdin.write(json.dumps(o_que) + '\n'); p.stdin.flush(); return True


def liga_a_escuta(CX, robo, log=print):
    """uma escuta por robô que tem corpo: marca o PC presente, e ouve os pedidos, a sala do corpo e o aviso do main. Caiu: liga de novo. O PC saiu
    da conversa: ela o marca ausente, e a nuvem atende"""
    E = escuta(robo)
    if fora(CX):
        if diz_a_escuta(robo, sai=True): log('presença: o PC saiu da conversa por ordem do dono (a nuvem atende)')
        return
    try:
        passe = cracha.passe(robo)
        if E['proc'] is None or E['proc'].poll() is not None:
            modulos = os.environ.get('ARGUS_NODE_MODULES') or casa.robo('argus', 'setor_nuvem', 'node_modules')
            p = subprocess.Popen(['node', casa.central('presenca.mjs'), modulos, robo, 'pc'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1)
            E.update(proc=p, passe=None); threading.Thread(target=_ouve, args=(p, E, log), daemon=True).start()
        if passe != E['passe']:       # o crachá renovou (ou ela acabou de ligar)
            diz_a_escuta(robo, token=passe); E['passe'] = passe
            if MAOS['sala'] and robo == 'argus': diz_a_escuta(robo, sala=MAOS['sala'])
    except Exception as e:
        if str(e) != E['erro']: E['erro'] = str(e); log('presença %s (segue): %s' % (robo, str(e)[:200]))   # cada erro uma vez só no registro


def _ouve(p, E, log):
    """o que a escuta conta, uma linha por vez"""
    for linha in p.stdout:
        try: o = json.loads(linha)
        except Exception: continue    # (o aviso do SDK em texto; o erro de verdade vem em JSON)
        if 'presente' in o:
            sim = o['presente'] is True
            if sim != E['presente']: log('presença: ' + ('o PC está presente' if sim else 'o PC saiu'))
            if sim and not E['presente']: aviso.acorda()              # a internet voltou: o plantão tenta de novo o que falhou sem ela
            E['presente'] = sim
        if 'ouvindo' in o:
            sim = o['ouvindo'] is True
            if sim != E['ouvindo']: log('pedidos: ' + ('a escuta ao vivo ligou — o PC só busca quando ela avisa' if sim else 'a escuta ao vivo caiu — o PC volta a perguntar'))
            E['ouvindo'] = sim
            if o.get('pedidos'): E['ha'] = True; ACORDA.set()
        if 'erro' in o:
            if o['erro'] != E['erro']: E['erro'] = o['erro']; log('presença: ' + o['erro'][:200])
            ACORDA.set()                                                # (o crachá vencido é renovado na volta)
        if 'main' in o and o['main'] != AVISO['main']: AVISO['main'] = o['main']; aviso.acorda()
        if o.get('sala') == MAOS['sala']:
            if 'ordens' in o: pedido_do_app.sinal()                     # há ordem nova na sala: o app do dono a lê agora
            if 'respostas' in o or 'sala_fim' in o: _a_sala_mudou(o.get('sala_fim'), log)
    E['presente'] = E['ouvindo'] = False; ACORDA.set()                # a escuta caiu: a volta da ponte a liga de novo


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
    """O PC FORA DA CONVERSA, a pedido do dono, por um prazo: a nuvem atende, e o trabalho do PC continua. → até quando"""
    ate = time.time() + max(1, min(int(minutos), 120)) * 60
    json.dump({'ate': ate}, open(os.path.join(CX, 'fora.json'), 'w')); threading.Timer(max(0, ate - time.time()), ACORDA.set).start()   # na hora que ele escolheu, a ponte acorda e o PC volta
    return ate


def fora(CX):
    try: return float(json.load(open(os.path.join(CX, 'fora.json'))).get('ate') or 0) > time.time()
    except Exception: return False


# ── A PONTE PEGA O PEDIDO ──────────────────────────────────────────────────────────────────────────

def pega_os_novos(CX, log=print):
    """A PONTE PEGA O PEDIDO, e ele fica anotado até terminar. Com a escuta viva e sem aviso dela, não há o que buscar"""
    E = escuta()
    if E['ouvindo'] and not E['ha']: return
    E['ha'] = False                                                     # (o aviso que chegar durante a busca marca de novo)
    try:
        for doc in pedido_do_app.novos('argus', CONVERSA + central_stella.ORDENS):
            if doc['acao'] in CONVERSA and fora(CX): continue         # fica para a nuvem
            if not pedido_do_app.pega(doc): continue                  # a nuvem pegou antes: um atende, nunca os dois
            pedido_do_app.anota(CX, doc); log('ponte: %s %s' % (doc['acao'], doc['_id']))
            if doc['acao'] in CONVERSA: caminho_da_mensagem.abre(CX, doc, log)
            else: central_stella.faz(CX, doc, log)
    except Exception as e: E['ha'] = True; log('ponte (segue): %s' % str(e)[:200])   # a busca falhou: o aviso continua valendo na próxima volta


def retoma_os_pedidos(CX, log=print):
    """O PC RELIGOU NO MEIO? A conversa é atendida de novo, uma vez; na segunda — e a ordem da Central, que não se repete sozinha — ele avisa que não terminou"""
    for doc, vezes in pedido_do_app.no_meio(CX):
        if doc.get('acao') in CONVERSA and not vezes: log('o PC religou no meio de %s: atendo de novo' % doc.get('_id')); pedido_do_app.anota(CX, doc, 1); caminho_da_mensagem.abre(CX, doc, log)
        else: log('o PC religou no meio de %s (%s): aviso que não terminou' % (doc.get('_id'), doc.get('acao'))); pedido_do_app.falhou(doc, 'o PC religou no meio deste pedido', log); pedido_do_app.terminou(CX, doc)


# ── O LAÇO ──────────────────────────────────────────────────────────────────────────────────

def laco(CX, avisa=print):
    """roda enquanto o plantão viver: a cada aviso, uma volta. O que acontece vai também ao ponte.log da caixa (as últimas 200 linhas)"""
    def log(t):
        avisa(t)
        try:
            f = os.path.join(CX, 'ponte.log'); L = (open(f, encoding='utf-8').read().splitlines()[-199:] if os.path.exists(f) else []) + [time.strftime('%d/%m %H:%M:%S ') + t]
            open(f, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        except Exception: pass
    log('ponte da Stella ligada'); pedido_do_app._SINAL['log'] = log
    for ao_lado in (lambda: central_stella.conta_a_escola(CX, log), lambda: aquece(CX, log), lambda: _os_aparelhos_dos_olhos(log)): threading.Thread(target=ao_lado, daemon=True).start()
    try: retoma_os_pedidos(CX, log)
    except Exception as e: log('os pedidos que ficaram no meio (segue): %s' % str(e)[:200])
    while True: ACORDA.clear(); volta(CX, log); ACORDA.wait()


def volta(CX, log=print):
    """UMA VOLTA: cada parte por si, e a que falha não para as outras. O que é da tela da escola fica por último: quem chamou não espera por ela"""
    for o_que, faz in (('o corpo volta à sala', lambda: o_corpo_volta(CX, log)), ('o PC conta o que faz', lambda: central_stella.conta_o_que_faz(CX, log)), ('os controles', lambda: central_stella.conta_os_controles(CX, log)),
                       ('a escuta', lambda: [liga_a_escuta(CX, robo, log) for robo in casa.CORPOS]), ('as conversas em espera', lambda: conversas_em_espera.olha(CX, lambda doc: caminho_da_mensagem.abre(CX, doc, log), log)),
                       ('os pedidos', lambda: pega_os_novos(CX, log)), ('a escola', lambda: central_stella.conta_a_escola(CX, log))):
        try: faz()
        except (Exception, SystemExit) as e: log('%s (segue): %s' % (o_que, str(e)[:200]))


def aquece(CX, log=print):
    """ELA LIGA QUENTE: o Intelecto, a memória, o Haiku pelo plano e a Bíblia já prontos — a primeira fala não paga a partida"""
    t = time.time()
    try:
        import aprende, bibliotecaria, escada; from fonte import biblia
        aprende.na_caixa(CX); aprende._mapa_fichas(); aprende.casos('argus'); [aprende._mapa_licoes(r) for r in casa.mesa('dono')]
        if escada.plano_livre(): escada.deixa_aberta('haiku')
        bibliotecaria.estudou('oi'); biblia._historias(); biblia._versiculos()
        log('a ponte está quente (o intelecto, a memória, o Haiku pelo plano e a Bíblia prontos) em %.1f s' % (time.time() - t))
    except Exception as e: log('aquecer (segue frio): %s' % str(e)[:160])


def _os_aparelhos_dos_olhos(log=print):
    """a sessão do Argus no PC e os olhos dela pedem gestos pela pasta (maos/olho.py); os aparelhos moram neste processo"""
    try: import aparelho; aparelho.atende_pasta(log)
    except Exception as e: log('os aparelhos dos olhos (sem o canal dos olhos): %s' % str(e)[:160])
