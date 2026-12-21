# PONTE DA STELLA (Fila 124, dono 04/12 00:24–00:39; Central fatia 2, 05/12): conta à Central o estado do PC (stellaMaquinas/pc) e
# atende os pedidos da MÁQUINA (pausar, retomar, religar — o mesmo que o menu do escudinho) e a CONVERSA. Esta ponte, dentro do plantão
# do PC, pega os pedidos do robô com o CRACHÁ do PC (stellaPasse onde:pc — contrato da COFRE 04/12 00:35, sem chave guardada: a prova de
# quem é vem do login do dono no gcloud do Windows) e responde no pedido (estado feito|falhou + resposta JSON ≤ 2000); a VOZ de cada
# resposta sai do estúdio (o banco de falas, stellaVozes/{robo}/…mp3). (Até 13/12 o celular também pedia vozes — voz_gera/voz_ensina, o
# caminho do VOZ.bat com o Qwen e a voz antiga — saiu, dono 13/12 22:15: "pode deletar"; está em work/obsoletos/voz-antiga-13-12.)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, json, time, glob, shutil, hashlib, subprocess, threading, urllib.request, urllib.error, urllib.parse
PROJ = casa.ESCRITORIO   # a conversa com o app (pedidos, máquinas, vozes); o cérebro mora na casa (casa.CASA_NUVEM)
FS = casa.firestore(PROJ)
BALDE = PROJ + '.firebasestorage.app'
ROBOS_DA_PONTE = ('argus',)   # os robôs que a ponte atende (13/12: saiu o caminho de voz antigo — voz_gera/voz_ensina, o Qwen da voz de 03/12; a voz é o estúdio)
_TOK = {}
def _http(metodo, url, corpo=None, tok=None, cab=None, cru=None):
    h = {'Content-Type': 'application/json'}; h.update(cab or {})
    if tok: h['Authorization'] = 'Bearer ' + tok
    dados = cru if cru is not None else (json.dumps(corpo).encode() if corpo is not None else None)
    r = urllib.request.Request(url, data=dados, headers=h, method=metodo)
    with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b'{}')


def cracha(robo, projeto=None):
    """o crachá do robô NO PC para falar com `projeto` (o escritório, se não disser; o cérebro: casa.CASA_NUVEM). A conta do PC mora
    na casa da Stella (casa.conta('pc')); cada projeto tem a sua porta stellaPasse e devolve o crachá que vale nele."""
    projeto = projeto or PROJ; k = (robo, projeto)
    t = _TOK.get(k)
    if t and t['ate'] > time.time() + 120: return t['id']
    sa = casa.conta('pc'); aud = casa.porta_passe(projeto)
    # o cmd.exe do Windows escreve na página de código dele (não UTF-8) e reclama da pasta do Ubuntu (UNC): roda a partir do C:
    # e lê os bytes sem quebrar; a prova é a linha que começa com eyJ (o próprio token)
    import re
    r = subprocess.run(['cmd.exe', '/c', 'gcloud', 'auth', 'print-identity-token', '--impersonate-service-account=' + sa, '--audiences=' + aud, '--include-email'],
                       capture_output=True, timeout=120, cwd='C:\\' if os.name == 'nt' else '/mnt/c')   # o C: de quem chama: o plantão mora no Ubuntu; a escola (a aula, o LoRA) roda no python do Windows
    m = re.search(rb'eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+', r.stdout)
    if not m: raise RuntimeError('o gcloud do Windows não deu a prova: ' + (r.stderr or r.stdout).decode('cp850', 'replace').strip()[-200:])
    prova = m.group(0).decode()
    p = _http('POST', aud, {'robo': robo, 'token': prova})
    s = _http('POST', 'https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=' + casa.CHAVE_PUBLICA[projeto], {'token': p['token'], 'returnSecureToken': True})
    _TOK[k] = {'id': s['idToken'], 'ate': time.time() + 3300, 'passe': p['token']}   # o passe (custom token) vai também à presença ao vivo
    return s['idToken']


def passe(robo):
    """o crachá na forma que o SDK de tempo real aceita (custom token do stellaPasse); renova junto com o crachá"""
    cracha(robo); return _TOK[(robo, PROJ)]['passe']


def _v(x):   # valor do Firestore REST → python
    if 'stringValue' in x: return x['stringValue']
    if 'integerValue' in x: return int(x['integerValue'])
    if 'doubleValue' in x: return x['doubleValue']
    if 'booleanValue' in x: return x['booleanValue']
    if 'arrayValue' in x: return [_v(y) for y in x['arrayValue'].get('values', [])]
    if 'mapValue' in x: return {k: _v(y) for k, y in x['mapValue'].get('fields', {}).items()}
    if 'timestampValue' in x:   # → segundos (a hora em que a sala vence, por exemplo)
        import calendar; s = x['timestampValue']; return calendar.timegm(time.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')) + float('0' + s[19:].rstrip('Z')[:4] if s[19:20] == '.' else 0)
    return None


def novos(robo, tok):
    q = {'structuredQuery': {'from': [{'collectionId': 'stellaPedidos'}], 'where': {'compositeFilter': {'op': 'AND', 'filters': [
        {'fieldFilter': {'field': {'fieldPath': 'para'}, 'op': 'EQUAL', 'value': {'stringValue': robo}}},
        {'fieldFilter': {'field': {'fieldPath': 'estado'}, 'op': 'EQUAL', 'value': {'stringValue': 'novo'}}}]}}}}
    out = []
    for d in _http('POST', FS + ':runQuery', q, tok):
        if 'document' in d:
            doc = d['document']; f = {k: _v(x) for k, x in doc.get('fields', {}).items()}
            if f.get('acao') in ACOES_DA_PONTE: f['_nome'] = doc['name']; f['_id'] = doc['name'].rsplit('/', 1)[1]; f['_versao'] = doc.get('updateTime'); out.append(f)
    return out


_SINAL = globals().get('_SINAL') or {'erro': None}


def sinal(doc, tok, log=print):
    """O SINAL DO PEDIDO (dono 15/12 18:01: "Pq cada tanto tempo e não somente quando recebe a mensagem?" · 20/12: "é por tempo e não por
    lógica" — valia só para a conversa; agora para TODO pedido): toda vez que um pedido muda (pegou, o passo, escrevendo, respondeu), quem
    atende marca a hora em conversas/<robô> do canal ao vivo; o app do dono escuta esse número e SÓ ENTÃO lê o pedido (chat-unico.js) — sem
    relógio. Vai por fora (uma linha própria, 5 s de prazo): nunca atrasa nem derruba a resposta; cada erro aparece uma vez só no registro."""
    robo = doc.get('para') or ROBO_DA_MAQUINA   # (a conversa pendente guardada antes de 15/12 não levava o 'para': só o Argus conversa)
    def vai():
        try:
            u = '%s/conversas/%s.json?auth=%s' % (casa.canal_vivo(PROJ), robo, tok)
            urllib.request.urlopen(urllib.request.Request(u, data=b'{".sv":"timestamp"}', method='PUT', headers={'Content-Type': 'application/json'}), timeout=5).read()
            _SINAL['erro'] = None
        except Exception as e:
            m = '%s: %s' % (type(e).__name__, str(e)[:120])
            if m != _SINAL['erro']: _SINAL['erro'] = m; (_SINAL.get('log') or log)('o sinal do pedido não foi (o app só vê a resposta ao voltar à frente): ' + m)
    threading.Thread(target=vai, daemon=True).start()


def pega(doc, tok):
    """PEGA o pedido para si, de uma vez (um de cada, dono 07/12 05:07): marca 'recebido' só se ninguém mexeu nele desde a leitura
    (a versão lida em novos). O PC e a nuvem leem os mesmos pedidos; quem pega primeiro atende — o outro recebe False e passa."""
    w = {'update': {'name': doc['_nome'], 'fields': {'estado': {'stringValue': 'recebido'}}}, 'updateMask': {'fieldPaths': ['estado']},
         'updateTransforms': [{'fieldPath': 'respondido', 'setToServerValue': 'REQUEST_TIME'}]}
    if doc.get('_versao'): w['currentDocument'] = {'updateTime': doc['_versao']}
    try: _http('POST', FS.rsplit('/documents', 1)[0] + '/documents:commit', {'writes': [w]}, tok); sinal(doc, tok); return True
    except urllib.error.HTTPError as e:
        if e.code in (400, 409, 412): return False   # FAILED_PRECONDITION / ABORTED: outro corpo já pegou
        raise


def andamento(doc, texto, tok, campo='andamento'):
    """o passo em que o pedido está (dono 12/12 18:30: ver os olhos trabalhando) — só enquanto 'recebido' (a regra da nuvem); o app
    mostra no lugar do "pensando…". campo='escrevendo' = a resposta ENQUANTO o motor escreve (dono 14/12 13:22), até 2000 letras.
    campo='ja' = AS FALAS JÁ PRONTAS (21/12: a resposta como está, no formato da resposta do fim — o app mostra a de cada um quando chega).
    campo='quem' = QUEM RESPONDE, dito pela leitura (dono 21/12), os nomes separados por vírgula: o balão "pensando…" do app é deles."""
    w = {'update': {'name': doc['_nome'], 'fields': {campo: {'stringValue': str(texto)[:2000 if campo in ('escrevendo', 'ja') else 200]}}}, 'updateMask': {'fieldPaths': [campo]}}
    _http('POST', FS.rsplit('/documents', 1)[0] + '/documents:commit', {'writes': [w]}, tok)
    sinal(doc, tok)


def anda_pendentes(CX, tok, log=print):
    """o andamento das conversas que viraram pedido a uma sessão (a do Argus, um olho que ele chamou, ou as que o dono chamou pelo nome): o
    passo de cada uma (trabalho.passo), escrito só quando muda — é o que o app mostra no lugar do "pensando…"."""
    import trabalho
    f = os.path.join(CX, PENDENTES)
    if not os.path.exists(f): return
    L = json.load(open(f, encoding='utf-8')); mudou = False
    for c in L:
        if not c.get('trabalhos'): continue   # (a que espera um motor não tem sessão trabalhando)
        p = ' · '.join(trabalho.passo(t['id'], t['sessao']) for t in c['trabalhos'])
        if p and p != c.get('passo'):
            try: andamento(c['doc'], p, tok); c['passo'] = p; mudou = True
            except Exception as e: log('andamento (segue): %s' % str(e)[:160])
    if mudou: json.dump(L, open(f, 'w', encoding='utf-8'), ensure_ascii=False)


def responde(doc, estado, resposta, tok):
    w = {'update': {'name': doc['_nome'], 'fields': {'estado': {'stringValue': estado}, **({'resposta': {'stringValue': resposta[:2000]}} if resposta is not None else {})}},
         'updateMask': {'fieldPaths': ['estado'] + (['resposta'] if resposta is not None else [])},
         'updateTransforms': [{'fieldPath': 'respondido', 'setToServerValue': 'REQUEST_TIME'}]}
    _http('POST', FS.rsplit('/documents', 1)[0] + '/documents:commit', {'writes': [w]}, tok)
    sinal(doc, tok)


# A CENTRAL (fatia 2, work/esbocos/central-pc/FATIA2-MAQUINAS.md): o PC conta à Central o que faz, em stellaMaquinas/pc — no formato
# da regra da NUVEM (vivo = hora do servidor, por = o robô do crachá, fazendo, pausado, saude ≤ 8 chaves) e com o MESMO juízo do
# escudinho (saude.py, um lugar só). Escreve quando muda e a cada 2 min: um documento só, sempre substituído (nada cresce, cabe no grátis).
ROBO_DA_MAQUINA = 'argus'   # hoje quem conta pelo PC é o Argus (o crachá dele); cada robô ganha o fio quando for feito
CADA = 120   # o app diz "PC ligado" com o vivo de até 3 min (familias/voz.js): 2 min deixa folga (720 escritas/dia, grátis = 20 mil)


def _f(v):   # python → valor do Firestore REST
    if v is None: return {'nullValue': None}
    if isinstance(v, bool): return {'booleanValue': v}
    if isinstance(v, int): return {'integerValue': str(v)}
    if isinstance(v, float): return {'doubleValue': v}
    if isinstance(v, dict): return {'mapValue': {'fields': {k: _f(x) for k, x in v.items()}}}
    if isinstance(v, (list, tuple)): return {'arrayValue': {'values': [_f(x) for x in v]}}
    return {'stringValue': str(v)}


def maquina_campos(CX):
    """o documento da máquina (sem o vivo, que é a hora do servidor): o que o estado.json do plantão diz, julgado pelo saude.py."""
    import saude as S
    try: e = json.load(open(os.path.join(CX, 'estado.json'), encoding='utf-8-sig'))
    except Exception: e = {}
    s = S.saude(e); f = e.get('fazendo')
    try: import trabalho; olhos = trabalho.olhos_agora()   # os olhos trabalhando (as câmeras do app; o plantão e a ponte moram no mesmo processo)
    except Exception: olhos = {}
    ap_ = sys.modules.get('aparelho')   # e os que estão com o APARELHO aberto (15/12): a câmera do app pede o vídeo deles; o que fazem vale mais
    if ap_ and hasattr(ap_, 'estado'): olhos = dict(olhos, **ap_.estado())
    return {'por': ROBO_DA_MAQUINA, 'olhos': olhos,
            'fazendo': {'robo': ROBO_DA_MAQUINA, 'o_que': ((e.get('etapa') or f.get('setor') or 'pedido') + ' · ' + str(f.get('pedido', '')))[:80],
                        'desde': {'_hora': float(f.get('desde') or time.time())}} if f else None,
            'pausado': bool(e.get('pausado')),
            'saude': {'situacao': s['situacao'], 'etapa': s['etapa'], 'online': s['online'], 'atualizado': s['atualizado'],
                      'commit': s['commit'], 'motivo': s['motivo']}}


def escrita_maquina(campos, fs=FS):
    """a escrita do Firestore REST: o documento inteiro (substitui) e o vivo = a hora do servidor (a regra exige request.time)."""
    def conv(v):
        if isinstance(v, dict) and '_hora' in v: return {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(v['_hora']))}
        if isinstance(v, dict): return {'mapValue': {'fields': {k: conv(x) for k, x in v.items()}}}
        return _f(v)
    return {'update': {'name': fs.split('/v1/', 1)[1] + '/stellaMaquinas/pc', 'fields': {k: conv(v) for k, v in campos.items()}},
            'updateTransforms': [{'fieldPath': 'vivo', 'setToServerValue': 'REQUEST_TIME'}]}


