# ONDE O ROBÔ TRABALHA — o MOLDE DA STELLA (dono 06/12 11:28: "isso é a Stella, não o Argus"; caderno, princípio 6: "PC potenciador,
# nuvem reserva"). A CONVERSA de um robô é atendida no PC quando o PC dele está presente; com o PC fora, a NUVEM liga a máquina stella-mesa
# com o nome do robô e o mesmo atendimento roda de lá (no_escritorio); o PC voltou → a ponte dele atende de novo.
#   · presença ao vivo: presenca/<robô>/pc = {on, desde} (B2 da COFRE; o PC grava com "ao desconectar")
#   · crachá na nuvem: a máquina roda com a conta stella-nuvem e o Google prova quem ela é → stellaPasse {robo} (sem chave guardada)
#   · as cotas: o caderno único (base/cotas.py) com o crachá do robô; o escritório soma o que a máquina gastou ao terminar
# O CORPO do Argus no app do dono (o vigia: mãos e olhos pela sala) vai junto com ele (dono 21/12 17:19–17:20: "quando o robô liga, ele liga o
# vigia junto? Já que é parte dele" · "Me refiro a nuvem"): o escritório da nuvem, ao acordar, liga o vigia na sala do dono (sala_do_dono) e
# os dois dormem juntos — o corpo não deixa a máquina ligada nem um minuto a mais. Uma sala nova aberta com ele acordado: o sala_entra chega
# à volta do escritório (escritorio_volta) e o corpo vai para ela, como no PC (ponte_stella.atende).
import os, sys, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import casa
ROBOS = casa.ROBOS   # os seis da S.T.E.L.L.A — UMA lista só (dono 07/12 05:07: "uma só Stella… somente 1 robô de cada")
CPU, GIB = 1, 2   # o tamanho da máquina stella-mesa (sobe_mesa.sh): a cota soma o que ela usa
RTDB = os.environ.get('STELLA_RTDB', os.environ.get('ARGUS_RTDB', ''))   # https://lafouch-teste-default-rtdb.firebaseio.com (B2); vazio = sem troca
# quem entra por aqui É o corpo da nuvem, e diz isso a todos num lugar só: o cérebro (base/guarda.py) reconhece o trabalho de
# verdade e o crachá da máquina por STELLA_TRABALHO — o trabalho da nuvem só recebia STELLA_RTDB, e sem ela a memória ficava só na
# cópia da máquina (não ia à nuvem) (lido 09/12)
# A MARCA é posta por quem NASCE na nuvem (nuvem/mesa.py), nunca ao importar este arquivo: com o setdefault aqui, o PC que importa lugar
# passava a se achar a nuvem (mesa 11/12 22:29: "Estou na nuvem", com o PC ligado)
TRAB = os.environ.get('STELLA_TRABALHO') or '/tmp/stella-mesa'
_PASSE = {}
METADATA_ID = 'http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience=%s&format=full'


def passe(robo, projeto=None):
    """o crachá do robô NA NUVEM, sem chave: a conta do corpo (casa.conta('nuvem'), que mora na casa) pede a prova ao Google
    (metadata, format=full traz o e-mail) → stellaPasse {robo} do `projeto` (o escritório, se não disser; o cérebro: casa.CASA_NUVEM)
    → login → idToken. Vale ~1 h por robô e projeto; renova sozinho."""
    import urllib.request
    projeto = projeto or casa.ESCRITORIO; k = (robo, projeto); PASSE = casa.porta_passe(projeto)
    t = _PASSE.get(k)
    if t and t['ate'] > time.time() + 120: return t['id']
    # a prova de quem pede: a que já veio pronta (STELLA_PROVA: o Argus na nuvem no GitHub, 12/12 — lá não há o metadata do Google) ou a
    # do Google do corpo (o endereço é service-accounts/default/identity; 08/12: era service-account/identity, que dá 404)
    prova = os.environ.get('STELLA_PROVA') or urllib.request.urlopen(urllib.request.Request(METADATA_ID % PASSE,
                               headers={'Metadata-Flavor': 'Google'}), timeout=10).read().decode()
    pede = lambda u, c: json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(c).encode(), headers={'Content-Type': 'application/json'}), timeout=20))
    p = pede(PASSE, {'robo': robo, 'token': prova})
    s = pede('https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=' + casa.CHAVE_PUBLICA[projeto], {'token': p['token'], 'returnSecureToken': True})
    _PASSE[k] = {'id': s['idToken'], 'ate': time.time() + 3300}; return s['idToken']


