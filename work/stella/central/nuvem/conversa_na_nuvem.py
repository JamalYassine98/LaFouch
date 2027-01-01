"""A NUVEM ATENDE: o PC está desligado, e a conversa com o senhor continua.

    nasceu um pedido e o PC não diz "estou aqui", ou ele caiu com alguém à espera, e cabe no grátis do mês (functions/stellamesa.js) → uma máquina liga, e nasce do main (mesa.py)
    → ela diz "estou aqui" (quem a liga, e o app, sabem por isso que há uma de pé)
    → O MESMO ATENDIMENTO do PC (caminho_da_mensagem): as mesmas lições, a mesma memória, na hora do senhor. Quem pensa é a escada
    → a cada volta: ◇ o PC voltou? é dele de novo · três minutos calada? diz que sai, olha uma última vez, desliga, e soma o que gastou no livro das cotas

Ela é MAIS FRACA QUE O PC: não tem o Intelecto, que mora na placa dele; e é SEM CORPO: a escuta ao vivo, que acorda o corpo no app do dono, é só do PC
(presenca.mjs). É a primeira metade da página "A NUVEM" do circuito; a outra, o trabalho do Claudinho, é trabalho_na_nuvem."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, shutil, subprocess, threading, time
import caminho_da_cabeca, caminho_da_mensagem as caminho, conversas_em_espera, cotas, cracha, pedido_a_cabeca, pedido_do_app, saude, vagas

CALADA = 180                     # segundos sem conversa nova: ela desliga (a próxima liga outra)
MARCA = 30                       # segundos: ela renova o "estou aqui". Calada há 90, conta como caída (a mesma conta de functions/stellamesa.js e do app, src/89-notificacoes.js)
RECENTE = 2 * 3600               # segundos: o que o PC pegou e largou há mais que isto já não é a conversa de agora (a mesma conta de functions/stellamesa.js)
PRESA = 600                      # segundos sem acabar uma volta: ela travou, e deixa de dizer que está aqui
CPU, GIB = 1, 2                  # o tamanho da máquina (sobe.sh): a cota soma o que ela usa
CLAUDE = os.path.expanduser('~/.local/bin/claude')                               # onde o instalador oficial põe o programa dos olhos
O_PROJETO = ('/*', '!/work/obsoletos/', '!/work/ideias/', '!/work/s[0-9]*/',     # o que os olhos abrem do projeto: tudo, menos as pastas velhas, as fotos e os
             *('!*.' + x for x in 'jpg jpeg png webp gif mp4 wav mp3 ogg apk zip'.split()))   # filmes, que não cabem na máquina (uns 2 GB)
_OLHOS = {'baixou': 0, 'aberto': False}      # quantas vezes tentou baixar o programa deles · o projeto já está aberto


# ── QUEM ESTÁ DE PÉ ──────────────────────────────────────────────────────────────────────────────

def o_pc(robo='argus'):
    """◇ COMO ESTÁ O PC? É ele mesmo que se marca, e a marca cai na hora em que ele cai → 'presente' · 'fora' (vivo, e o dono o tirou da conversa: a marca diz quando foi visto) · 'caiu' ·
    None: não deu para ler"""
    try: p = cracha.ao_vivo('presenca/%s/pc' % robo, robo=robo)
    except Exception: return None
    return None if p is None else 'presente' if p.get('on') else 'fora' if p.get('visto') else 'caiu'


def estou_aqui(robo, sim=True):
    """a marca dela. Se ela cai, ninguém a marca ausente (isso só a escuta ao vivo tem): por isso ela a renova enquanto vive, e quem lê olha a hora"""
    cracha.ao_vivo('presenca/%s/nuvem' % robo, {'on': sim, 'desde': int(casa.NASCEU * 1000), 'visto': {'.sv': 'timestamp'}}, robo)


# ── ELA ATENDE ─────────────────────────────────────────────────────────────────────────────────

def atende(robo, log=print, dorme=time.sleep):
    """A MÁQUINA LIGOU: atende até o PC voltar, ou até ficar três minutos calada. Uma falha da rede não a derruba; e ela nunca sai com um olho no meio do trabalho, nem calada com alguém à espera"""
    if robo not in casa.ROBOS: log('robô desconhecido: %s' % robo); return 2
    CX = casa.caixa(); os.makedirs(CX, exist_ok=True); nasceu, acabou, trava = time.time(), threading.Event(), threading.Lock()
    ela = {'de_pe': True, 'falou': nasceu, 'andou': nasceu, 'deu': True}

    def marca(de_pe=None):
        """de_pe = ela chega, ou sai; sem dizer, só renova"""
        with trava:
            if de_pe is None and not ela['de_pe']: return
            if de_pe is not None: ela['de_pe'] = de_pe
            saude.parte('a marca desta máquina', lambda: estou_aqui(robo, ela['de_pe']), log)

    def renova():
        while not acabou.wait(MARCA):
            if time.time() - ela['andou'] < PRESA: marca()

    def uma_volta():
        atendeu = []; ela['deu'] = saude.parte('a volta', lambda: atendeu.append(volta(CX, robo, nasceu, log)), log); ela['andou'] = time.time()
        if any(atendeu): ela['falou'] = time.time()
        return any(atendeu)

    erros = threading.Thread(target=le_os_erros, args=(robo, log), daemon=True)
    try:
        marca(True); threading.Thread(target=renova, daemon=True).start(); caminho.nasce(CX, robo, log); erros.start()      # (os erros do app, ao lado: quem falou vem primeiro)
        while True:
            if o_pc(robo) == 'presente' and not alguem_trabalha(CX): log('o PC voltou: é dele de novo'); break
            if uma_volta(): continue
            if time.time() - ela['falou'] > CALADA and not alguem_trabalha(CX):
                marca(False)                                                   # diz que sai ANTES de olhar a última vez: a fala que nascer daqui em diante liga outra, e a que já nasceu é vista
                if not uma_volta(): break
                marca(True)
            dorme(3)
        if not ela['deu'] and o_pc(robo) != 'presente': saude.parte('quem ainda espera', lambda: ninguem_fica_a_espera(CX, robo, log), log)
    finally:
        acabou.set(); marca(False); seg = time.time() - nasceu
        saude.parte('a conta desta máquina', lambda: [cotas.gastou(c, seg * q) for c, q in (('cloudrun_vcpu_s', CPU), ('cloudrun_gib_s', GIB))], log)
        if erros.is_alive(): erros.join(120)
        le_os_erros(robo, log)            # (os que chegaram com ela de pé não a acordam)
    return 0


def volta(CX, robo, nasceu, log=print):
    """UMA VOLTA: os olhos que o Argus chamou, quem espera por eles, o que a rede deixou no meio, e as conversas. Quem pega o pedido primeiro, o PC ou a nuvem, responde: nunca os
    dois. → True: atendeu alguma"""
    atendeu = []
    def responde(doc):
        atendeu.append(doc['_id']); log('a nuvem atende: a conversa %s' % doc['_id'])
        try: caminho.atende(caminho.Mensagem(CX, doc, log))
        except Exception as e: pedido_do_app.falhou(CX, doc, e, log); raise
    if alguem_trabalha(CX) or pedido_a_cabeca.da_caixa_do_pc(): os_olhos(log); conversas_em_espera.olha(CX, responde, log)
    for doc, _ in pedido_do_app.no_meio(CX, log): pedido_do_app.anota(CX, doc, 1); responde(doc)
    for doc in quem_espera(CX, robo, nasceu):
        if pedido_do_app.pega(CX, doc): responde(doc)
    return bool(atendeu)


def quem_espera(CX, robo, nasceu):
    """as conversas que ninguém pegou e, se o PC caiu, as que ele tinha pegado e não respondeu: as que ele recebeu há pouco, antes de esta máquina nascer. A ELIA ESPERA O PC: a fala para ela fica
    guardada, e a ponte a atende quando ele ligar"""
    L = pedido_do_app.novos(robo, ('conversa',))
    if o_pc(robo) == 'caiu':
        minhas = {c['doc'].get('_id') for c in conversas_em_espera.lista(CX)} | set(pedido_do_app.por_entregar(CX))
        L += [d for d in pedido_do_app.busca(robo, estado='recebido') if d.get('acao') == 'conversa' and d['_id'] not in minhas and nasceu - RECENTE < (d.get('respondido') or 0) < nasceu]
    return [d for d in L if (d.get('dados') or {}).get('com') not in casa.SO_DO_DONO]


def ninguem_fica_a_espera(CX, robo, log=print):
    """ela ligou e não conseguiu atender: quem ainda espera fica sabendo, em vez de olhar o balão parado"""
    for doc in quem_espera(CX, robo, time.time()): pedido_do_app.falhou(CX, doc, 'o PC está desligado, e a máquina da nuvem ligou mas não conseguiu atender', log)


def alguem_trabalha(CX):
    """há um olho no meio do trabalho, ou uma conversa à espera dele?"""
    return bool(vagas.RODANDO or conversas_em_espera.lista(CX))


def os_olhos(log=print):
    """OS OLHOS TRABALHAM LÁ TAMBÉM, baixados na hora: a máquina nasce só com a Stella, para ligar depressa; o primeiro olho baixa o programa e abre o
    projeto, e só então a cabeça pega o pedido. Não deu três vezes: ela o pega assim mesmo, e é ela quem diz ao dono que não pôde"""
    if _OLHOS['baixou'] < 3 and not _prontos(log): _OLHOS['baixou'] += 1; return
    caminho_da_cabeca.olha(casa.raiz(), avisa=log, so_deste_pc=True)


def _prontos(log):
    """o programa deles, e o projeto inteiro → True: já dá para trabalhar"""
    roda = lambda *a, **k: subprocess.run(*a, capture_output=True, text=True, timeout=600, **k)
    try:
        if not (shutil.which('claude') or os.access(CLAUDE, os.X_OK)):
            log('os olhos: baixando o programa (é o primeiro desta vez)'); r = roda('curl -fsSL https://claude.ai/install.sh | bash', shell=True)
            if not os.access(CLAUDE, os.X_OK): log('os olhos: não baixei o programa (%s)' % (r.stderr or r.stdout).strip()[-200:]); return False
        if not _OLHOS['aberto']:
            r = roda(['git', '-C', casa.raiz(), 'sparse-checkout', 'set', '--no-cone', *O_PROJETO])
            if r.returncode: log('os olhos: não abri o projeto (%s)' % r.stderr.strip()[-200:]); return False
            _OLHOS['aberto'] = True; log('os olhos: o projeto está aberto')
        return True
    except subprocess.TimeoutExpired: log('os olhos: demorou demais para baixar'); return False


def le_os_erros(robo, log=print):
    """O ARGUS LÊ OS ERROS que o app mandou, e entrega os casos na Central (robos/argus/fiscal/erros_do_app.py). Um erro novo também liga esta máquina (functions: stellaRelatorio)"""
    if robo != 'argus' or not cotas.livro(): return
    import erros_do_app; saude.parte('os erros do app', lambda: erros_do_app.ronda(cotas.livro(), log=log), log)