def conta_maquina(CX, log, manda=None, fs=FS):
    """conta o estado à Central se mudou o que importa ou se passaram 2 min (CADA). True = escreveu. O registro do que já foi contado
    fica na caixa (maquina.json): sobrevive à ponte se recarregar e as sessões que chegam ao PC veem o que a Central sabe."""
    c = maquina_campos(CX); s = c['saude']
    chave = json.dumps([c['fazendo'] and c['fazendo']['o_que'], c['pausado'], s['situacao'], s['online'], s['etapa'], c.get('olhos')], ensure_ascii=False, sort_keys=True)
    reg = os.path.join(CX, 'maquina.json')
    try: ult = json.load(open(reg, encoding='utf-8'))
    except Exception: ult = {}
    if ult.get('chave') == chave and time.time() - ult.get('quando', 0) < CADA: return False
    w = escrita_maquina(c, fs)
    (manda or (lambda w: _http('POST', fs + ':commit', {'writes': [w]}, cracha(ROBO_DA_MAQUINA))))(w)
    json.dump({'chave': chave, 'quando': time.time(), 'contou': c}, open(reg, 'w', encoding='utf-8'), ensure_ascii=False)
    if ult.get('chave') != chave: log('Central: %s%s' % (s['situacao'], ' · ' + s['motivo'] if s['motivo'] else ''))
    return True


# os pedidos de longe que a ponte atende: as VOZES e os da MÁQUINA (Central, dono 05/12): pausar, retomar e religar viram na caixa
# do PC o MESMO que o menu do escudinho faz (a pausa da caixa; o pedido religar, que o escudinho atende) — um jeito só
ACOES_MAQUINA = ('pausar', 'retomar', 'religar', 'sala_entra')   # sala_entra: o laboratório ligou → o vigia do Argus entra (passo 3)
# estuda / para_estudos (pedido-estudar, dono 08/12): o estudo de uma sessão vira o pedido na caixa do PC (central/estuda.py) — a resposta
# diz o id; o andamento fica em resultados/<id>.json e .log
ACOES_MAQUINA += ('estuda', 'para_estudos')
ACOES_MAQUINA += ('controle',)   # os Controles da Stella (Central, aprovado 19/12): dados {que: 'estudo', faz: 'inicia' | 'pausa' | 'continua' | 'cancela'} ou {que: 'voz', faz: 'liga' | 'desliga'} ou {que: 'aula', faz: <o id do rascunho>} (aprovar a aula que a Stella preparou)
ACOES_CONVERSA = ('conversa',)   # o dono fala com o robô na Sala dele ou na Mesa de reunião, sem código (dono 05/12 15:41)
ACOES_DA_PONTE = ACOES_MAQUINA + ACOES_CONVERSA


# B2 · PRESENÇA AO VIVO (aprovada 05/12 23:54; estrutura da COFRE): o PC fica marcado em presenca/<robô>/pc no Realtime Database do teste
# (o molde da Stella, lugar.py: por robô, não só o Argus — dono 06/12 11:28); um Node por robô que tem corpo no PC (CORPO)
# enquanto a ponte vive — quem marca é o presenca.mjs (o SDK de tempo real; o "ao desconectar" fica com o servidor). A ponte liga um só,
# manda o crachá novo a cada renovação e lê dele se o Argus está trabalhando na nuvem (a troca da mesa, B8). O estado mora dentro do
# _TOK, que o laço guarda ao recarregar o código: nunca dois Node, nem quando o plantão traz a ponte nova.
CORPO = tuple(casa.CORPOS)   # os robôs que têm corpo — a lista da casa, uma só (o mesmo corpo no PC e na nuvem)


ACORDA = globals().get('ACORDA') or threading.Event()   # a escuta avisou: a volta da ponte começa agora (laco)


def _pres(robo='argus'):
    T = _TOK.setdefault('_presenca', {})
    if 'proc' in T: T = _TOK['_presenca'] = {'argus': T}   # o estado de antes do molde (um só, do Argus) passa a ser o dele: nunca dois Node
    return T.setdefault(robo, {'proc': None, 'passe': None, 'nuvem': False, 'presente': False, 'erro': None, 'ouvindo': False, 'ha': False})


def _ouve(p, P, log):
    for linha in p.stdout:
        try: o = json.loads(linha)
        except Exception: continue   # o aviso do SDK em texto (o banco ainda não publicado, por exemplo): o erro de verdade vem em JSON
        if 'nuvem' in o: P['nuvem'] = o['nuvem'] is True
        if 'presente' in o:
            if o['presente'] != P['presente']: log('presença: ' + ('o PC está presente' if o['presente'] else 'o PC saiu'))
            P['presente'] = o['presente'] is True
        if 'ouvindo' in o:   # OS PEDIDOS NOVOS, AVISADOS (15/12): a escuta ao vivo da caixa de pedidos (presenca.mjs) — ligou/caiu dito uma vez
            if (o['ouvindo'] is True) != bool(P.get('ouvindo')): log('pedidos: ' + ('a escuta ao vivo ligou — o PC só busca quando ela avisa' if o['ouvindo'] is True else 'a escuta ao vivo caiu — o PC volta a perguntar'))
            P['ouvindo'] = o['ouvindo'] is True
            if o.get('pedidos'): P['ha'] = True; ACORDA.set()   # há pedido novo: a ponte busca JÁ (não espera a volta)
        if 'erro' in o and o['erro'] != P['erro']: P['erro'] = o['erro']; log('presença: ' + o['erro'][:200])   # cada erro uma vez só
    P['presente'] = P['nuvem'] = P['ouvindo'] = False