def rtdb(robo, caminho, valor=None):
    """lê (valor None) ou grava no Realtime Database com o crachá do robô. Falhou = None (nunca derruba a mesa)."""
    import urllib.request
    if not RTDB: return None
    try:
        u = '%s/%s.json?auth=%s' % (RTDB.rstrip('/'), caminho, passe(robo))
        r = urllib.request.Request(u, data=None if valor is None else json.dumps(valor).encode(), method='GET' if valor is None else 'PUT', headers={'Content-Type': 'application/json'})
        return json.load(urllib.request.urlopen(r, timeout=10))
    except Exception: return None


ESPERA_ESCRITORIO = 180   # o escritório pela nuvem: 3 min sem conversa nova e o trabalho sai (a função da nuvem liga outro na próxima)

# OS OLHOS NA MESMA MÁQUINA (dono 12/12 15:28: "É UM ÚNICO argus… no pc mais fortes ou na nuvem"; juntar a casa nuvem, parte 1): o Argus da
# nuvem chama o olho AQUI, como o do PC — o mesmo trabalho.py (o pedido local, a pasta do olho, a escada, a conferência). No PC quem dá a
# volta dos olhos é o plantão; aqui, o próprio corpo, quando há olho para começar ou para fechar (por motivo, nunca por relógio).
# O projeto: o corpo nasce só com a Stella (nuvem/mesa.py PARTE, ~4 s); o 1º olho abre o recorte para o projeto inteiro MENOS o que não
# cabe na máquina (as pastas velhas e as fotos/vídeos: ~2 GB de 2,3 GB) — ~80 MB; a pasta de cada olho (git worktree) herda o recorte.
OLHO_PARTE = ('/*', '!/work/obsoletos/', '!/work/ideias/', '!/work/s[0-9]*/', '!*.jpg', '!*.jpeg', '!*.png', '!*.webp', '!*.gif', '!*.mp4',
              '!*.wav', '!*.mp3', '!*.ogg', '!*.apk', '!*.zip')
_ABERTO = []
CLAUDE = os.path.expanduser('~/.local/bin/claude')   # onde o instalador oficial põe o programa dos olhos (trabalho.comeca procura aqui)


def volta(log=print):
    """a volta dos olhos no corpo da nuvem: o programa dos olhos (uma vez por acordada), o projeto aberto (uma vez) e começa/fecha os
    olhos dos pedidos locais. Nunca levanta erro."""
    import subprocess, shutil, trabalho as T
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
    return T.olha(raiz, avisa=log, so_locais=True)


def trabalhando(CX):
    """há olho rodando ou conversa esperando a resposta de um olho? (o corpo da nuvem não sai no meio — motivo, não relógio)"""
    import trabalho as T, ponte_stella as P
    f = os.path.join(CX, P.PENDENTES)
    try: pend = bool(json.load(open(f, encoding='utf-8'))) if os.path.exists(f) else False
    except ValueError: pend = False
    return bool(T._RODANDO) or pend


def escritorio_volta(robo, log=print):
    """UMA volta do escritório na nuvem: os olhos chamados (começar, fechar, entregar) e as conversas novas do chat. Devolve True se
    atendeu alguma conversa."""
    import ponte_stella as P, trabalho as T
    tok = passe(robo); veio = False
    if trabalhando(TRAB) or T.locais():   # os olhos que o Argus chamou: começar, fechar e entregar a resposta
        volta(log); P.anda_pendentes(TRAB, tok, log); P.fecha_pendentes(TRAB, tok, log)
    for doc in P.novos(robo, tok):
        if doc.get('acao') == 'sala_entra' and robo in casa.CORPOS and P.pega(doc, tok):   # o app abriu uma sala nova com o escritório acordado: o corpo vai para ela
            try:
                import vigia; res = P.atende(TRAB, doc, liga=lambda c, cx: vigia.liga(c, cx, log=log, tok=lambda r: passe(r)))
                P.responde(doc, 'feito', res, passe(robo)); log('o corpo de %s foi para a sala nova' % robo)
            except Exception as e: P.responde(doc, 'falhou', json.dumps({'erro': str(e)[:300]}, ensure_ascii=False), passe(robo)); log('o corpo não foi à sala nova: %s' % e)
            continue
        if doc.get('acao') not in P.ACOES_CONVERSA or not P.pega(doc, tok): continue
        veio = True; log('escritório (nuvem): conversa %s' % doc['_id'])
        try:
            res = P.conversa(TRAB, doc, robo, log=log, tok=tok)
            if res is not None: P.responde(doc, 'feito', res, passe(robo))   # None = virou pedido ao olho: a resposta vai pelas pendentes
        except Exception as e: P.responde(doc, 'falhou', json.dumps({'erro': str(e)[:300]}, ensure_ascii=False), passe(robo)); log('escritório falhou: %s' % e)
    return veio


