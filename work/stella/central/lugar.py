# ONDE O ROBÔ TRABALHA — o MOLDE DA STELLA (dono 06/12 11:28: "isso é a Stella, não o Argus"; caderno, princípio 6: "PC potenciador,
# nuvem reserva"). A CONVERSA de um robô é atendida no PC quando o PC dele está presente; com o PC fora, a NUVEM liga a máquina stella-mesa
# com o nome do robô e o mesmo atendimento roda de lá (no_escritorio); o PC voltou → a ponte dele atende de novo.
#   · presença ao vivo: presenca/<robô>/pc = {on, desde} (B2 do Argus; o PC grava com "ao desconectar")
#   · as cotas: o caderno único (base/cotas.py) com o crachá do robô (base/cracha.py); o escritório soma o que a máquina gastou ao terminar
# O CORPO do Argus no app do dono (o vigia: mãos e olhos pela sala) é do PC: ele acorda POR LÓGICA pela escuta ao vivo (presenca.mjs), que
# só o PC tem (dono 21/12 18:08–18:10: "as ordens disparadas POR LÓGICA não por TEMPO"). Na nuvem, sem a escuta, esperar o celular seria relógio.
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import casa, cracha
ROBOS = casa.ROBOS   # os seis da S.T.E.L.L.A — UMA lista só (dono 07/12 05:07: "uma só Stella… somente 1 robô de cada")
CPU, GIB = 1, 2   # o tamanho da máquina stella-mesa (sobe_mesa.sh): a cota soma o que ela usa
RTDB = os.environ.get('STELLA_RTDB', os.environ.get('ARGUS_RTDB', ''))   # https://lafouch-teste-default-rtdb.firebaseio.com (B2); vazio = sem troca
# quem entra por aqui É o corpo da nuvem, e diz isso a todos num lugar só: o cérebro (base/guarda.py) reconhece o trabalho de
# verdade e o crachá da máquina por STELLA_TRABALHO — o trabalho da nuvem só recebia STELLA_RTDB, e sem ela a memória ficava só na
# cópia da máquina (não ia à nuvem) (lido 09/12)
# A MARCA é posta por quem NASCE na nuvem (nuvem/mesa.py), nunca ao importar este arquivo: com o setdefault aqui, o PC que importa lugar
# passava a se achar a nuvem (mesa 11/12 22:29: "Estou na nuvem", com o PC ligado)
TRAB = os.environ.get('STELLA_TRABALHO') or '/tmp/stella-mesa'


def rtdb(robo, caminho, valor=None):
    """lê (valor None) ou grava no Realtime Database com o crachá do robô. Falhou = None (nunca derruba a mesa)."""
    if not RTDB: return None
    try: return cracha.chama('GET' if valor is None else 'PUT', '%s/%s.json?auth=%s' % (RTDB.rstrip('/'), caminho, cracha.de(robo)), valor, prazo=10)
    except Exception: return None


ESPERA_ESCRITORIO = 180   # o escritório pela nuvem: 3 min sem conversa nova e o trabalho sai (a função da nuvem liga outro na próxima)

# OS OLHOS NA MESMA MÁQUINA (dono 12/12 15:28: "É UM ÚNICO argus… no pc mais fortes ou na nuvem"; juntar a casa nuvem, parte 1): o Argus da
# nuvem chama o olho AQUI, como o do PC — o mesmo caminho_da_cabeca (o pedido local, a pasta do olho, a escada, a conferência). No PC quem dá a
# volta dos olhos é o plantão; aqui, o próprio corpo, quando há olho para começar ou para fechar (por motivo, nunca por relógio).
# O projeto: o corpo nasce só com a Stella (nuvem/mesa.py PARTE, ~4 s); o 1º olho abre o recorte para o projeto inteiro MENOS o que não
# cabe na máquina (as pastas velhas e as fotos/vídeos: ~2 GB de 2,3 GB) — ~80 MB; a pasta de cada olho (git worktree) herda o recorte.
OLHO_PARTE = ('/*', '!/work/obsoletos/', '!/work/ideias/', '!/work/s[0-9]*/', '!*.jpg', '!*.jpeg', '!*.png', '!*.webp', '!*.gif', '!*.mp4',
              '!*.wav', '!*.mp3', '!*.ogg', '!*.apk', '!*.zip')
_ABERTO = []
CLAUDE = os.path.expanduser('~/.local/bin/claude')   # onde o instalador oficial põe o programa dos olhos (caminho_da_cabeca.comeca procura aqui)


