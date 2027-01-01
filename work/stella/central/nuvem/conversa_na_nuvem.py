"""A NUVEM ATENDE: o PC está desligado, e a conversa com o senhor continua.

    nasceu um pedido, o PC não diz "estou aqui", e cabe no grátis do mês (functions/stellamesa.js) → uma máquina liga, e nasce do main (mesa.py)
    → O MESMO ATENDIMENTO do PC (caminho_da_mensagem): as mesmas lições, a mesma memória, na hora do senhor. Quem pensa é a escada
    → a cada volta: ◇ o PC voltou? é dele de novo · três minutos calada? desliga, e soma o que gastou no livro das cotas

Ela é MAIS FRACA QUE O PC: não tem o Intelecto, que mora na placa dele; e é SEM CORPO: a escuta ao vivo, que acorda o corpo no app do dono, é só do PC
(presenca.mjs). É a primeira metade da página "A NUVEM" do circuito; a outra, o trabalho do Claudinho, é trabalho_na_nuvem."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, shutil, subprocess, time
import caminho_da_cabeca, caminho_da_mensagem as caminho, conversas_em_espera, cotas, cracha, pedido_a_cabeca, pedido_do_app, vagas

CALADA = 180                     # segundos sem conversa nova: ela desliga (a próxima liga outra)
CPU, GIB = 1, 2                  # o tamanho da máquina (sobe.sh): a cota soma o que ela usa
PRESENCA = os.environ.get('STELLA_RTDB') or os.environ.get('ARGUS_RTDB') or ''   # onde mora a presença ao vivo (vazio = sem ela)
CLAUDE = os.path.expanduser('~/.local/bin/claude')                               # onde o instalador oficial põe o programa dos olhos
O_PROJETO = ('/*', '!/work/obsoletos/', '!/work/ideias/', '!/work/s[0-9]*/',     # o que os olhos abrem do projeto: tudo, menos as pastas velhas, as fotos e os
             *('!*.' + x for x in 'jpg jpeg png webp gif mp4 wav mp3 ogg apk zip'.split()))   # filmes, que não cabem na máquina (uns 2 GB)
_ABERTO = []


def o_pc_esta(robo='argus'):
    """◇ O PC ESTÁ PRESENTE? É ele mesmo que se marca, e a marca cai na hora em que ele cai. → sim, não, ou None: não deu para ler"""
    if not PRESENCA: return None
    try: p = cracha.chama('GET', '%s/presenca/%s/pc.json?auth=%s' % (PRESENCA.rstrip('/'), robo, cracha.de(robo)), prazo=10)
    except Exception: return None
    return None if p is None else bool(p.get('on'))


def atende(robo, log=print, dorme=time.sleep):
    """A MÁQUINA LIGOU: atende até o PC voltar, ou até ficar três minutos calada; nunca sai com um olho no meio do trabalho"""
    if robo not in casa.ROBOS: log('robô desconhecido: %s' % robo); return 2
    CX = casa.caixa(); os.makedirs(CX, exist_ok=True); nasceu = ultima = time.time()
    caminho.nasce(CX, robo, log); le_os_erros(robo, log)
    try:
        while time.time() - ultima < CALADA or alguem_trabalha(CX):
            if o_pc_esta(robo) and not alguem_trabalha(CX): log('o PC voltou: é dele de novo'); break
            if volta(CX, robo, log): ultima = time.time()
            dorme(3)
    finally:
        le_os_erros(robo, log)            # (os que chegaram com ela de pé não a acordam)
        seg = time.time() - nasceu; cotas.gastou('cloudrun_vcpu_s', seg * CPU); cotas.gastou('cloudrun_gib_s', seg * GIB)
    return 0


def volta(CX, robo, log=print):
    """UMA VOLTA: os olhos que o Argus chamou, quem espera por eles, e as conversas novas. Quem pega o pedido primeiro, o PC ou a nuvem, responde: nunca os
    dois. → True: atendeu alguma"""
    responde = lambda doc: caminho.atende(caminho.Mensagem(CX, doc, log)); atendeu = False
    if alguem_trabalha(CX) or pedido_a_cabeca.da_caixa_do_pc(): os_olhos(log); conversas_em_espera.olha(CX, responde, log)
    for doc in pedido_do_app.novos(robo, ('conversa',)):
        if (doc.get('dados') or {}).get('com') in casa.SO_DO_DONO: continue      # A ELIA ESPERA O PC: a fala para ela fica guardada, e a ponte a atende quando ele ligar
        if not pedido_do_app.pega(doc): continue
        atendeu = True; log('a nuvem atende: a conversa %s' % doc['_id']); responde(doc)
    return atendeu


def alguem_trabalha(CX):
    """há um olho no meio do trabalho, ou uma conversa à espera dele?"""
    return bool(vagas.RODANDO or conversas_em_espera.lista(CX))


def os_olhos(log=print):
    """OS OLHOS TRABALHAM LÁ TAMBÉM, baixados na hora: a máquina nasce só com a Stella, para ligar depressa; o primeiro olho baixa o programa e abre o
    projeto. Daí em diante é a mesma cabeça do PC"""
    if not (shutil.which('claude') or os.access(CLAUDE, os.X_OK)):
        log('os olhos: baixando o programa (é o primeiro desta vez)'); r = subprocess.run('curl -fsSL https://claude.ai/install.sh | bash', shell=True, capture_output=True, text=True, timeout=600)
        if not os.access(CLAUDE, os.X_OK): log('os olhos: não baixei o programa (%s)' % (r.stderr or r.stdout).strip()[-200:]); return
    if not _ABERTO:
        r = subprocess.run(['git', '-C', casa.raiz(), 'sparse-checkout', 'set', '--no-cone', *O_PROJETO], capture_output=True, text=True, timeout=600)
        if r.returncode: log('os olhos: não abri o projeto (%s)' % r.stderr.strip()[-200:]); return
        _ABERTO.append(True); log('os olhos: o projeto está aberto')
    caminho_da_cabeca.olha(casa.raiz(), avisa=log, so_deste_pc=True)


def le_os_erros(robo, log=print):
    """O ARGUS LÊ OS ERROS que o app mandou, e entrega os casos na Central (motor/casos.py). Um erro novo também liga esta máquina (functions: stellaRelatorio)"""
    if robo != 'argus' or cotas._CADERNO[0] is None: return
    try: import casos; casos.ronda(cotas._CADERNO[0], log=log)
    except Exception as e: log('os erros do app (segue): %s' % str(e)[:200])