def sala_do_dono(robo, tok):
    """a sala que o app do dono abriu por último (o código do último pedido sala_entra para o robô — o mesmo que a porta da mesa lê:
    functions/mesa.js) → o código, ou '' (nenhuma)."""
    import ponte_stella as P
    q = {'structuredQuery': {'from': [{'collectionId': 'stellaPedidos'}], 'where': {'compositeFilter': {'op': 'AND', 'filters': [
        {'fieldFilter': {'field': {'fieldPath': 'para'}, 'op': 'EQUAL', 'value': {'stringValue': robo}}},
        {'fieldFilter': {'field': {'fieldPath': 'acao'}, 'op': 'EQUAL', 'value': {'stringValue': 'sala_entra'}}}]}}}}
    L = [{k: P._v(x) for k, x in d['document'].get('fields', {}).items()} for d in P._http('POST', P.FS + ':runQuery', q, tok) if 'document' in d]
    L = [f for f in L if str((f.get('dados') or {}).get('codigo', '')).isdigit()]
    return str(max(L, key=lambda f: str(f.get('quando') or ''))['dados']['codigo']) if L else ''


def no_escritorio(robo, log=print, dorme=time.sleep, cada=3):
    """UM ARGUS SÓ (dono 07/12 05:04–05:07): com o PC desligado, a conversa do escritório (pedido 'conversa', lugar sala|mesa) é
    atendida AQUI pelo MESMO atendimento do PC (ponte_stella.conversa → vigia.atende: as lições, os casos, a memória única).
    O PC voltou → sai (a ponte dele atende). Quem PEGA o pedido primeiro (ponte_stella.pega, de uma vez) responde: nunca os dois."""
    if robo not in ROBOS: log('robô desconhecido: %s' % robo); return 2
    here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, '..', 'cerebro'))
    import cotas
    if RTDB and cotas._CADERNO[0] is None: cotas.usar(cotas.CadernoNuvem(lambda projeto: passe(robo, projeto)))   # o caderno único das cotas
    os.makedirs(TRAB, exist_ok=True); t0 = ultimo = time.time()
    try: import vigia; vigia._memoria(TRAB).fuso()   # nasce falando na HORA DO DONO: o último fuso do celular dele (12/12, casa.fuso)
    except Exception as e: log('fuso: não li o último (%s) — sigo no relógio da máquina' % e)
    def erros():   # O GRAVADOR (parte 3, ligada 12/12): o Argus lê os erros que o app mandou e entrega os casos na Central (motor/casos.py)
        if robo != 'argus' or cotas._CADERNO[0] is None: return
        try: sys.path.insert(0, casa.robo('argus', 'motor')); import casos; casos.ronda(cotas._CADERNO[0], log=log)
        except Exception as e: log('gravador (os casos, segue): %s' % str(e)[:200])
    erros()   # ao acordar (um relatório novo acorda o escritório: functions/index.js stellaRelatorio)
    if robo in casa.CORPOS:   # O CORPO JUNTO: o vigia na sala do dono, enquanto o escritório está acordado (sai com a máquina)
        try:
            cod = sala_do_dono(robo, passe(robo))
            if cod: import vigia; vigia.liga(cod, TRAB, log=log, tok=lambda r: passe(r)); log('o corpo de %s foi junto: a sala %s' % (robo, cod))
            else: log('o corpo de %s: o app ainda não abriu sala nenhuma' % robo)
        except BaseException as e: log('o corpo não veio (segue só a conversa): %s' % str(e)[:200])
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