def presenca(log, passe_atual, robo='argus', inicia=None):
    P = _pres(robo); p = P['proc']
    if p is None or p.poll() is not None:
        js = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'presenca.mjs')
        mods = os.environ.get('ARGUS_NODE_MODULES') or casa.robo('argus', 'setor_nuvem', 'node_modules')
        p = P['proc'] = (inicia or subprocess.Popen)(['node', js, mods, robo, 'pc'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                                     stderr=subprocess.DEVNULL, text=True, bufsize=1)
        P['passe'] = None
        import threading; threading.Thread(target=_ouve, args=(p, P, log), daemon=True).start()
    if passe_atual != P['passe']:
        p.stdin.write(json.dumps({'token': passe_atual}) + '\n'); p.stdin.flush(); P['passe'] = passe_atual


def nuvem_na_mesa(robo='argus'): return _pres(robo).get('nuvem') is True   # o robô está trabalhando na nuvem (lido ao vivo pelo presenca.mjs)


def retoma(CX, log, abre=None, liga=None, agora=time.time):
    """A MESA SOBREVIVE AO PC RELIGAR (dono 06/12 22:52: "o Argus começou a me ignorar" — a Stella religou às 22:48 e o vigia, que só
    nasce do pedido sala_entra do celular, não voltou). A verdade é a própria sala: se a última mesa do vigia continua 'ligada' e dentro
    do prazo, e a batida dele parou (ninguém está lá), o Argus volta sozinho — calado, seguindo de onde parou (vigia.respondido_ate)."""
    import vigia
    cod = vigia.ultima(CX); bat = vigia.bate_arq(CX, cod)
    try: b = json.load(open(bat, encoding='utf-8'))
    except Exception: b = {}
    if b.get('fechada') or not (cod.isdigit() and len(cod) == 6) or agora() - b.get('batida', 0) < 30: return False
    if vigia.vivo(cod): return False   # o vigia está na mesa (só ocupado): entrar de novo abriria outra geração do crachá e derrubaria ele e as mãos
    json.dump({'codigo': cod, 'batida': agora()}, open(bat, 'w'))   # uma tentativa por vez (a próxima, só se a batida parar de novo)
    S = (abre or vigia.abre_sala)(cod)
    try: S.entra()
    except SystemExit as e:   # a sala recusou: código vencido/de mesa fechada = acabou (cada tentativa conta como 'código errado' e trancava a sala de todos por 10 min)
        if 'bloqueado' in str(e): json.dump({'codigo': cod, 'batida': agora() + 900}, open(bat, 'w'))   # trancada: espera 15 min, nem pergunta
        elif 'código' in str(e): json.dump({'codigo': cod, 'batida': agora(), 'fechada': True}, open(bat, 'w'))
        raise
    d = S.sala() or {}
    if d.get('estado') != 'ligada':   # a mesa acabou (a sala diz; ela não tem prazo): não se tenta mais (a próxima nasce do sala_entra)
        json.dump({'codigo': cod, 'batida': agora(), 'fechada': True}, open(bat, 'w')); return False
    log('a mesa %s continua aberta: o Argus volta sozinho' % cod)
    (liga or (lambda c, cx: vigia.liga(c, cx, nuvem=nuvem_na_mesa)))(cod, CX)
    return True


# OS OLHOS VÊM SOZINHOS (dono 08/12, na mesa: "cadê as outras sessões? não era que já não preciso mais chamar vocês na nuvem? o Claude
# Code tá aberto e o PC tá ligado"): a mesa abriu chamando sessões → o PC abre o Argus no PC de cada uma (central/trabalho.py, pelos créditos),
# que entra na mesa com a chave do Argus (os olhos são dele — a porta mesaEntra aceita: COFRE), ouve (mesa.py escuta) e responde (mesa.py
# diz) até a mesa fechar. O olho que já está trabalhando no PC não é chamado de novo.
# O OUVIDO DA MESA (dono 09/12 09:12, na mesa: "a sessão FÊNIX é justamente isso" + "a escada INTELIGENTE: por que você não muda seus
# modelos automaticamente?"). Antes, cada olho chamado era UM `claude -p` que passava 50 min escutando — sempre em Opus (a ordem dele
# dizia "Mudança no código" e a escada lia isso como programar) e relendo a conversa inteira, cada vez maior, a cada resposta. Agora a
# ESCUTA é do plantão (Python, zero tokens: mesa.novas) e CADA mensagem do dono acorda um olho NOVO e curto — a Fênix por natureza:
# nasce com a memória da sessão (FENIX-<S>.md, pela instrução de sempre) + o fio da mesa — no modelo que a escada escolhe pela
# MENSAGEM DO DONO (escada.modelo_sessao: conversa simples = Haiku, normal = Sonnet, programar = Opus).
MESA_RESPOSTA = ('A MESA está aberta e o dono falou com você (%s). Você já está sentado nela: o plantão te pôs e escuta por você — NÃO rode '
                 'mesa.py entra nem mesa.py escuta. O fio da conversa (as últimas falas; as novas, para você, no fim):\n%s\n\n'
                 'Responda NA MESA, curto e em português: python3 tools/mesa.py diz %s "<a resposta>" — primeiro a resposta, em segundos '
                 '(sem reler o projeto à toa; o fio mais longo: python3 tools/mesa.py ultimas %s 40). Se ele pediu um trabalho, faça-o inteiro '
                 'aqui e diga na mesa quando terminar. Você nasceu só para esta mensagem: a próxima acorda um olho novo, que lê este fio. '
                 'No resumo final: o que o dono pediu e o que você respondeu.')
FIO = 12   # quantas falas da mesa o olho novo recebe (o resto ele busca com mesa.py ultimas, se precisar)
_OUVIDOS = globals().get('_OUVIDOS') or {}   # sessão -> o fio (thread) que escuta por ela (o reload da ponte mantém)


def _mesa():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sala; return sala   # a mesa mora na casa (central/sala.py, 13/12)


def sem_vocativo(t):
    """"PC, lista…" → "lista…" · "APP e Esboço, confere…" → "confere…": os nomes que abrem a frase não são o pedido (a escada lê o verbo do
    começo; o Intelecto lê o pedido). Os nomes são os da casa (os olhos com os nomes que se veem, os robôs), sem acento."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from quem import NOMES, OUTROS
    nomes = {n for v in list(NOMES.values()) + list(OUTROS.values()) for n in v} | {'atalho', 'todos', 'oi', 'e', 'y'}
    while True:
        m = re.match(r'^\W*([^\W\d_]+)\b\s*[,:]?\s*', t)
        if not m or casa.sem_acento(m.group(1)).lower() not in nomes: return t
        t = t[m.end():]


def modelo_da_mesa(M, olho=None):
    """o modelo do olho que responde: pela MENSAGEM DO DONO (não pela instrução, que é sempre a mesma)."""
    sys.path.insert(0, casa.cerebro()); import escada
    return escada.modelo_sessao(' '.join(sem_vocativo(m.get('texto', '')) for m in M if m.get('de') == 'dono') or 'conversa', olho)[0]   # a escada aprende por olho (12/12)


def ouvido(cod, nome, log=print, entra=None, novas=None, ultimas=None, pede=None, volta=None, rodando=None, prazo=3 * 3600, espera=5):
    """escuta a mesa pela sessão `nome` até ela fechar: cada mensagem do dono para ela → um pedido ao Argus no PC (um por vez: as que
    chegam enquanto ele trabalha vão juntas para o próximo)."""
    import trabalho
    mesa = None if (entra and novas and ultimas) else _mesa()
    entra = entra or (lambda s: subprocess.run([sys.executable, mesa.__file__, 'entra', s, '-'], stdin=subprocess.DEVNULL,
                                               capture_output=True, text=True, timeout=300).returncode == 0)
    novas = novas or (lambda s: mesa.novas(s, 60)); ultimas = ultimas or (lambda s: mesa.ultimas(s, FIO))
    pede = pede or trabalho.pede_local; volta = volta or (lambda: trabalho.olha(avisa=log))
    rodando = rodando or trabalho.rodando   # (o pedido pode estar no grupo de um Argus)
    linha = mesa.linha if mesa else (lambda m: '%s: %s' % (m.get('de'), m.get('texto')))
    try:
        if not entra(nome): return log('ouvido %s: não entrou na mesa %s' % (nome, cod))
        log('ouvido %s: na mesa %s, escutando' % (nome, cod)); fim, pid = time.time() + prazo, None
        while time.time() < fim:
            if pid and rodando(pid): time.sleep(espera); continue   # o olho desta sessão ainda trabalha: a próxima espera por ele
            M = novas(nome)
            if not M: continue
            fio = '\n'.join(linha(m)[:600] for m in ultimas(nome))
            md = modelo_da_mesa(M, nome)
            pid = pede(nome, MESA_RESPOSTA % (nome, fio, nome, nome), 'mesa ' + cod, modelo=md)
            log('ouvido %s: mensagem do dono → olho %s (%s)' % (nome, pid, md)); volta()
    except SystemExit as e: log('ouvido %s: %s' % (nome, e))   # a mesa fechou
    except Exception as e: log('ouvido %s parou: %s' % (nome, str(e)[:160]))
    finally:
        if _OUVIDOS.get(nome) is threading.current_thread(): _OUVIDOS.pop(nome, None)


def olhos_na_mesa(cod, chama, ouvir=None):
    """os olhos chamados (sem o Argus e sem robôs) → um OUVIDO por sessão (o que já escuta não ganha outro). Devolve as sessões."""
    ouvir = ouvir or (lambda c, s: threading.Thread(target=ouvido, args=(c, s), kwargs=dict(log=lambda t: print(t, flush=True)), daemon=True))
    out = []
    for x in [c for c in chama if c in casa.OLHOS]:
        t = _OUVIDOS.get(x)
        if t is not None and t.is_alive(): continue
        t = _OUVIDOS[x] = ouvir(cod, x); t.start(); out.append(x)
    return out


def pausa_voz(CX): return os.path.join(CX, 'pausa-voz.json')   # a pausa SÓ da geração das vozes (os Controles da Stella, dono 19/12)
def voz_ligada(CX): return not os.path.exists(pausa_voz(CX))


_CTL = globals().get('_CTL') or {'contou': None, 'depois': 0.0, 'folha': (None, 0)}   # o código recarregado não reconta o mesmo


def controles(CX):
    """o que os Controles da Stella mostram: o estudo da folha (central/estuda.folha), quantas coisas esperam na folha (pela cópia desta
    máquina, relida só quando o arquivo muda) e se as vozes são geradas."""
    import estuda
    try:
        for p in (casa.cerebro(), casa.memoria()):
            if p not in sys.path: sys.path.insert(0, p)
        import ciclo, estudo; m = os.path.getmtime(estudo._arq())
        if _CTL['folha'][0] != m: _CTL['folha'] = (m, len(estudo.folha(ciclo._copia())))
    except Exception: pass
    return {'estudo': estuda.folha(CX).get('estado') or 'parado', 'folha': _CTL['folha'][1], 'voz': voz_ligada(CX)}


def conta_controles(CX, log, poe=None):
    """conta à tela (o lugar ao vivo escola/controles, pela mesma peça da escola: aula_ao_vivo._poe) quando algo mudou. True = escreveu.
    Não deu (sem internet, a regra da nuvem): tenta de novo em 2 min, sem martelar."""
    c = controles(CX)
    if c == _CTL['contou'] or time.time() < _CTL['depois']: return False
    try:
        if poe is None: sys.path.insert(0, casa.escola()); import aula_ao_vivo; poe = aula_ao_vivo._poe
        poe('escola/controles', c); _CTL['contou'] = c; return True
    except Exception as e: _CTL['depois'] = time.time() + CADA; log('os controles (segue): %s' % str(e)[:160]); return False


def atende(CX, doc, liga=None):
    """um pedido da máquina vindo da Central → a caixa do PC; devolve a resposta (JSON) para o celular."""
    a, pausa = doc.get('acao'), os.path.join(CX, 'pausa.json')
    if a != 'estuda':   # o dono mexeu na Central (o 'estuda' pode vir de uma sessão): está trabalhando — o estudo sozinho espera
        import dono; dono.falou(CX, 'central')
    if a == 'sala_entra':   # um vigia só por sala: a batida dele (de 1 em 1 s) diz se já está lá
        d = doc.get('dados') or {}; cod = str(d.get('codigo', ''))
        if not (cod.isdigit() and len(cod) == 6): raise ValueError('sala_entra sem código válido')   # se a mesa já acabou, a própria sala recusa a entrada
        import vigia; os.makedirs(os.path.join(CX, 'sala'), exist_ok=True); bat = vigia.bate_arq(CX, cod)
        json.dump({'codigo': cod}, open(vigia.ultima_arq(CX), 'w'))   # a mesa mais nova manda: o vigia de uma mesa antiga sai sozinho
        try: b = json.load(open(bat, encoding='utf-8'))
        except Exception: b = {}
        if vigia.vivo(cod) or (b.get('codigo') == cod and time.time() - b.get('batida', 0) < 15): return json.dumps({'vigia': 'já estava'})
        json.dump({'codigo': cod, 'batida': time.time()}, open(bat, 'w'))
        if liga: liga(cod, CX)
        else:
            import vigia; vigia.liga(cod, CX, nuvem=nuvem_na_mesa)   # B8: se o Argus está na mesa pela nuvem, o PC espera ela sair e entra calado
        olhos = olhos_na_mesa(cod, d.get('chama') or [])
        return json.dumps({'vigia': 'ligado', 'olhos': olhos})
    if a == 'pausar':
        json.dump({'desde': int(time.time()), 'ate': None, 'por': 'dono (Central)'}, open(pausa, 'w', encoding='utf-8')); return json.dumps({'pausado': True})
    if a == 'retomar':
        if os.path.exists(pausa): os.remove(pausa)
        return json.dumps({'pausado': False})
    if a == 'religar':
        pid = 'religar-central-' + str(doc.get('_id', int(time.time())))
        json.dump({'id': pid, 'religar': True, 'pedido_por': 'dono (Central)'}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8'))
        return json.dumps({'religar': True})
    if a in ('estuda', 'para_estudos'):
        import estuda
        if a == 'para_estudos': return json.dumps({'para_estudos': estuda.pede_parar(CX, 'dono (Central)')})
        estuda.valida(doc)   # pedido fora do combinado volta 'falhou' já aqui, com o motivo
        return json.dumps({'estudo': estuda.pede(CX, doc.get('dados') or {}, 'estudo-' + str(doc.get('_id', int(time.time()))))})
    if a == 'controle':   # os Controles da Stella: a geração das VOZES (liga · desliga) e o estudo da FOLHA (o dono inicia, pausa, continua ou cancela; quem estuda é o plantão: estudo_da_folha)
        import estuda; d = doc.get('dados') or {}
        if d.get('que') == 'voz' and d.get('faz') in ('liga', 'desliga'):   # do jeito das outras pausas da caixa: um arquivo; tirar = volta
            if d['faz'] == 'liga':
                if os.path.exists(pausa_voz(CX)): os.remove(pausa_voz(CX))
            else: json.dump({'desde': int(time.time()), 'por': 'dono (Central)'}, open(pausa_voz(CX), 'w', encoding='utf-8'))
            return json.dumps({'voz': voz_ligada(CX)})
        if d.get('que') == 'aula':   # APROVAR A AULA é do DONO: só com o carimbo que a nuvem deu ao pedido (o login dele)
            if doc.get('de') != 'dono': raise ValueError('aprovar a aula é só do dono (o pedido veio sem o carimbo dele)')
            return json.dumps(aprova_aula(CX, d.get('faz')), ensure_ascii=False)   # "Aprovar aula": o rascunho da Stella entra na memória
        if d.get('que') != 'estudo' or d.get('faz') not in estuda.CONTROLE: raise ValueError('controle fora do combinado: %s %s' % (d.get('que'), d.get('faz')))
        if d['faz'] == 'cancela':   # cancelar = parar e desfazer a leitura que ainda não entrou (pausar só para: continua de onde ficou)
            sys.path.insert(0, casa.memoria()); import estudo; estudo.desle()
        return json.dumps({'estudo': estuda.folha(CX, estuda.CONTROLE[d['faz']], 'dono')['estado']})
    raise ValueError('a ponte não faz "%s" pela máquina' % a)


def caixa_local(CX, p, espera=1500, passo=5):
    json.dump(p, open(os.path.join(CX, 'pedidos', p['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    r = os.path.join(CX, 'resultados', p['id'], 'resultado.json'); t = time.time()
    while not os.path.exists(r):
        if time.time() - t > espera: raise RuntimeError('o plantão não terminou %s em %d min' % (p['id'], espera // 60))
        time.sleep(passo)
    time.sleep(min(2, passo)); return json.load(open(r, encoding='utf-8')).get('voz') or {}


# O BANCO DE FALAS (aprovado pelo dono 10/12 15:08, work/esbocos/argus-fala — "será que não tem um banco de voz?"):
# a resposta do robô no chat leva a ETIQUETA da fala (robô + versão da voz + frase); o SOM mora em stellaVozes/<robô>/<etiqueta>.mp3
# (o lugar e a regra das vozes, Fila 124), gravado UMA vez pelo estúdio da ferramenta de voz (geracao/fala.py). Frase que já está no
# banco não é gravada de novo; versão nova da voz = etiqueta nova = o banco regrava sozinho (as antigas ficam: trava T4).
# POR FRASE (dono 10/12 16:09, "Concordo"): cada FRASE da resposta é uma fala do banco — "Buen día, señor." gravada uma vez serve a
# toda resposta que a tiver, e a primeira frase já toca enquanto as outras são gravadas (medido no PC: a resposta inteira levava 22–32 s
# e uma quase igual era gravada inteira de novo). A resposta leva a LISTA das etiquetas, na ordem; o app toca uma atrás da outra.
# O TETO DE UMA FALA É UMA CONTA, não um número fixo (16/12: a voz gera no processador — ~0,6–0,7 s por letra medidos no PC; até 15/12 eram
# 180 s para qualquer frase, do tempo da voz na placa): ligar o motor + cada tentativa (as letras da frase + o ouvido que confere a tomada).
# Passou disso, o motor travou: o plantão o desliga (plantao.faz_voz) — a frase comprida não é mais confundida com motor travado.
FALA_LIGA, FALA_LETRA, FALA_CONFERE = 30, 1.0, 30   # segundos: ligar · por letra da frase · conferir uma tomada
def fala_teto(fala): return FALA_LIGA + int(fala.get('tentativas', 3)) * (len(str(fala.get('frase') or '')) * FALA_LETRA + FALA_CONFERE)


VOZ_VERSAO = {}   # a versão da voz de cada robô que já fala: SOBE quando a escola melhora o gerador. A VOZ ESTÁ DESLIGADA POR ENQUANTO (dono 17/12 13:14:
# "Vamos desativar a voz por enquanto, preciso analizar uma coisa"): sem robô aqui, a resposta fica só no texto e nada é gravado. Para religar: {'argus': 1}
FALA_MAX = 240              # letras: frase maior ainda não foi julgada pelo dono → fica só no texto
FRASES_MAX = 6              # resposta com mais frases que isso fica só no texto
_GRAVANDO = set()


def frases(texto):
    """a resposta em frases (corta depois de . ! ? … seguidos de espaço; "9.40" e "¿…?" ficam inteiros)"""
    return [f for f in re.split(r'(?<=[.!?…])\s+', ' '.join(str(texto or '').split())) if f]


def etiquetas(robo, texto, lingua=None):
    """as etiquetas das frases da resposta, na ordem — ou None: se UMA frase não pode ter voz, a resposta fica só no texto
    (meia resposta falada confunde mais do que ajuda)"""
    F = frases(texto)
    if not F or len(F) > FRASES_MAX: return None
    # A LÍNGUA É A DA RESPOSTA INTEIRA (dono 10/12 17:24: "ele tenta falar português como se fosse espanhol" — a 3ª frase de uma resposta
    # em espanhol, "Quedo atento por si necesita algo de mí.", foi julgada sozinha e saiu como português): uma frase curta sozinha não
    # tem palavras que cheguem para decidir; a resposta inteira tem. Todas as frases de uma resposta são faladas na mesma língua.
    L = lingua or lingua_da(texto)
    E = [etiqueta(robo, f, L) for f in F]
    return E if all(E) else None


def etiqueta(robo, frase, lingua='pt'):
    """a etiqueta da fala no banco (40 letras/números, o nome que a regra das vozes aceita) — ou None: quem ainda não tem voz,
    frase comprida demais ou com bloco para copiar. A LÍNGUA em que a frase é falada faz parte dela (a mesma escrita dita em
    português e em espanhol são duas falas). A mesma conta no PC e na nuvem (o corpo da nuvem responde com a mesma função)."""
    v = VOZ_VERSAO.get(robo); f = ' '.join(str(frase or '').split())
    if not v or not f or len(f) > FALA_MAX or '```' in f: return None
    return hashlib.sha1(('%s|%d|%s|%s' % (robo, v, lingua, f.lower())).encode('utf-8')).hexdigest()


def lingua_da(frase):
    """em que língua o estúdio fala esta frase — pelas PALAVRAS dela (10/12 16:19). A conta das marcas é do INTELECTO (cerebro/intelecto: lingua,
    12/12); aqui só o empate: português (a língua em que o dono mais fala com os robôs)."""
    if casa.cerebro() not in sys.path: sys.path.insert(0, casa.cerebro())
    import intelecto
    return intelecto.lingua(frase) or 'pt'


def banco_le(CX):
    try: return json.load(open(os.path.join(CX, 'voz', 'banco-falas.json'), encoding='utf-8'))
    except (OSError, ValueError): return {}


def banco_fala(CX, robo, res, ff, log=print):
    """depois de a resposta ir ao dono: as frases dela já estão no banco? As que faltam o estúdio grava, na ordem da fala e noutra
    linha (a conversa não espera a voz)."""
    try: r = json.loads(res)
    except (TypeError, ValueError): return None
    if not voz_ligada(CX): return None   # o dono desligou a geração das vozes (os Controles da Stella): a frase que já está no banco continua tocando
    B = banco_le(CX); falta = []
    for x in [r] + list(r.get('mais') or []):   # quem respondeu e quem MAIS entrou na conversa de mesa: cada fala com a voz de quem a disse
        E = x.get('falas') or []; F = frases(x.get('texto')); L = x.get('lingua') or r.get('lingua') or lingua_da(x.get('texto'))   # a língua da resposta inteira (a que a conversa decidiu)
        if E and len(E) == len(F): falta += [(x.get('de') or robo, e, f, L) for e, f in dict(zip(E, F)).items() if e not in _GRAVANDO and e not in B]
    if not falta: return None
    _GRAVANDO.update(e for _, e, f, _ in falta)
    def todas():
        for de, e, f, L in falta: _grava_fala(CX, de, e, f, ff, log, L)
    t = threading.Thread(target=todas, daemon=True); t.start()
    return t


def _grava_fala(CX, robo, et, frase, ff, log, lingua):
    try:
        pid = 'fala-%s-%d' % (et[:12], int(time.time()))
        fala = {'frase': frase, 'lingua': lingua, 'robo': robo, 'tentativas': 3, 'semente': 1}
        g = caixa_local(CX, {'id': pid, 'setor': 'voz', 'fala': fala}, espera=fala_teto(fala) + 120, passo=1)   # o teto da fala + a vez dela na caixa
        if g.get('estado') != 'FALA PRONTA': raise RuntimeError(g.get('estado') or 'o estúdio não respondeu')
        wav = os.path.join(CX, 'resultados', pid, 'fala.wav'); mp3 = os.path.join(CX, 'resultados', pid, 'fala.mp3')
        subprocess.run([ff, '-loglevel', 'error', '-y', '-i', wav, '-b:a', '96k', mp3], check=True)
        cam = 'stellaVozes/%s/%s.mp3' % (robo, et)
        _http('POST', 'https://firebasestorage.googleapis.com/v0/b/%s/o?uploadType=media&name=%s' % (BALDE, urllib.parse.quote(cam, safe='')),
              tok=cracha(robo), cab={'Content-Type': 'audio/mpeg'}, cru=open(mp3, 'rb').read())
        B = banco_le(CX); B[et] = {'robo': robo, 'versao': VOZ_VERSAO.get(robo), 'frase': frase, 'lingua': lingua, 'quando': time.strftime('%Y-%m-%d %H:%M:%S'),
                                   'segundos': g.get('segundos'), 'pedido': pid}
        arq = os.path.join(CX, 'voz', 'banco-falas.json'); json.dump(B, open(arq + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(arq + '.tmp', arq)
        log('banco de falas: gravei "%s" (%s, %s s)' % (frase[:60], et[:8], g.get('segundos')))
    except Exception as e:
        log('banco de falas (segue, a conversa fica só no texto): %s' % str(e)[:200])
    finally:
        _GRAVANDO.discard(et)


def banco_tira(CX, robo, ets, log=print):
    """TIRAR FALAS ERRADAS DO BANCO (dono 11/12: "remova as falas 9 e 12, elas são lixo… ver para excluir frases erradas"): apaga o som de
    cada etiqueta na nuvem (stellaVozes/<robô>/<etiqueta>.mp3, com o crachá do robô no PC) e a linha dela no registro. Antes, a cópia de
    segurança do registro (banco-falas.antes-<hora>.json). O som que já não existe na nuvem conta como tirado. A frase volta a ser
    gerada sozinha se o robô precisar dela de novo. → {'estado', 'tiradas': [frases], 'falhou': [motivos]}"""
    arq = os.path.join(CX, 'voz', 'banco-falas.json'); B = banco_le(CX); tiradas, falhou = [], []
    shutil.copyfile(arq, arq[:-5] + '.antes-%s.json' % time.strftime('%Y%m%d-%H%M%S'))
    for et in ets:
        if et not in B: falhou.append('%s: não está no registro' % et[:8]); continue
        try: _http('DELETE', 'https://firebasestorage.googleapis.com/v0/b/%s/o/%s' % (BALDE, urllib.parse.quote('stellaVozes/%s/%s.mp3' % (robo, et), safe='')), tok=cracha(robo))
        except urllib.error.HTTPError as e:
            if e.code != 404: falhou.append('%s: a nuvem respondeu %d' % (et[:8], e.code)); continue
        tiradas.append(B.pop(et).get('frase'))
    json.dump(B, open(arq + '.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(arq + '.tmp', arq)
    for f in tiradas: log('banco de falas: tirei "%s"' % str(f)[:60])
    return {'estado': 'FALAS TIRADAS' if tiradas and not falhou else 'não tirou tudo' if tiradas else 'não tirou', 'tiradas': tiradas, 'falhou': falhou}


# A CONVERSA sem código (dono 05/12 15:41: "prepare tudo para eu interagir com ele na mesa de reunião e no escritório dele"): o app
# cria stellaPedidos {para: <robô>, acao: 'conversa', dados: {texto ≤ 500, lugar: 'sala' | 'mesa'}}; a ponte responde pela STELLA no
# jeito do robô (a ficha dele, onde está, a conversa recente de cada lugar guardada na caixa) e devolve {texto, degrau}. Com conversa
# acontecendo a ponte olha a cada 3 s (por 2 min); parada, a cada 15 s (as leituras da nuvem de teste ficam no grátis).
# a ponte se carrega de novo a CADA volta (laco): o que precisa durar entre as voltas tem de ser guardado assim. Sem isso (até 10/12) o
# "conversando" voltava a zero a cada volta e a espera era SEMPRE 15 s — toda resposta ficava ~13 s na fila antes de o PC a pegar.
CONVERSANDO = globals().get('CONVERSANDO') or [0.0]
def espera(): return 3 if time.time() < CONVERSANDO[0] else 15


# O PC SAI DA CONVERSA POR ORDEM ("um Argus só", parte 3 — dono 10/12 09:24: simular o PC desligado para ver a nuvem atender): por um
# prazo, o PC não pega conversa e se marca AUSENTE (o mesmo "sai" do presenca.mjs) — a nuvem acorda sozinha na próxima mensagem, pelo
# caminho de verdade. O trabalho pesado do PC continua. Volta sozinho quando o prazo acaba (o arquivo <caixa>/fora.json).
def sai_da_conversa(CX, minutos=15):
    ate = time.time() + max(1, min(int(minutos), 120)) * 60
    json.dump({'ate': ate}, open(os.path.join(CX, 'fora.json'), 'w')); return ate


def fora(CX):
    try: return float(json.load(open(os.path.join(CX, 'fora.json'))).get('ate') or 0) > time.time()
    except Exception: return False


EM_CURSO = globals().get('EM_CURSO') or {'n': 0}   # as conversas sendo atendidas AGORA (o plantão não recomeça no meio de uma — mesa 14/12 12:06)


_EM_CURSO_TRAVA = globals().get('_EM_CURSO_TRAVA') or threading.Lock()   # várias conversas ao mesmo tempo contam sem se atropelar
_ABERTAS = globals().get('_ABERTAS') if isinstance(globals().get('_ABERTAS'), list) else []   # as conversas que estão pensando agora: {textos, quem (quem responde: dito pela leitura), lugar, id, trocada}


def conversa(CX, doc, robo, pensa=None, log=print, tok=None, contada=False):
    """(a conversa em curso fica contada em EM_CURSO enquanto é atendida: o plantão espera ela acabar para recomeçar; contada = a ponte
    já contou ao abrir a linha dela)"""
    if not contada:
        with _EM_CURSO_TRAVA: EM_CURSO['n'] += 1
    # AS MENSAGENS SEGUIDAS (0b, aprovado pelo dono 14/12 13:46; a mesa, 20/12: "é como se a Stella e o Argus se atropelam para responder"):
    # chegou outra mensagem PARA A MESMA PESSOA enquanto a anterior ainda pensa = esta JUNTA as duas e pensa uma vez só com tudo; a anterior
    # para e responde só {"junto": <esta>} (o app tira o balão dela). Para quem a fala é, só a LEITURA diz: por isso a junção é feita no
    # atendimento, depois dela (_conversa: junta) — aqui a conversa só entra na lista das abertas. A fala para outra pessoa segue sozinha.
    d = doc.get('dados') or {}
    minha = {'textos': [str(d.get('texto') or '')[:500]], 'quem': None, 'lugar': d.get('lugar') if d.get('lugar') in ('sala', 'mesa') else 'sala', 'id': doc.get('_id') or 'outra', 'trocada': None}
    with _EM_CURSO_TRAVA: _ABERTAS.append(minha)
    try:
        r = _conversa(CX, dict(doc, _junta=minha), robo, pensa, log, tok)
        return json.dumps({'texto': '', 'junto': minha['trocada']}) if minha['trocada'] and r is not None else r   # (virou pedido a um olho = segue o dela)
    finally:
        with _EM_CURSO_TRAVA:
            EM_CURSO['n'] -= 1
            if minha in _ABERTAS: _ABERTAS.remove(minha)


def _conversa(CX, doc, robo, pensa=None, log=print, tok=None):   # tok = o crachá de quem atende (a nuvem passa o dela)
    """UM ARGUS SÓ (dono 07/12 04:21): a conversa do escritório (e da Mesa da Stella) passa pelo MESMO atendimento da Reunião
    (vigia.atende): os comandos de aprender, a lição, o caso gravado e a memória única entre os lugares. pensa(m, historico) = a prova."""
    d = doc.get('dados') or {}; texto = str(d.get('texto') or '')[:1500]; lugar = d.get('lugar') if d.get('lugar') in ('sala', 'mesa') else 'sala'   # (1500: as mensagens seguidas juntas)
    foto = baixa_foto(CX, d.get('foto'), robo, log, tok)   # A FOTO DO CHAT (aprovado 13/12 01:42): o arquivo no PC (ou None)
    if foto and not texto.strip(): texto = '(o dono mandou só uma foto)'
    if not texto.strip(): raise ValueError('conversa sem texto')
    if robo != 'argus': raise ValueError('só o Argus conversa por enquanto')   # a regra da NUVEM e o app já só deixam o Argus
    casa.fuso(str(d.get('fuso') or ''))   # o fuso do celular do dono (12/12): o que esta máquina mostrar daqui em diante sai na hora dele
    CONVERSANDO[0] = time.time() + 120
    import dono; dono.falou(CX, 'chat' if lugar == 'sala' else 'mesa')   # o dono está trabalhando (o estudo sozinho espera)
    import trabalho
    junto = (' Ele mandou uma FOTO junto: %s — leia a imagem (Read) antes de começar.' % foto) if foto else ''   # a foto, para a sessão que trabalha no PC
    import vigia, datetime
    # A MEMÓRIA ANTES DA ESCADA (o circuito 13/12: comunica → 2 guarda → 3 escada; dono: "a memória é onde está guardado os dados"):
    # o atendimento (vigia.atende) dá a vez primeiro à memória — os comandos de aprender, o veredito, a resposta pronta; só o que ela não
    # sabe chega a p4, e ali A ESCADA ESCOLHE O MOTOR antes de gastar (parte 2; o fluxograma confirmado 13/12 14:16): a pergunta difícil
    # vai direto ao Claude; a conversa simples, ao Groq. O que FAZER o cérebro escolhe pelas ferramentas; a última é a sessão do Argus no PC
    # (o "chama" ARGUS, 14/12: faz, confere e a resposta chega quando terminar — fecha_pendentes).
    em = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z'
    # QUEM RESPONDE (20/12; dono: "era para ela usar a própria memória, lembra do circuito dela?" · "esse atalho nem devia existir, eu quero que
    # respeite o circuito dela"): "Stella, …" passa pelo MESMO atendimento (vigia.atende, quem=a Stella) — a memória dela responde primeiro; o
    # que a memória não sabe SOBE À CABEÇA DELA, a conversa do Claude no PC (uma só, a mesma do Argus), pelo "chama" que o atendimento já tem.
    # UMA CABEÇA SÓ, PARA TODOS (dono 20/12, esboço G: "quando a memória não sabe responder, a fala vai direto para a Stella de verdade"): o que
    # a memória de QUEM RESPONDE não sabe sobe à cabeça — a regra que era só dela vale para o Argus também; o degrau que só conversa (a escada,
    # p4) fica apenas com o que só ele tem (abaixo: fica_na_escada).
    # PARA QUEM É — QUEM ENTENDE É QUEM DECIDE (a conversa de mesa, dono 20/12: "esses comandos no estilo hey siri ou ok google são PÉSSIMOS, o
    # intelecto é mais que suficiente para entender com quem eu estou falando"): o app só entrega a frase e dois FATOS que não estão nela —
    # `com` = quem estava falando com ele na tela · `responde` = a fala que ele ARRASTOU para responder (um gesto: só o dono dela responde).
    # Para quem a frase é, quem diz é o Intelecto, na leitura de sempre (vigia.atende, mesa=…): nenhum nome é procurado no texto aqui.
    # QUEM FALA VEM DA PORTA (dono 20/12: "eu estou CONECTADO, na minha conta, então, POSSO SABER pq não sou dono?"): a regra da nuvem só deixa nascer
    # um pedido `de: 'dono'` com o login dele (firestore: stellaPedidos · dono()). Esse carimbo é a ÚNICA origem de quem fala e segue com a fala até o
    # fim (vigia.atende, quem=); qualquer outro (a sessão, vazio, desconhecido) é atendido como cliente: sem mãos, sem escada, sem cabeça.
    de_ = 'dono' if doc.get('de') == 'dono' else 'cliente'
    if de_ != 'dono': log('conversa SEM o carimbo de dono (de=%s): atendida como cliente — só a memória, sem mãos nem cabeça' % str(doc.get('de'))[:20])
    comeca = d['com'] if d.get('com') in casa.mesa() else robo   # (o app de antes de 20/12 não manda `com`: fala com o robô da conversa)
    minha = doc['_junta']
    # O BALÃO DO APP NASCE SEM DONO (dono 21/12 07:15: "não é legal ele retornar como 'stella' e de repente é o Argus que responde"): o app não
    # chuta mais quem estava falando — o rosto e o nome só aparecem quando o pedido diz quem responde. Por isso o nome vai SEMPRE, na hora em
    # que se sabe, e de novo se mudar; a escrita vai por fora da conversa (não a prende) e em ordem (a mais nova é a que vale)
    dito, vez = [None], threading.Lock()
    def conta(vao):   # quem vai responder, o primeiro na frente → ao pedido (o campo `quem`)
        vao = list(vao)
        if not vao or vao == dito[0]: return
        dito[0] = vao
        def escreve():
            with vez:
                if dito[0] is not vao: return
                try: andamento(doc, ','.join(vao), tok or cracha(robo), 'quem')
                except Exception as e: log('quem responde, ao app (segue): %s' % str(e)[:120])
        threading.Thread(target=escreve, daemon=True).start()
    def junta(q, tambem=()):   # a leitura disse quem responde (q) e a quem mais o dono falou (tambem): há outra fala DELE ainda pensando, neste lugar? → as duas viram uma (o texto junto) e a antiga é trocada · None = esta segue sozinha
        nonlocal texto
        # O BALÃO DO APP É DE QUEM PENSA (dono 21/12 00:56, work/esbocos/balao-pensando: "só mostra o robô correto na hora que vai responder"): o
        # pedido conta quem vai responder, o primeiro na frente (o campo `quem`, pelo canal do passo) — um balão para cada um ("Stella e Argus, …",
        # 01:09: "Cadê os balões?"). A quem o dono FALA, o Intelecto diz na 2ª linha da leitura, e quem responde, a leitura inteira (vigia.atende):
        # os dois contam por `ouve`, abaixo ('para'), sem esperar o resto; aqui fica a conversa que não passou pela leitura
        conta([q] + [v for v in tambem if v != q])
        with _EM_CURSO_TRAVA:
            minha['quem'] = q
            ant = next((a_ for a_ in _ABERTAS if a_ is not minha and not a_['trocada'] and a_['quem'] == q and a_['lugar'] == lugar), None)
            if not ant: return None
            ant['trocada'] = minha['id']; minha['textos'] = ant['textos'] + minha['textos']
        log('mensagens seguidas para %s: %d juntas numa conversa só' % (q, len(minha['textos'])))
        texto = '\n'.join(t for t in minha['textos'] if t.strip())[:1500]; return texto
    def trocada(fecha=False):   # uma fala seguida levou esta? · fecha = a resposta dela vai sair agora: daqui em diante nenhuma a leva mais
        with _EM_CURSO_TRAVA:
            if fecha and not minha['trocada']: minha['quem'] = None
            return bool(minha['trocada'])
    stella = comeca == casa.STELLA
    sobe = lambda m, tl, tx, h: {'texto': '', 'degrau': 'Cabeça', 'chama': {'sessao': None, 'tarefa': texto},   # a sessão quem diz é o atendimento: a cabeça de QUEM RESPONDE (vigia.cabeca)
                                 'caminho': ['a memória não tem as palavras desta fala: sobe à cabeça (a conversa do Claude no PC)']}
    img = {'arqs': [foto] if foto else [], 'de': 'dono'}   # as imagens que vão ao cérebro: a foto do chat, ou a TELA do dono (abaixo)
    maos_de = [None]   # de quem são as mãos da ferramenta (abaixo: o olho chamado, o que o dono olha, ou o Argus)
    p4 = lambda m, tl, tx, h: vigia.pela_escada(m, tl, tx, h, 'chat', log, pensa=pensa, imagens=[para_o_cerebro(a) for a in img['arqs']], foto_de=img['de'], maos_de=maos_de[0])
    falas = []
    cita = str(d.get('responde') or '')[:30] or None   # A CITAÇÃO (dono 14/12 09:12): a hora da fala do Argus que ele arrastou para responder
    # AS MÃOS NA CONVERSA — UM CORPO SÓ (juntar o Argus, dono 15/12): aqui só se diz DE QUEM elas são — o olho cuja câmera o dono olha
    # agora, ou o ARGUS (o olho chamado pelo nome saiu em 20/12: nada de comando por palavra — quem escolhe o olho é quem lê o pedido); ONDE elas estão quem sabe é o aparelho (aparelho.fila: a sala, se ele está nela — a tela
    # dele e, com a vez, a do dono; senão o aparelho dele no PC, aberto agora só se o dono mandou mexer). As mesmas da ferramenta e da sessão.
    quem_, maos, mv = 'ARGUS', None, None
    try:
        sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
        quem_ = (aparelho.escritorio_aberto() or {}).get('quem') or 'ARGUS'
        maos = aparelho.fila(quem_, vigia.mandou_mexer(texto) and not foto, log) if de_ == 'dono' else None   # as mãos só com o carimbo de dono
        mv = maos if maos is not None and maos is aparelho.na_sala(quem_) and quem_ == 'ARGUS' else None   # a sala: por ela se vê a tela do DONO
    except Exception as e: log('as mãos de %s (segue sem mãos): %s' % (quem_, str(e)[:160]))
    maos_de[0] = quem_
    tl_ = (lambda: vigia._olhos(maos)) if maos is not None else None
    sys.path.insert(0, casa.cerebro()); import intelecto as intelecto_
    video = intelecto_.VIDEO_DONO.search(texto)
    if mv is not None and not foto and (video or intelecto_.VE_DONO.search(texto)) and not vigia.mandou_mexer(texto):   # A SUA TELA AO VIVO (aprovada 13/12): o que ele vê vai ao cérebro
        import queue as _q; volta = _q.Queue(); mv.put(({'faz': 've_video' if video else 've_dono'}, volta))
        try: q = volta.get(timeout=150 if video else 90)   # na 1ª vez o Android pergunta ao dono ("Começar a gravar?")
        except _q.Empty: q = {}
        q = q if isinstance(q, dict) else {'erro': str(q)}
        pasta = os.path.join(CX, 'fotos-chat'); os.makedirs(pasta, exist_ok=True); marca_ = doc.get('_id') or int(time.time())
        if q.get('momentos'):   # a Visão achou: só as fotos desses momentos (antes · o momento · depois), no máximo 2 momentos
            img['arqs'] = [f for m in q['momentos'][:2] for f in m.get('fotos', [])]
            img['de'] = 'video:' + '; '.join('%s aos %.1f s' % (m['o'], m['em']) for m in q['momentos'][:4])
        elif q.get('ultimo') or q.get('jpg'):
            arq = os.path.join(pasta, 'tela-%s.jpg' % marca_); open(arq, 'wb').write(q.get('jpg') or q['ultimo']); img['arqs'] = [arq]
            img['de'] = 'video:a Visão não achou nada piscando, travando nem apagando nos últimos %s s' % q.get('segundos', 20) if video else 'tela'
        if not img['arqs']: img['de'] = 'sem_tela:%s' % str(q.get('erro') or 'o celular não respondeu')[:120]   # não veio: o cérebro sabe POR QUÊ (dono 14/12: "precisa do app novo" não chegava a ele)
        log('conversa: a tela do dono → %s' % img['de'])
    # ESCREVENDO (dono 14/12 13:22: "ele escrevendo em vez de mandar a mensagem de uma vez"): o que o motor escreve vai ao pedido aos
    # pedaços (no máximo 2 por segundo: a nuvem cobra cada escrita) e o app mostra no balão no lugar do "pensando…"
    ult = [0.0]
    def ouve(degrau, t):   # (o crachá só é pedido quando o motor escreve de verdade)
        if degrau == 'para': return conta([p.lower() for p in t])   # a leitura: a linha "para" do Intelecto (maior._entende) e, no fim dela, quem responde (vigia.atende) — os nomes da mesa, como a ponte os escreve
        if time.time() - ult[0] < 0.5 or doc['_junta']['trocada']: return   # juntada numa mensagem nova: para de escrever
        ult[0] = time.time()
        try: andamento(doc, t, tok or cracha(robo), 'escrevendo')
        except Exception as e: log('escrevendo (segue): %s' % str(e)[:120])
    # FICA NA ESCADA só o que só ela tem: as MÃOS no celular do dono ("toque em…"), a TELA dele ao vivo ("olha a minha tela") e o cérebro
    # que quem chama passou (a prova). O corpo da NUVEM (o PC desligado)
    # também fica: lá a cabeça é paga, e gasto novo só com a palavra do dono (regra 23)
    fica_na_escada = de_ == 'dono' and not stella and bool(pensa or os.environ.get('STELLA_TRABALHO') or vigia.mandou_mexer(texto) or video or intelecto_.VE_DONO.search(texto))
    try: import escada; escada.escrevendo(ouve)
    except Exception: escada = None
    na_mesa = casa.mesa() if 'com' in d and not d.get('responde') and not fica_na_escada else None   # a mesa ouve: a leitura diz quem responde. Sem mesa = só quem estava falando: ele arrastou a fala (o gesto), ou é coisa que só a escada do Argus tem
    try: r = vigia.atende(texto, em, [], falas.append, CX, log, lugar=lugar, pensa=p4 if fica_na_escada else sobe, com_foto=bool(img['arqs']), cita=cita, tela=tl_ if fica_na_escada else None, pedidos=None if stella else maos, responde=comeca, quem=de_, mesa=na_mesa, junta=junta, trocada=trocada)
    finally:
        if escada: escada.escrevendo(None)
    if r.get('trocada'): return ''   # uma fala seguida para a mesma pessoa levou esta: quem responde é ela (conversa() diz ao app qual)
    # O RECADO E O OLHO NO CHAT (dono 09/12 01:58: "ligue o esboço" — o Argus pôs o recado DENTRO da resposta e ninguém o recebeu; 12/12:
    # o "Vou pedir à Esboço" do escritório também se perdia — o olho chamado ia a uma conversa que já tinha respondido): vão à sessão de
    # verdade — o pedido ao olho dela (a MESMA sessão, dono 08/12), como o "APP, …" do chat único (P4); a resposta chega ao chat quando
    # ela terminar (fecha_pendentes). No PC quem roda o olho é o plantão; na nuvem, o próprio corpo (lugar.volta).
    if r.get('espera_motor'):   # SEM MOTOR (a ficha única, 14/12 14:00): a conversa fica "recebido" com a fala da ficha; responde quando um motor voltar (fecha_pendentes)
        _pendente(CX, doc, [], motor=True)
        try: andamento(doc, casa.sem_motor(robo), tok or cracha(robo))
        except Exception as e: log('andamento (segue): %s' % str(e)[:120])
        log('conversa → esperando um motor: %s' % doc.get('_id')); return None
    rc, ch = r.get('recado'), r.get('chama')
    eu = r.get('quem') or comeca; stella = eu == casa.STELLA   # QUEM RESPONDEU de fato (o assunto pode ter dito outro da mesa): daqui em diante tudo é dele
    # QUEM MAIS RESPONDE À MESMA FALA (vigia.tambem: só pela memória, um de cada vez, cada um vendo no fio o que o anterior disse): os outros a
    # quem o dono FALOU junto ("bom dia a todos", "Argus e Stella, …" — r['tambem'], da leitura) ou, quando ele não falou com ninguém em especial,
    # quem tem VONTADE de entrar numa conversa de mesa que a memória respondeu (vigia.com_vontade: a ficha de personalidade de cada um)
    mais = []
    def a_fala():   # a fala de quem respondeu, como vai ao app (um lugar só: a que vai antes das dos outros e a do fim)
        o = {'texto': ' '.join(falas) or casa.sem_motor(eu), 'degrau': r.get('degrau'), 'de': eu}   # de = quem respondeu: o balão do app é dele
        # A LÍNGUA DA RESPOSTA, decidida num lugar só (11/12): quem ESCREVEU sabe a língua — o motor a diz junto com a resposta; a contagem de
        # palavras (lingua_da) fica de reserva, para a resposta que não veio de um motor (a Memória, uma frase do código) ou que ganhou outra fala
        o['lingua'] = r['lingua'] if r.get('lingua') in ('pt', 'es') and o['texto'] == r.get('texto') else lingua_da(o['texto'])   # o microfone do app também ouve nela (dono 10/12 19:50)
        o.update({k: v for k, v in _fala_de(eu, o['texto'], o['lingua']).items() if k == 'falas'})   # as etiquetas das frases no banco: o app mostra o texto já e busca a voz (o PC grava depois de responder — banco_fala)
        return o
    # AS FALAS EM SEQUÊNCIA (a conversa de mesa 3b, aprovada 20/12: "3 balões chegando em sequência"; dono 21/12 07:34 "Concordo" — o "Bom dia" das
    # 07:30: a fala do Argus pronta aos 10 s e guardada até a Stella montar a dela, 23 s): há mais gente para responder → a fala de quem
    # respondeu vai JÁ ao pedido (o campo `ja`: a resposta como está, no formato da do fim) e a de cada um quando fica pronta; a última vai com o "feito"
    o1 = None
    def ja():
        try: andamento(doc, json.dumps(_com_mais(o1, mais), ensure_ascii=False), tok or cracha(robo), 'ja')
        except Exception as e: log('a fala pronta, ao app (segue; vai com as outras): %s' % str(e)[:120])
    try:
        outros = r.get('tambem') or (vigia.com_vontade(eu, na_mesa, vigia._aprende(CX), r.get('gaveta'), lambda v: _ocupado(CX, v), log) if na_mesa and not r.get('para') and r.get('degrau') == 'Memória' and not ch else [])
        if outros and not ch and not rc: o1 = a_fala(); ja()
        for v in outros:
            t_ = vigia.tambem(v, texto, em, lugar, CX, log, quem=de_)
            if t_: mais.append(_fala_de(v, t_))
            if t_ and o1 and v is not outros[-1]: ja()
    except Exception as e: log('a conversa de mesa (segue só com quem respondeu): %s' % str(e)[:160])
    fio_ = ''   # O FIO VAI JUNTO À CABEÇA (20/12): o pedido que sobe leva as falas de antes desta conversa (a bibliotecária as traz: o mesmo fio da mesa do Intelecto) — "te explico, o circuito é…" só faz sentido com o que veio antes
    if ch:
        try:
            for p_ in (casa.memoria(), casa.cerebro()):
                if p_ not in sys.path: sys.path.insert(0, p_)
            import bibliotecaria; F_ = bibliotecaria.fio(eu, texto)
            if F_: fio_ = ' A conversa até aqui (as falas de antes, para entender o pedido): ' + ' | '.join('%s: %s' % ('você' if q_ == 'robô' else q_, t_) for q_, t_ in F_) + '.'
        except Exception as e: log('o fio para a cabeça (segue sem ele): %s' % str(e)[:120])
        # SUBIU PORQUE A MEMÓRIA NÃO TINHA (dono 20/12 "Sim"; o 1º teste: a cabeça mandou o circuito e não propôs a ficha — o pedido subiria toda
        # vez): a cabeça fica sabendo, faz e PROPÕE a ficha (a regra geral da conversa: trabalho.instrucao). A ficha que já manda subir não pede outra.
        if r.get('degrau') != 'Memória': fio_ += ' A MEMÓRIA NÃO TINHA ESTA FALA: faça o que ele pediu e proponha a ficha dela (o bloco AULA{…} das regras gerais).'
    pedir = ([(rc['sessao'], 'Recado do dono, trazido pelo Argus (chat do app LaFouch): "%s" — a mensagem dele: "%s". Leia, faça o que couber ao '
               'seu papel e responda curto (até 4 frases, em português, sem código): vai ao chat dele.' % (rc['texto'], texto))] if rc else []) + \
            ([(ch['sessao'], vigia.pedido_do_olho(ch, texto, 'chat', junto + fio_))] if ch else [])
    if pedir:
        try:
            T = [{'sessao': s, 'id': trabalho.pede_local(s, t, 'chat')} for s, t in pedir]
            _pendente(CX, doc, T, stella=bool(ch and ch['sessao'] == trabalho.STELLA), fala={'quem': eu, 'em': em, 'lugar': lugar, 'texto': texto} if ch else None, mais=mais)
            if stella and falas:   # o "recebido" que a memória dela disse aparece já, no lugar do "pensando…" (o mesmo jeito do "sem motor"); a resposta da cabeça vem depois
                try: andamento(doc, ' '.join(falas)[:200], tok or cracha(robo))
                except Exception as e: log('andamento (segue): %s' % str(e)[:120])
            log('conversa → pedido ao olho: %s' % ', '.join(t['id'] for t in T))
            # O PEDIDO ACORDA O PLANTÃO (dono 21/12 00:32 "concordo": o bilhete entregue na mão): a leitura decidiu que a fala sobe e o pedido
            # está na pasta — o plantão olha JÁ (os da pasta local, como a mesa já faz no ouvido) em vez de achá-lo no minuto do relógio
            threading.Thread(target=trabalho.olha, kwargs={'avisa': log, 'so_locais': True}, daemon=True).start()
            return None   # a conversa fica "recebido" e a resposta da sessão chega quando ela terminar (fecha_pendentes).
            # (11/12 22:18: respondia "feito" já com o "Avisei" — e a resposta da sessão batia na regra da nuvem, feito → feito = 403, para sempre)
        except Exception as e:
            falas.append('Senhor, não consegui passar o pedido a %s agora (%s).' % (vigia.quem_faz(pedir[0][0]), str(e)[:120]))
    return json.dumps(_com_mais(o1 or a_fala(), mais), ensure_ascii=False)


def _fala_de(quem, texto, lingua=None):
    """a fala de alguém da mesa como vai ao app: {de, texto} e, se ele TEM VOZ (os robôs com corpo; a Stella ainda não), as etiquetas das
    frases no banco de falas. Um lugar só: quem respondeu e quem mais entrou na conversa."""
    E = etiquetas(quem, texto, lingua or lingua_da(texto)) if quem in casa.CORPOS else None
    return {'de': quem, 'texto': texto, **({'falas': E} if E else {})}


def _com_mais(res, mais):
    """a resposta com as falas de quem MAIS respondeu (res['mais']) — cabendo no que a nuvem aceita (2.000 letras): não cabe, o último sai"""
    mais = list(mais or [])
    while mais and len(json.dumps(dict(res, mais=mais), ensure_ascii=False)) > 1900: mais.pop()
    return dict(res, mais=mais) if mais else res


def _ocupado(CX, quem):
    """quem está com um TRABALHO rodando na cabeça dele (uma conversa que subiu e ainda não voltou: a caixa das pendentes) — fica quieto na conversa de mesa"""
    import vigia
    try: return any(t.get('sessao') == vigia.cabeca(quem) for c in json.load(open(os.path.join(CX, PENDENTES), encoding='utf-8')) for t in c.get('trabalhos') or [])
    except (OSError, ValueError): return False


def baixa_foto(CX, cam, robo, log=print, tok=None):
    """a foto que o dono mandou no chat: stellaFotos/<pedido>.jpg (o app sobe antes de criar o pedido) → CX/fotos-chat/<pedido>.jpg.
    Fica no PC (a sessão chamada lê o arquivo). Sem foto, ou fora do lugar combinado = None (a conversa segue só com o texto)."""
    cam = str(cam or '')
    if not re.match(r'^stellaFotos/conv[0-9]{10,24}\.jpg$', cam): return None
    try:
        q = urllib.request.Request('https://firebasestorage.googleapis.com/v0/b/%s/o/%s?alt=media' % (BALDE, urllib.parse.quote(cam, safe='')), headers={'Authorization': 'Bearer ' + (tok or cracha(robo))})
        with urllib.request.urlopen(q, timeout=60) as x: b = x.read(1600 * 1024 + 1)
        if len(b) > 1600 * 1024: raise ValueError('foto grande demais')
        if not (isinstance(b, (bytes, bytearray)) and b[:3] == b'\xff\xd8\xff'): raise ValueError('não veio uma foto')
        pasta = os.path.join(CX, 'fotos-chat'); os.makedirs(pasta, exist_ok=True); arq = os.path.join(pasta, cam.split('/')[-1])
        open(arq, 'wb').write(bytes(b)); return arq
    except Exception as e:
        log('foto do chat (segue só com o texto): %s' % str(e)[:160]); return None


def para_o_cerebro(arq, lado=1024):
    """a foto ao cérebro em até 1024 px (o Groq que enxerga recusou foto grande no plano grátis — 05/12, "request too large")"""
    b = open(arq, 'rb').read()
    try:
        from PIL import Image; import io
        im = Image.open(io.BytesIO(b)).convert('RGB')
        if max(im.size) <= lado: return b
        im.thumbnail((lado, lado)); o = io.BytesIO(); im.save(o, 'JPEG', quality=82); return o.getvalue()
    except Exception: return b


PENDENTES = 'conversas-pc.json'   # as conversas que viraram pedido ao PC e esperam os olhos terminarem (a caixa: sobrevive a religar)


def _do_pedido(doc): return {k: doc[k] for k in ('_nome', '_id', 'dados', 'acao', 'para', 'de') if k in doc}   # o que se guarda de um pedido para respondê-lo depois de religar


# O PEDIDO EM CURSO SOBREVIVE A RELIGAR (dono 20/12: o PC "continua de onde parou; nada se perde"): a busca só traz o pedido 'novo'; o que
# o PC já tinha PEGO ('recebido') quando caiu no meio ninguém pegava de novo — o balão ficava "pensando…" para sempre. Pegou = um arquivo em
# <caixa>/em-curso/<id>.json; terminou (respondeu, falhou, ou virou pedido a uma sessão: aí quem guarda é a caixa das pendentes) = sai.
# Ao ligar, o que estiver ali é o que este PC pegou e não terminou (retoma_curso).
CURSO = 'em-curso'


def _curso(CX, doc, fim=False, vezes=0):
    f = os.path.join(CX, CURSO, str(doc.get('_id')) + '.json')
    try:
        if fim:
            if os.path.exists(f): os.remove(f)
        else: os.makedirs(os.path.dirname(f), exist_ok=True); json.dump({'doc': _do_pedido(doc), 'vezes': vezes}, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception: pass   # a caixa falhou: o pedido segue (só não sobrevive a religar)


def retoma_curso(CX, ff, log=print):
    """ao LIGAR, uma vez: a CONVERSA que ficou no meio é atendida de novo (o mesmo atende_pedido); a que já foi retomada uma vez e caiu de
    novo, e a ordem da máquina (pausar, religar, controle…: repetir sozinha uma ordem pode fazê-la duas vezes), respondem 'falhou' com o
    motivo — o app avisa na hora e o dono manda de novo. Nunca mudo."""
    p = os.path.join(CX, CURSO)
    for n in sorted(os.listdir(p)) if os.path.isdir(p) else []:
        try: c = json.load(open(os.path.join(p, n), encoding='utf-8')); doc = c['doc']; robo = doc.get('para') or ROBO_DA_MAQUINA
        except Exception:
            try: os.remove(os.path.join(p, n))
            except OSError: pass
            continue
        if doc.get('acao') in ACOES_CONVERSA and not c.get('vezes'):
            log('o PC religou no meio de %s: atendo de novo' % doc.get('_id')); _curso(CX, doc, vezes=1)
            with _EM_CURSO_TRAVA: EM_CURSO['n'] += 1
            threading.Thread(target=atende_pedido, args=(CX, doc, robo, ff, log, True), daemon=True).start()
        else:
            log('o PC religou no meio de %s (%s): aviso que não terminou' % (doc.get('_id'), doc.get('acao')))
            try: responde(doc, 'falhou', json.dumps({'erro': 'o PC religou no meio deste pedido'}, ensure_ascii=False), cracha(robo))
            except Exception as e: log('pedido em curso (avisar, segue): %s' % str(e)[:160])
            _curso(CX, doc, fim=True)


def _pendente(CX, doc, trabalhos, motor=False, stella=False, fala=None, mais=None):
    """a conversa que espera: o recado ou o trabalho que quem responde mandou à cabeça ou a um olho (a resposta volta à conversa DELE, com
    a fala dele — o app espera 'texto'), ou — motor — um MOTOR voltar (sem trabalhos; guarda a mensagem para pensar de novo). Até 20/12 o dono
    também chamava as sessões pelo nome ("APP, …": cada uma respondia na sua bolha); saiu com os comandos por palavra."""
    f = os.path.join(CX, PENDENTES); L = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else []
    L.append({'doc': _do_pedido(doc), 'trabalhos': trabalhos, 'em': doc.get('_desde') or time.time(), **({'motor': True} if motor else {}), **({'stella': True} if stella else {}), **({'fala': fala} if fala else {}), **({'mais': mais} if mais else {})})   # stella = a fala subiu à cabeça da Stella: a resposta dela volta inteira · fala = {quem, em, lugar, texto}: a fala que subiu — a resposta fica guardada no caderno de quem respondeu · mais = quem mais respondeu à mesma fala · _desde: a mesma espera, não recomeça o prazo
    json.dump(L, open(f, 'w', encoding='utf-8'), ensure_ascii=False)


def motor_livre():
    """algum motor pode pensar agora? (o Groq com cota, o plano da semana ou os créditos do mês — a hierarquia, sem a reserva)"""
    try:
        sys.path.insert(0, casa.cerebro()); import escada
        return escada.claude_pode() or escada.cotas.pode('groq')
    except Exception: return False


AULAS = 'aulas'   # <caixa>/aulas/<id do pedido>.json: o rascunho da aula que a Stella preparou e o dono ainda vai ler (os Controles: aprovar)


def aula_da_fala(txt, pid, CX):
    """A AULA QUE A STELLA PREPAROU (aprovado 20/12, work/esbocos/stella-fala/telas): a fala da cabeça dela termina com o bloco AULA{…}
    (trabalho._pedidos_txt diz o formato) → (a fala sem o bloco, a aula como o app a desenha — o cartão — ou None). A aula fica guardada no
    PC como RASCUNHO (<caixa>/aulas/<id>.json) até o dono aprovar: é dali que ela entra na memória (atende 'controle' que 'aula'). O bloco
    torto ou incompleto = não há cartão: a fala vai como veio."""
    m = re.search(r'AULA\s*(\{.*\})', txt or '', re.S)
    if not m: return txt, None
    try: j = json.loads(m.group(1))
    except ValueError: return txt, None
    frases = lambda L, n, t: [' '.join(str(x).split())[:t] for x in (L if isinstance(L, list) else []) if isinstance(x, str) and x.strip()][:n]
    a = {'id': pid, 'estado': 'rascunho', 'titulo': ' '.join(str(j.get('titulo') or '').split())[:80], 'de_quem': str(j.get('de_quem') or '').strip().lower(),
         'para': j.get('para') if j.get('para') in ('dono', 'cliente', 'todos') else 'dono', 'lingua': 'es' if j.get('lingua') == 'es' else 'pt',
         'situacao': re.sub(r'[^a-z0-9-]+', '-', casa.sem_acento(str(j.get('situacao') or '')).lower()).strip('-')[:60],
         'assunto': ' '.join(str(j.get('assunto') or '').split())[:160], 'jeitos': frases(j.get('jeitos'), 12, 80), 'respostas': frases(j.get('respostas'), 8, 300),
         'resolve': 'sessao' if j.get('resolve') == 'sessao' else None}   # resolve = a situação é um TRABALHO da cabeça: aprovada, a ficha faz o pedido subir (aprende.resolve_de)
    if not (a['titulo'] and a['situacao'] and a['assunto'] and a['jeitos'] and a['respostas'] and a['de_quem'] in casa.oficios()): return txt, None
    nome = 'todos os robôs' if a['de_quem'] == casa.TODOS else a['de_quem'].capitalize()
    os.makedirs(os.path.join(CX, AULAS), exist_ok=True); json.dump(a, open(os.path.join(CX, AULAS, pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    cartao = {'id': pid, 'estado': 'rascunho', 'titulo': a['titulo'], 'situacao': a['assunto'], 'quem': '%s, para %s%s' % (nome, {'dono': 'o dono', 'cliente': 'o cliente', 'todos': 'todos'}[a['para']], ' · é trabalho: sobe à cabeça' if a['resolve'] else ''),
              'jeitos': a['jeitos'], 'respostas': a['respostas']}
    return (txt[:m.start()].strip() or 'Preparei o rascunho, senhor. Leia e me diga o que mudar.'), cartao


# A ENTREGA ÚNICA NA CONVERSA (aprovado 20/12, work/esbocos/entrega-na-conversa; dono: "o sistema consegue me enviar vídeo de animações e
# todas as coisas [que] você consegue preparar aqui?" — a cabeça já FAZIA o vídeo, o PDF, a planilha; a conversa é que só carregava texto e foto).
# O que a cabeça pode mandar: o tipo que o app mostra → as extensões que entram, a extensão que sobe, o tipo do conteúdo e o tamanho máximo.
ENTREGA = {'imagem': (('.jpg', '.jpeg', '.png', '.webp'), 'jpg', 'image/jpeg', 1600 * 1024),
           'video': (('.mp4', '.webm', '.mov', '.mkv', '.gif'), 'mp4', 'video/mp4', 25 * 1024 * 1024),
           'doc': (('.pdf', '.docx', '.xlsx', '.csv', '.pptx', '.txt', '.md', '.html', '.zip'), None, None, 20 * 1024 * 1024)}
DOC_TIPO = {'pdf': 'application/pdf', 'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'csv': 'text/csv', 'pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'txt': 'text/plain; charset=utf-8', 'md': 'text/markdown; charset=utf-8',
            'html': 'text/html; charset=utf-8', 'zip': 'application/zip'}


def arquivo_da_fala(txt, pid, CX, ff, log=print):
    """O ARQUIVO QUE A CABEÇA MANDA NA CONVERSA: a fala traz ARQUIVO{o caminho do arquivo na pasta da sessão} (a regra geral: trabalho.
    instrucao) → (a fala sem a marca, {cam, tipo, nome, tam, seg} — o endereço na nuvem, stellaFotos/r-<pedido>.<ext>, e o que o app precisa
    para mostrar — ou None). O arquivo tem de estar DENTRO da pasta da sessão (nunca fora dela) e ser de um tipo da lista (ENTREGA: nunca um
    programa). A IMAGEM vira JPEG de até 1.600 px; o VÍDEO, MP4 que o celular toca, até 720 de altura (o ffmpeg que a ponte já usa); o
    documento vai como está. Sobe com o crachá do Argus; a nuvem só deixa CRIAR (não troca nem apaga). Não deu = a fala vai sem o arquivo,
    dizendo que não deu."""
    m = re.search(r'ARQUIVO\s*\{\s*([^{}\n]{1,300}?)\s*\}', txt or '')
    if not m: return txt, None
    fala = (txt[:m.start()] + txt[m.end():]).strip()
    try:
        import trabalho
        base = os.path.realpath(os.path.join(trabalho.SESSOES, 'argus')); arq = os.path.realpath(os.path.join(base, m.group(1).strip().strip('"\'')))
        e0 = os.path.splitext(arq)[1].lower(); tipo = next((k for k, v in ENTREGA.items() if e0 in v[0]), None)
        if not arq.startswith(base + os.sep) or not os.path.isfile(arq) or not tipo: raise ValueError('o arquivo não está na pasta da sessão ou não é de um tipo que a conversa entrega')
        _, ext, conteudo, teto = ENTREGA[tipo]; ext = ext or e0[1:]; conteudo = conteudo or DOC_TIPO[ext]
        pasta = os.path.join(CX, 'fotos-chat'); os.makedirs(pasta, exist_ok=True); pronto = os.path.join(pasta, 'r-%s.%s' % (pid, ext)); seg = 0
        roda = lambda *a: subprocess.run([ff, '-loglevel', 'error', '-y', '-i', arq] + list(a) + [pronto], check=True, timeout=600)
        if not os.path.exists(pronto + '.subiu'):
            if tipo == 'imagem':
                roda('-vf', "scale='min(1600,iw)':-2", '-q:v', '4')
                if os.path.getsize(pronto) > teto: roda('-vf', "scale='min(1100,iw)':-2", '-q:v', '8')
            elif tipo == 'video':
                mp4 = lambda alt, crf: roda('-vf', "scale=-2:'min(%d,ih)'" % alt, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', str(crf), '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart')
                mp4(720, 26)
                if os.path.getsize(pronto) > teto: mp4(480, 32)
            else: shutil.copyfile(arq, pronto)
        if os.path.getsize(pronto) > teto: raise ValueError('o arquivo passa do tamanho que a conversa entrega (%d MB)' % (teto // (1024 * 1024)))
        if tipo == 'video':   # a duração (o cartão a mostra): o próprio ffmpeg a diz ao ler o arquivo
            d = re.search(r'Duration: (\d+):(\d+):(\d+)', subprocess.run([ff, '-i', pronto], capture_output=True, text=True, timeout=60).stderr or '')
            seg = int(d.group(1)) * 3600 + int(d.group(2)) * 60 + int(d.group(3)) if d else 0
        cam = 'stellaFotos/r-%s.%s' % (pid, ext); nome = os.path.splitext(os.path.basename(arq))[0][:70] + '.' + ext
        A = {'cam': cam, 'tipo': tipo, 'nome': nome, 'tam': os.path.getsize(pronto), 'seg': seg}
        if not os.path.exists(pronto + '.subiu'):   # (já subiu = a resposta é que não foi, e a volta tenta de novo: a nuvem não deixa trocar o arquivo)
            q = urllib.request.Request('https://firebasestorage.googleapis.com/v0/b/%s/o?uploadType=media&name=%s' % (BALDE, urllib.parse.quote(cam, safe='')), data=open(pronto, 'rb').read(), method='POST',
                                       headers={'Content-Type': conteudo, 'Authorization': 'Bearer ' + cracha('argus')})
            urllib.request.urlopen(q, timeout=600).read()   # (o envio de um vídeo leva mais que o minuto das outras chamadas)
            open(pronto + '.subiu', 'w').close()
        return fala or 'Aqui está, senhor.', A
    except Exception as e:
        log('o arquivo da conversa (segue sem ele): %s' % str(e)[:200]); return (fala + ' (Não consegui mandar o arquivo, senhor.)').strip(), None


def aprova_aula(CX, pid):
    """O DONO APROVOU A AULA no app (o botão "Aprovar aula"): o rascunho guardado entra na MEMÓRIA pela entrada única da frase
    (estudo.junta_colhido → aprende.colhe: a situação vira a ficha, as respostas viram lições colhidas), no lugar que a bibliotecária dá
    (guarda_frase: a estante pelas vizinhas) — é o fio "entra NA HORA" do fluxograma da escola: a palavra do dono, sem prova. → o resumo."""
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{3,60}', str(pid or '')): raise ValueError('aula: id inválido')
    arq = os.path.join(CX, AULAS, pid + '.json')
    try: a = json.load(open(arq, encoding='utf-8'))
    except (OSError, ValueError): raise ValueError('não achei o rascunho desta aula no PC')
    if a.get('estado') == 'aprovada': return {'aula': 'aprovada', 'ja': True}
    for p_ in (casa.memoria(), casa.cerebro()):
        if p_ not in sys.path: sys.path.insert(0, p_)
    import estudo, bibliotecaria, zlib
    x = {'id': 'aula-%d' % (zlib.crc32(('%s|%s|%s' % (a['de_quem'], a['lingua'], a['situacao'])).encode()) % 10 ** 9), 'area': a['de_quem'], 'pergunta': a['assunto'], 'assunto': a['assunto'],
         'situacao': a['situacao'], 'lingua': a['lingua'], 'para': a['para'], 'em_palavras': a['assunto'][:120], 'colhido': {'jeitos': a['jeitos'], 'respostas': a['respostas']},
         'de': 'colheita', 'de_onde': 'aula da Stella, aprovada pelo dono em %s (pedido %s)' % (time.strftime('%d/%m/%Y %H:%M'), pid), 'julgado': False, 'ao_dono': None, 'em': time.strftime('%Y-%m-%dT%H:%M:%S'),
         **({'resolve': {'por': 'sessao', 'de': 'dono'}} if a.get('resolve') == 'sessao' else {})}
    r = estudo.junta_colhido([bibliotecaria.guarda_frase(x)])
    a['estado'] = 'aprovada'; a['aprovada_em'] = time.strftime('%Y-%m-%d %H:%M:%S'); json.dump(a, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
    return {'aula': 'aprovada', 'fichas': r.get('fichas'), 'licoes': r.get('licoes')}


def fecha_pendentes(CX, tok, log=print, raiz=None, ff=None):
    """a conversa que virou pedido ao PC: quando TODOS os olhos dela terminaram, a resposta vai ao app — a fala de cada sessão (o resumo
    dela) e, se mexeu em arquivos, "esperando a <SESSÃO> conferir" (o código só entra no projeto quando a sessão confere, regra 1b)."""
    import trabalho
    f = os.path.join(CX, PENDENTES)
    if not os.path.exists(f): return 0
    L = json.load(open(f, encoding='utf-8')); fica, n = [], 0
    raiz = raiz or casa.raiz()
    for c in L:
        if c.get('motor'):   # ESPERANDO UM MOTOR (a ficha única, 14/12): voltou um motor = pensa de novo (na linha dela); passou do prazo = diz que não conseguiu
            if time.time() - c['em'] > trabalho.TEMPO_MAX + 600:
                try: responde(c['doc'], 'feito', json.dumps({'texto': 'Não consegui confirmar a tempo, senhor. Pergunte de novo, por favor.'}, ensure_ascii=False), tok); n += 1
                except Exception as e: log('conversa esperando motor (responder, segue): %s' % str(e)[:160])
            elif motor_livre():
                log('um motor voltou: penso de novo %s' % c['doc'].get('_id')); n += 1
                with _EM_CURSO_TRAVA: EM_CURSO['n'] += 1
                threading.Thread(target=atende_pedido, args=(CX, dict(c['doc'], acao='conversa', _desde=c['em']), 'argus', ff, log, True), daemon=True).start()
            else: fica.append(c)
            continue
        R = []
        for t in c['trabalhos']:
            p = {'id': t['id'], 'papel': t['sessao']}; r = trabalho.resultado(raiz, p) or {}
            R.append((t, r))
        if not all(r.get('estado') in trabalho.ESTADOS_FIM for _, r in R) and time.time() - c['em'] < trabalho.TEMPO_MAX + 600: fica.append(c); continue
        # O CARTÃO DA AULA SAI DA FALA INTEIRA, ANTES DE QUALQUER CORTE (dono 21/12 08:03, a print: o bloco AULA{…} apareceu CRU no balão do Argus —
        # a fala era cortada no tamanho do balão primeiro, o bloco ficava pela metade e não era mais reconhecido): o bloco é do sistema, não da
        # fala — sai dela aqui, de quem respondeu (o 1º trabalho), e o que se corta depois é só o que ele disse
        cartao = None
        try:
            if R and R[0][1].get('estado') == 'pronto':
                import vigia; dito, cartao = aula_da_fala(vigia.para_o_dono(R[0][1].get('resumo')), R[0][0]['id'], CX)
                if cartao: R[0] = (R[0][0], dict(R[0][1], resumo='PARA O DONO: ' + dito))
        except Exception as e: log('a aula da Stella (segue sem cartão): %s' % str(e)[:160])
        falas = []
        for t, r in R:
            est = r.get('estado'); txt = r.get('resumo') or ''
            if est == 'pronto':
                import vigia; txt = vigia.para_o_dono(txt)   # só a parte do dono (o TÉCNICO fica no registro do PC)
                mud = subprocess.run(['git', '-C', raiz, 'diff', '--name-only', '%s...origin/%s' % (r.get('commit', ''), r.get('ramo', ''))], capture_output=True, text=True).stdout.split()
                mud = [m for m in mud if not m.startswith(trabalho.PASTA + '/')]
                txt = (txt[:1500 if c.get('stella') else 560] or 'Pronto, senhor.') + (' (mudou %d arquivo%s — esperando a %s conferir)' % (len(mud), 's' if len(mud) > 1 else '', t['sessao']) if mud else '')
            elif est == 'parado': txt = 'Parei, senhor%s.' % (': ' + r['motivo'] if r.get('motivo') else '')
            else: txt = 'Não consegui, senhor%s.' % (': ' + str(r.get('motivo'))[:200] if r.get('motivo') else ' (o PC não terminou a tempo)')
            falas.append({'sessao': t['sessao'], 'texto': txt[:1700 if c.get('stella') else 640]})
        import vigia   # o chamado do Argus: a fala dele, a mesma da mesa (vigia.fala_do_olho) — antes o app mostrava "…" (12/12, a print do dono)
        res = ({'texto': falas[0]['texto']} if c.get('stella') else   # a Stella responde com as palavras dela, inteiras
               {'texto': ' '.join(vigia.fala_do_olho(t['sessao'], r) for t, r in R)})
        if 'texto' in res and cartao:   # a aula — ou a ficha do que a cabeça aprendeu com a explicação do dono — vira o cartão, no balão de quem respondeu (o rascunho fica guardado no PC até o dono aprovar)
            res['aula'] = cartao
            while len(json.dumps(res, ensure_ascii=False)) > 1900 and (len(cartao['jeitos']) > 3 or len(cartao['respostas']) > 2):   # a nuvem aceita até 2.000 letras: o cartão mostra menos; a aula guardada fica inteira
                (cartao['jeitos'] if len(cartao['jeitos']) > 3 else cartao['respostas']).pop()
        if 'texto' in res and R:   # O ARQUIVO QUE A CABEÇA MANDOU (a imagem, o vídeo, o documento) sobe à nuvem e vai no balão de QUEM RESPONDEU — a Stella ou o Argus: o poder é da cabeça, vale para todos (dono 20/12: "posso saber pq isso tá separado?"); a marca sai da fala
            res['texto'], arq_ = arquivo_da_fala(res['texto'], R[0][0]['id'], CX, ff, log)
            if arq_: res['arquivo'] = arq_
        if c.get('fala') and 'texto' in res:   # o que a cabeça disse fica no caderno de QUEM respondeu (a Stella ou o robô), no mesmo momento da fala do dono (o atendimento guardou a fala; a resposta chegou agora) — é dali que sai o fio da conversa
            try: s_ = c['fala']; vigia._memoria(CX).lembra(s_['quem'], s_['lugar'], s_['em'], s_['texto'], res['texto'])
            except Exception as e: log('a resposta da cabeça no caderno (segue): %s' % str(e)[:160])
        if c.get('fala') and 'texto' in res: res = _com_mais(dict(res, de=c['fala']['quem']), c.get('mais'))   # de quem é a resposta (o balão do app é dele) + quem mais respondeu à mesma fala
        try: responde(c['doc'], 'feito', json.dumps(res, ensure_ascii=False), tok); n += 1; log('conversa do PC respondida: %s' % c['doc'].get('_id'))
        except urllib.error.HTTPError as e:
            if e.code >= 500: log('conversa do PC (responder, tenta de novo): %s' % e); fica.append(c)
            else: log('conversa do PC RECUSADA pela nuvem (%s): %s — não adianta tentar de novo' % (e, c['doc'].get('_id')))   # 4xx não muda repetindo
        except Exception as e: log('conversa do PC (responder, tenta de novo): %s' % str(e)[:200]); fica.append(c)
    json.dump(fica, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    return n


def laco(CX, ff, log=print):
    """roda para sempre (thread do plantão): a cada 15 s olha os pedidos de voz de cada robô com voz. Cada linha também vai para
    caixa/ponte.log (as sessões que chegam ao PC leem o que aconteceu; o arquivo fica curto: só as últimas 200 linhas)"""
    base = log
    def log(t):
        base(t)
        try:
            f = os.path.join(CX, 'ponte.log'); L = (open(f, encoding='utf-8').read().splitlines()[-199:] if os.path.exists(f) else []) + [time.strftime('%d/%m %H:%M:%S ') + t]
            open(f, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        except Exception: pass
    log('ponte da Stella ligada'); _SINAL['log'] = log   # o erro do sinal da conversa também vai ao ponte.log
    threading.Thread(target=aquece, args=(CX, log), daemon=True).start()   # LIGA QUENTE: a primeira mensagem não paga o intelecto e a memória
    threading.Thread(target=olhos_atende, args=(log,), daemon=True).start()   # O CORPO DOS OLHOS (15/12): os gestos da sessão do Argus no PC (olho.py)
    # O CÓDIGO NOVO (14/12, uma atualização só): chega pelo PLANTÃO, que religa quando um módulo da Stella mudou E ninguém está
    # trabalhando nem conversando (plantao.atualiza_argus) — o recarregar no meio da volta saiu (14:13: quebrou uma conversa em curso)
    try: retoma_curso(CX, ff, log)   # o que este PC pegou e não terminou antes de religar
    except Exception as e: log('pedidos em curso (segue): %s' % str(e)[:200])
    while True:
        ciclo(CX, ff, log); ACORDA.wait(espera()); ACORDA.clear()   # a volta seguinte: no prazo de sempre (os afazeres do PC) ou JÁ, se a escuta avisou


def olhos_atende(log=print):
    """os aparelhos dos olhos moram neste processo: a sessão do Argus no PC e os olhos dela pedem gestos pela pasta (maos/olho.py)"""
    try:
        sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
        aparelho.atende_pasta(log)
    except Exception as e: log('os aparelhos dos olhos (sem a pasta de pedidos): %s' % str(e)[:160])


def aquece(CX, log=print):
    """A PONTE LIGA QUENTE (mesa 14/12 12:18–12:29: a 1ª mensagem depois de religar levava 14–16 s antes de pensar — o intelecto ligando e o
    mapa das fichas sendo lido do zero): ao ligar, o intelecto, o mapa das fichas, os casos do Argus e a sessão quente do Haiku já ficam prontos, ao lado."""
    t = time.time()
    try:
        import vigia; ap = vigia._aprende(CX)
        if ap: ap._mapa_fichas(); ap.casos('argus')
        import escada
        if escada.plano_livre(): escada._sessao('haiku')   # a sessão quente do Haiku pelo plano já abre (0b): a 1ª pergunta não paga a partida
        log('a ponte está quente (o intelecto, a memória e o Haiku pelo plano prontos) em %.1f s' % (time.time() - t))
    except Exception as e: log('aquecer (segue frio): %s' % str(e)[:160])


def ciclo(CX, ff, log):
    try: retoma(CX, log)
    except (Exception, SystemExit) as e: log('mesa (retomar, segue): %s' % str(e)[:200])
    try: conta_maquina(CX, log)   # a Central sabe o que o PC faz (fatia 2)
    except Exception as e: log('Central (segue): %s' % str(e)[:200])
    try: conta_controles(CX, log)   # os Controles da Stella: o estudo da folha e as vozes
    except Exception as e: log('os controles (segue): %s' % str(e)[:200])
    for robo in CORPO:   # B2: o PC presente ao vivo, um por robô com corpo (o crachá de cada um: robo <robô>, onde pc)
        if fora(CX):   # fora da conversa: marca ausente (uma vez) e não religa a presença até o prazo acabar
            p = _pres(robo)['proc']
            if p is not None and p.poll() is None:
                try: p.stdin.write(json.dumps({'sai': True}) + '\n'); p.stdin.flush(); log('presença: o PC saiu da conversa por ordem do dono (a nuvem atende)')
                except Exception as e: log('presença (sair, segue): %s' % str(e)[:160])
            continue
        try: presenca(log, passe(robo), robo)
        except Exception as e:
            if str(e) != _pres(robo)['erro']: _pres(robo)['erro'] = str(e); log('presença %s (segue): %s' % (robo, str(e)[:200]))
    try: anda_pendentes(CX, cracha('argus'), log); fecha_pendentes(CX, cracha('argus'), log, ff=ff)   # as conversas que viraram pedido ao PC (o chat
    # único, P4): o passo de cada sessão enquanto trabalha (o mesmo par do corpo da nuvem, lugar.py — no PC o passo nunca era escrito) e a resposta no fim
    except Exception as e: log('conversas do PC (segue): %s' % str(e)[:200])
    if True:
        for robo in ROBOS_DA_PONTE:
            P_ = _pres(robo)
            if P_.get('ouvindo') and not P_.get('ha'): continue   # AVISADO (15/12): com a escuta viva e sem aviso, não há o que buscar (nenhuma leitura)
            P_['ha'] = False   # (o aviso que chegar durante a busca marca de novo)
            try:
                tok = cracha(robo)
                for doc in novos(robo, tok):
                    if doc['acao'] in ACOES_CONVERSA and fora(CX): continue   # o PC está fora da conversa: não pega — fica para a nuvem
                    if not pega(doc, tok): continue   # a nuvem pegou antes (PC acabou de voltar): um atende, nunca os dois
                    _curso(CX, doc)   # pegou: fica guardado até terminar (sobrevive a religar)
                    log('ponte: %s %s' % (doc['acao'], doc['_id']))
                    if doc['acao'] in ACOES_CONVERSA:   # SEM FILA (0b, dono 14/12 12:52): cada conversa no seu atendente, ao mesmo tempo
                        _EM_CURSO_TRAVA.acquire(); EM_CURSO['n'] += 1; _EM_CURSO_TRAVA.release()   # conta já: o plantão não recomeça antes de ela começar
                        threading.Thread(target=atende_pedido, args=(CX, doc, robo, ff, log, True), daemon=True).start()
                    else: atende_pedido(CX, doc, robo, ff, log)
            except Exception as e: P_['ha'] = True; log('ponte (segue): %s' % str(e)[:200])   # a busca falhou: o aviso continua valendo na próxima volta


def atende_pedido(CX, doc, robo, ff, log=print, contada=False):
    """um pedido pego pela ponte, do começo ao fim: a resposta (ou a falha) volta ao pedido; a conversa, depois, ganha a voz (por trás).
    contada = a conversa já entrou em EM_CURSO (a ponte contou ao abrir a linha dela)."""
    try:
        res = atende(CX, doc) if doc['acao'] in ACOES_MAQUINA else conversa(CX, doc, robo, log=log, contada=contada)
        if res is not None: responde(doc, 'feito', res, cracha(robo))   # None = virou pedido ao PC (fecha_pendentes responde)
        if res is not None and doc['acao'] in ACOES_CONVERSA and '"junto"' not in res: banco_fala(CX, robo, res, ff, log)   # o texto já foi: agora a voz
    except Exception as e:
        try: responde(doc, 'falhou', json.dumps({'erro': str(e)[:300]}, ensure_ascii=False), cracha(robo))
        except Exception as e2: log('ponte (responder a falha, segue): %s' % str(e2)[:160])
        log('ponte falhou: %s' % e)
    finally: _curso(CX, doc, fim=True)   # terminou (respondeu, falhou, ou as pendentes guardam): já não está em curso