def volta(log=print):
    """a volta dos olhos no corpo da nuvem: o programa dos olhos (uma vez por acordada), o projeto aberto (uma vez) e começa/fecha os
    olhos dos pedidos locais. Nunca levanta erro."""
    import subprocess, shutil, caminho_da_cabeca
    raiz = casa.raiz()
    if not (shutil.which('claude') or os.access(CLAUDE, os.X_OK)):   # a imagem é leve (acorda rápido): o 1º olho da acordada baixa o programa
        log('olhos: baixando o programa dos olhos (o 1º olho desta acordada)')
        r = subprocess.run('curl -fsSL https://claude.ai/install.sh | bash', shell=True, capture_output=True, text=True, timeout=600)
        if not os.access(CLAUDE, os.X_OK): log('olhos: não baixei o programa (%s)' % (r.stderr or r.stdout).strip()[-200:]); return []
    if not _ABERTO:
        r = subprocess.run(['git', '-C', raiz, 'sparse-checkout', 'set', '--no-cone'] + list(OLHO_PARTE), capture_output=True, text=True, timeout=600)
        if r.returncode: log('olhos: não abri o projeto (%s)' % r.stderr.strip()[-200:]); return []
        _ABERTO.append(raiz); log('olhos: o projeto aberto para os olhos (sem as pastas velhas nem as fotos)')
    os.environ['STELLA_ONDE'] = 'nuvem'   # o resultado diz onde o olho trabalhou
    return caminho_da_cabeca.olha(raiz, avisa=log, so_deste_pc=True)


def trabalhando(CX):
    """há olho rodando ou conversa esperando a resposta de um olho? (o corpo da nuvem não sai no meio — motivo, não relógio)"""
    import vagas, conversas_em_espera
    return bool(vagas.RODANDO or conversas_em_espera.lista(CX))


def escritorio_volta(robo, log=print):
    """UMA volta do escritório na nuvem: os olhos chamados (começar, fechar, entregar) e as conversas novas do chat. Devolve True se
    atendeu alguma conversa."""
    import caminho_da_mensagem as caminho, conversas_em_espera, pedido_a_cabeca, pedido_do_app
    veio = False; atende = lambda doc: caminho.atende(caminho.Mensagem(TRAB, doc, log))
    if trabalhando(TRAB) or pedido_a_cabeca.da_caixa_do_pc():   # os olhos que o Argus chamou: começar, fechar e entregar a resposta
        volta(log); conversas_em_espera.olha(TRAB, atende, log)
    for doc in pedido_do_app.novos(robo, ('conversa',)):
        if (doc.get('dados') or {}).get('com') in casa.SO_DO_DONO: continue   # A ELIA ESPERA O PC (o plano dela, 25/12): o Intelecto e a cabeça dela são os de lá, e aqui a cabeça é paga. O pedido fica 'novo': a ponte o atende quando o PC ligar
        if not pedido_do_app.pega(doc): continue
        veio = True; log('escritório (nuvem): conversa %s' % doc['_id']); atende(doc)
    return veio


def no_escritorio(robo, log=print, dorme=time.sleep, cada=3):
    """UM ARGUS SÓ (dono 07/12 05:04–05:07): com o PC desligado, a conversa do escritório (pedido 'conversa', lugar sala|mesa) é
    atendida AQUI pelo MESMO caminho do PC (caminho_da_mensagem → caminho_da_fala: as lições, os casos, a memória única).
    O PC voltou → sai (a ponte dele atende). Quem PEGA o pedido primeiro (pedido_do_app.pega) responde: nunca os dois."""
    if robo not in ROBOS: log('robô desconhecido: %s' % robo); return 2
    here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, '..', 'cerebro'))
    import cotas
    if RTDB and cotas._CADERNO[0] is None: cotas.usar(cotas.CadernoNuvem(lambda projeto: cracha.de(robo, projeto)))   # o caderno único das cotas
    os.makedirs(TRAB, exist_ok=True); t0 = ultimo = time.time()
    try: import aprende, conversa; aprende.na_caixa(TRAB); conversa.fuso()   # nasce falando na HORA DO DONO: o último fuso do celular dele (12/12, casa.fuso)
    except Exception as e: log('fuso: não li o último (%s) — sigo no relógio da máquina' % e)
    def erros():   # O GRAVADOR (parte 3, ligada 12/12): o Argus lê os erros que o app mandou e entrega os casos na Central (motor/casos.py)
        if robo != 'argus' or cotas._CADERNO[0] is None: return
        try: import casos; casos.ronda(cotas._CADERNO[0], log=log)
        except Exception as e: log('gravador (os casos, segue): %s' % str(e)[:200])
    erros()   # ao acordar (um relatório novo acorda o escritório: functions/index.js stellaRelatorio)
    try:
        while time.time() - ultimo < ESPERA_ESCRITORIO or trabalhando(TRAB):
            if (rtdb(robo, 'presenca/%s/pc' % robo) or {}).get('on') and not trabalhando(TRAB): log('o PC voltou: a ponte dele atende o escritório'); break
            if escritorio_volta(robo, log): ultimo = time.time()
            dorme(cada)
    finally:
        erros()   # e antes de dormir: o relatório que chegou enquanto ele estava acordado (a nuvem não acorda quem já está de pé)
        seg = time.time() - t0   # o que o escritório gastou da cota do mês
        cotas.gastou('cloudrun_vcpu_s', seg * CPU); cotas.gastou('cloudrun_gib_s', seg * GIB)
    return 0
