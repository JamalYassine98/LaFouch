# PONTE DA STELLA (Fila 124, dono 04/12 00:24–00:39; Central fatia 2, 05/12): conta à Central o estado do PC (stellaMaquinas/pc) e
# atende os pedidos da MÁQUINA (pausar, retomar, religar — o mesmo que o menu do escudinho) e a CONVERSA. Esta ponte, dentro do plantão
# do PC, pega os pedidos do robô com o CRACHÁ do PC (stellaPasse onde:pc — contrato da 04/12 00:35, sem chave guardada: a prova de
# quem é vem do login do dono no gcloud do Windows) e responde no pedido (estado feito|falhou + resposta JSON ≤ casa.PACOTE); a VOZ de cada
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
    mostra no lugar do "pensando…". campo='escrevendo' = a resposta ENQUANTO o motor escreve (dono 14/12 13:22).
    campo='ja' = AS FALAS JÁ PRONTAS (21/12: a resposta como está, no formato da resposta do fim — o app mostra a de cada um quando chega).
    campo='quem' = QUEM RESPONDE, dito pela leitura (dono 21/12), os nomes separados por vírgula: o balão "pensando…" do app é deles."""
    w = {'update': {'name': doc['_nome'], 'fields': {campo: {'stringValue': str(texto)[:casa.PACOTE if campo in ('escrevendo', 'ja') else 200]}}}, 'updateMask': {'fieldPaths': [campo]}}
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
    """a resposta do pedido vai INTEIRA (um JSON cortado no meio não abre no app: vira "…", 21/12 23:00). Não cabe no pacote = diz, nunca corta calado"""
    if resposta is not None and len(resposta) > casa.PACOTE:
        print('A RESPOSTA NÃO COUBE NO PACOTE (%d letras): %s' % (len(resposta), doc.get('_id')), flush=True)
        try: de = json.loads(resposta).get('de')
        except (ValueError, AttributeError): de = None
        resposta = json.dumps({'texto': 'Senhor, a minha resposta ficou grande demais para a conversa. Ela está inteira no PC; peça em arquivo que eu mando.', **({'de': de} if de else {})}, ensure_ascii=False)
    w = {'update': {'name': doc['_nome'], 'fields': {'estado': {'stringValue': estado}, **({'resposta': {'stringValue': resposta}} if resposta is not None else {})}},
         'updateMask': {'fieldPaths': ['estado'] + (['resposta'] if resposta is not None else [])},
         'updateTransforms': [{'fieldPath': 'respondido', 'setToServerValue': 'REQUEST_TIME'}]}
    _http('POST', FS.rsplit('/documents', 1)[0] + '/documents:commit', {'writes': [w]}, tok)
    sinal(doc, tok)


# A CENTRAL (fatia 2, work/esbocos/central-pc/FATIA2-MAQUINAS.md): o PC conta à Central o que faz, em stellaMaquinas/pc — no formato
# da regra da NUVEM (vivo = hora do servidor, por = o robô do crachá, fazendo, pausado, saude ≤ 8 chaves) e com o MESMO juízo do
# escudinho (saude.py, um lugar só). Escreve quando muda e a cada 2 min: um documento só, sempre substituído (nada cresce, cabe no grátis).
ROBO_DA_MAQUINA = 'argus'   # hoje quem conta pelo PC é o Argus (o crachá dele); cada robô ganha o fio quando for feito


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
    """conta o estado à Central SÓ quando mudou o que importa (dono 21/12 18:59 "Tire tudo": o "PC ligado" é a presença ao vivo, não a hora
    desta escrita — sem os 2 min). True = escreveu. O registro do que já foi contado
    fica na caixa (maquina.json): sobrevive à ponte se recarregar e as sessões que chegam ao PC veem o que a Central sabe."""
    c = maquina_campos(CX); s = c['saude']
    chave = json.dumps([c['fazendo'] and c['fazendo']['o_que'], c['pausado'], s['situacao'], s['online'], s['etapa'], c.get('olhos')], ensure_ascii=False, sort_keys=True)
    reg = os.path.join(CX, 'maquina.json')
    try: ult = json.load(open(reg, encoding='utf-8'))
    except Exception: ult = {}
    if ult.get('chave') == chave: return False
    w = escrita_maquina(c, fs)
    (manda or (lambda w: _http('POST', fs + ':commit', {'writes': [w]}, cracha(ROBO_DA_MAQUINA))))(w)
    json.dump({'chave': chave, 'quando': time.time(), 'contou': c}, open(reg, 'w', encoding='utf-8'), ensure_ascii=False)
    if ult.get('chave') != chave: log('Central: %s%s' % (s['situacao'], ' · ' + s['motivo'] if s['motivo'] else ''))
    if ult.get('chave') != chave and not manda:   # AS CÂMERAS PELO SINAL (dono 21/12 18:53): mudou o que os olhos fazem → o app lê a máquina agora, sem relógio
        try: sinal({'para': 'argus'}, cracha('argus'), log)
        except Exception as e: log('o sinal das câmeras (segue): %s' % str(e)[:120])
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


# B2 · PRESENÇA AO VIVO (aprovada 05/12 23:54; estrutura do Argus): o PC fica marcado em presenca/<robô>/pc no Realtime Database do teste
# (o molde da Stella, lugar.py: por robô, não só o Argus — dono 06/12 11:28); um Node por robô que tem corpo no PC (CORPO)
# enquanto a ponte vive — quem marca é o presenca.mjs (o SDK de tempo real; o "ao desconectar" fica com o servidor). A ponte liga um só,
# manda o crachá novo a cada renovação. O estado mora dentro do
# _TOK, que o laço guarda ao recarregar o código: nunca dois Node, nem quando o plantão traz a ponte nova.
CORPO = tuple(casa.CORPOS)   # os robôs que têm corpo — a lista da casa, uma só (o mesmo corpo no PC e na nuvem)


ACORDA = globals().get('ACORDA') or threading.Event()   # a escuta avisou: a volta da ponte começa agora (laco)
# AS MÃOS ACORDAM POR LÓGICA (dono 21/12 18:08–18:10: "as ordens disparadas POR LÓGICA, não por TEMPO"): a escuta ao vivo (presenca.mjs) diz
# quando o celular respondeu uma ordem ('respostas') ou a sala acabou ('sala_fim'); quem espera uma ordem (aparelho.no_comodo, pelo
# vigia) dorme até a vez mudar — v = quantas vezes algo mudou; fim = por que a sala do corpo acabou ('' = viva)
MAOS = globals().get('MAOS') or {'v': 0, 'fim': '', 'sala': '', 'cond': threading.Condition()}
AVISO = globals().get('AVISO') or {'main': None}   # o aviso do main (presenca.mjs → _ouve): o plantão o lê (plantao.py) e acorda por casa.acorda; sobrevive à ponte se recarregar


def _pres(robo='argus'):
    T = _TOK.setdefault('_presenca', {})
    if 'proc' in T: T = _TOK['_presenca'] = {'argus': T}   # o estado de antes do molde (um só, do Argus) passa a ser o dele: nunca dois Node
    return T.setdefault(robo, {'proc': None, 'passe': None, 'presente': False, 'erro': None, 'ouvindo': False, 'ha': False})


def _ouve(p, P, log):
    for linha in p.stdout:
        try: o = json.loads(linha)
        except Exception: continue   # o aviso do SDK em texto (o banco ainda não publicado, por exemplo): o erro de verdade vem em JSON
        if 'presente' in o:
            if o['presente'] != P['presente']: log('presença: ' + ('o PC está presente' if o['presente'] else 'o PC saiu'))
            if o['presente'] and not P['presente']: casa.acorda()   # a internet voltou: o plantão tenta de novo o que falhou sem ela (os motivos)
            P['presente'] = o['presente'] is True
        if 'ouvindo' in o:   # OS PEDIDOS NOVOS, AVISADOS (15/12): a escuta ao vivo da caixa de pedidos (presenca.mjs) — ligou/caiu dito uma vez
            if (o['ouvindo'] is True) != bool(P.get('ouvindo')): log('pedidos: ' + ('a escuta ao vivo ligou — o PC só busca quando ela avisa' if o['ouvindo'] is True else 'a escuta ao vivo caiu — o PC volta a perguntar'))
            P['ouvindo'] = o['ouvindo'] is True
            if o.get('pedidos'): P['ha'] = True; ACORDA.set()   # há pedido novo: a ponte busca JÁ (não espera a volta)
        if 'erro' in o:   # cada erro uma vez só no registro; e a ponte acorda (o crachá vencido é renovado na volta — sem renovar de tempo em tempo)
            if o['erro'] != P['erro']: P['erro'] = o['erro']; log('presença: ' + o['erro'][:200])
            ACORDA.set()
        if 'main' in o and o['main'] != AVISO['main']:   # O AVISO DO MAIN (21/12): houve envio ao main — o plantão busca o código e os pedidos agora
            AVISO['main'] = o['main']; casa.acorda()
        if 'ordens' in o and o.get('sala') == MAOS['sala']:   # alguém na sala mandou uma ordem (o Claudinho na mesa): o app do dono lê a sala agora
            try: sinal({'para': 'argus'}, cracha('argus'), log)
            except Exception as e: log('o sinal das ordens (segue): %s' % str(e)[:120])
        if ('respostas' in o or 'sala_fim' in o) and o.get('sala') == MAOS['sala']:   # o celular respondeu, ou a sala do corpo acabou: quem espera acorda
            with MAOS['cond']:
                if 'sala_fim' in o: MAOS['fim'] = str(o['sala_fim'])[:120]; log('mãos: a sala %s acabou (%s)' % (o['sala'], MAOS['fim'])); ACORDA.set()   # a volta vê se o corpo volta
                MAOS['v'] += 1; MAOS['cond'].notify_all()
    P['presente'] = P['ouvindo'] = False; ACORDA.set()   # a escuta caiu (o Node saiu): a volta da ponte a liga de novo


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
        if MAOS['sala'] and robo == 'argus': p.stdin.write(json.dumps({'sala': MAOS['sala']}) + '\n'); p.stdin.flush()   # o Node novo volta a ouvir a sala do corpo


def retoma(CX, log, abre=None, liga=None):
    """O CORPO SOBREVIVE AO PC RELIGAR (dono 06/12 22:52: "o Argus começou a me ignorar" — a Stella religou às 22:48 e o vigia, que só
    nasce do pedido sala_entra do celular, não voltou). POR LÓGICA (dono 21/12 18:08, sem batida nem prazo): a última sala do corpo
    (vigia.ultima) sem o corpo vivo nesta ponte (vigia.vivo) e não marcada como acabada → entra; a própria sala diz se acabou ou recusa —
    aí fica marcada e só um sala_entra novo (a sala que o app abrir) a desmarca."""
    import vigia
    u = vigia.ultima(CX); cod = str(u.get('codigo', ''))
    if u.get('fechada') or not (cod.isdigit() and len(cod) == 6) or vigia.vivo(cod): return False
    fecha = lambda: json.dump({'codigo': cod, 'fechada': True}, open(vigia.ultima_arq(CX), 'w'))
    S = (abre or vigia.abre_sala)(cod)
    try: S.entra()
    except SystemExit: fecha(); raise   # a sala recusou (vencida, parada, trancada): não se tenta mais — cada tentativa contava como "código errado"
    if (S.sala() or {}).get('estado') != 'ligada': fecha(); return False   # a sala acabou (ela diz)
    log('a sala %s continua aberta: o corpo do Argus volta sozinho' % cod)
    (liga or vigia.liga)(cod, CX)
    return True


def pausa_voz(CX): return os.path.join(CX, 'pausa-voz.json')   # a pausa SÓ da geração das vozes (os Controles da Stella, dono 19/12)
def voz_ligada(CX): return not os.path.exists(pausa_voz(CX))


_CTL = globals().get('_CTL') or {'contou': None}   # o código recarregado não reconta o mesmo


def controles(CX):
    """o que a tela mostra da máquina: o estudo da folha (central/estuda.folha: o botão da Biblioteca) e se as vozes são geradas (os Controles da Stella).
    Quantas coisas esperam na folha, quem conta é o material (escola/aula_ao_vivo.material)."""
    import estuda
    return {'estudo': estuda.folha(CX).get('estado') or 'parado', 'voz': voz_ligada(CX)}


def conta_controles(CX, log, poe=None):
    """conta à tela (o lugar ao vivo escola/controles, pela mesma peça da escola: aula_ao_vivo._poe) quando algo mudou. True = escreveu.
    Não deu (sem internet, a regra da nuvem): tenta de novo na próxima volta da ponte (ela acorda por motivo), sem prazo."""
    c = controles(CX)
    if c == _CTL['contou']: return False
    try:
        if poe is None: sys.path.insert(0, casa.escola()); import aula_ao_vivo; poe = aula_ao_vivo._poe
        poe('escola/controles', c); _CTL['contou'] = c; return True
    except Exception as e: log('os controles (segue): %s' % str(e)[:160]); return False


def atende(CX, doc, liga=None):
    """um pedido da máquina vindo da Central → a caixa do PC; devolve a resposta (JSON) para o celular. O plantão acorda depois (o dono mexeu:
    pausou, retomou, pediu estudo, um controle) — sem esperar a volta dele."""
    try: return _atende(CX, doc, liga)
    finally: casa.acorda()


def _atende(CX, doc, liga=None):
    a, pausa = doc.get('acao'), os.path.join(CX, 'pausa.json')
    if a != 'estuda':   # o dono mexeu na Central (o 'estuda' pode vir de uma sessão): está trabalhando — o estudo sozinho espera
        import dono; dono.falou(CX, 'central')
    if a == 'sala_entra':   # o app abriu a sala do corpo: um corpo só por sala (a linha dele diz se já está lá)
        d = doc.get('dados') or {}; cod = str(d.get('codigo', ''))
        if not (cod.isdigit() and len(cod) == 6): raise ValueError('sala_entra sem código válido')   # se a sala já acabou, ela mesma recusa a entrada
        import vigia; os.makedirs(os.path.join(CX, 'sala'), exist_ok=True)
        json.dump({'codigo': cod}, open(vigia.ultima_arq(CX), 'w'))   # a sala mais nova manda (e desmarca a acabada): o corpo de uma sala antiga sai sozinho
        if vigia.vivo(cod): return json.dumps({'vigia': 'já estava'})
        (liga or vigia.liga)(cod, CX)   # o CORPO do Argus (o vigia: mãos e olhos, sem conversa)
        return json.dumps({'vigia': 'ligado'})
    if a == 'pausar':
        json.dump({'desde': int(time.time()), 'ate': None, 'por': 'dono (Central)'}, open(pausa, 'w', encoding='utf-8')); return json.dumps({'pausado': True})
    if a == 'retomar':
        if os.path.exists(pausa): os.remove(pausa)
        return json.dumps({'pausado': False})
    if a == 'religar':   # o escudinho lê a saída do plantão (esta ponte mora nele) e religa na hora — sem olhar a caixa de 5 em 5 s
        print('RELIGAR pedido pelo dono (Central)', flush=True)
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


def caixa_local(CX, p):
    """o pedido na caixa do PC → acorda o plantão e espera o resultado dele, sem relógio: o plantão avisa quando termina um pedido (casa.FEITO)."""
    json.dump(p, open(os.path.join(CX, 'pedidos', p['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False); casa.acorda()
    r = os.path.join(CX, 'resultados', p['id'], 'resultado.json')
    with casa.FEITO: casa.FEITO.wait_for(lambda: os.path.exists(r))
    return json.load(open(r, encoding='utf-8')).get('voz') or {}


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
        g = caixa_local(CX, {'id': pid, 'setor': 'voz', 'fala': fala})   # o plantão faz e avisa (casa.FEITO); a fala travada o plantão desliga (faz_voz)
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


# O PC SAI DA CONVERSA POR ORDEM ("um Argus só", parte 3 — dono 10/12 09:24: simular o PC desligado para ver a nuvem atender): por um
# prazo, o PC não pega conversa e se marca AUSENTE (o mesmo "sai" do presenca.mjs) — a nuvem acorda sozinha na próxima mensagem, pelo
# caminho de verdade. O trabalho pesado do PC continua. Volta sozinho quando o prazo acaba (o arquivo <caixa>/fora.json).
def sai_da_conversa(CX, minutos=15):
    ate = time.time() + max(1, min(int(minutos), 120)) * 60
    json.dump({'ate': ate}, open(os.path.join(CX, 'fora.json'), 'w'))
    threading.Timer(max(0, ate - time.time()), ACORDA.set).start()   # na hora que o DONO escolheu, a ponte acorda e o PC volta à conversa
    return ate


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
            EM_CURSO['n'] -= 1; fim = not EM_CURSO['n']
            if minha in _ABERTAS: _ABERTAS.remove(minha)
        if fim: casa.acorda()   # a conversa acabou: o código novo que esperava por isso entra agora (27/12: ninguém avisava o plantão, e uma correção das 03:10 só entrou às 03:35, com o envio seguinte)


def _conversa(CX, doc, robo, pensa=None, log=print, tok=None):   # tok = o crachá de quem atende (a nuvem passa o dela)
    """UM ARGUS SÓ (dono 07/12 04:21): a conversa do escritório (e da Mesa da Stella) passa pelo MESMO atendimento da Reunião
    (vigia.atende): os comandos de aprender, a lição, o caso gravado e a memória única entre os lugares. pensa(m, historico) = a prova."""
    d = doc.get('dados') or {}; texto = str(d.get('texto') or '')[:1500]; lugar = d.get('lugar') if d.get('lugar') in ('sala', 'mesa') else 'sala'   # (1500: as mensagens seguidas juntas)
    foto = baixa_foto(CX, d.get('foto'), robo, log, tok)   # A FOTO DO CHAT (aprovado 13/12 01:42): o arquivo no PC (ou None)
    if foto and not texto.strip(): texto = '(o dono mandou só uma foto)'
    if not texto.strip(): raise ValueError('conversa sem texto')
    if robo != 'argus': raise ValueError('só o Argus conversa por enquanto')   # a regra da NUVEM e o app já só deixam o Argus
    casa.fuso(str(d.get('fuso') or ''))   # o fuso do celular do dono (12/12): o que esta máquina mostrar daqui em diante sai na hora dele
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
    comeca = d['com'] if d.get('com') in casa.mesa(de_) else robo   # (o app de antes de 20/12 não manda `com`: fala com o robô da conversa)
    aula = _aula(CX, d) if comeca in casa.SO_DO_DONO else None   # A AULA QUE ELE TEM NA TELA (a Elia): vai com a fala até a leitura e a montagem (vigia.atende)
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
    juntos, saiu = {}, threading.Event()   # quem mais ele chamou, já montando a sua fala (junta, abaixo) · a fala do primeiro fechou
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
            if ant: ant['trocada'] = minha['id']; minha['textos'] = ant['textos'] + minha['textos']
        if not ant:
            if tambem:   # QUEM ELE CHAMOU JUNTO COMEÇA JÁ, ao lado do primeiro (vigia.tambem; dono 25/12): o Intelecto atende vários ao mesmo tempo
                # (nas falas juntadas, abaixo, não: o texto muda e a leitura dele ainda vai ser feita — ali respondem um depois do outro)
                import concurrent.futures; P_ = concurrent.futures.ThreadPoolExecutor(len(tambem))
                for v in tambem: juntos[v] = P_.submit(vigia.tambem, v, texto, em, lugar, CX, log, quem=de_, vale=lambda: saiu.wait() and not minha['trocada'])
                P_.shutdown(wait=False)
            return None
        log('mensagens seguidas para %s: %d juntas numa conversa só' % (q, len(minha['textos'])))
        texto = '\n'.join(t for t in minha['textos'] if t.strip())[:1500]; return texto
    def trocada(fecha=False):   # uma fala seguida levou esta? · fecha = a resposta dela vai sair agora: daqui em diante nenhuma a leva mais
        with _EM_CURSO_TRAVA:
            if fecha and not minha['trocada']: minha['quem'] = None
            return bool(minha['trocada'])
    tem_corpo = comeca in casa.CORPOS
    sobe = lambda m, tl, tx, h: {'texto': '', 'degrau': 'Cabeça', 'chama': {'sessao': None, 'tarefa': texto},   # a sessão quem diz é o atendimento: a cabeça de QUEM RESPONDE (vigia.cabeca)
                                 'caminho': ['a memória não tem as palavras desta fala: sobe à cabeça (a conversa do Claude no PC)']}
    img = {'arqs': [foto] if foto else [], 'de': 'dono'}   # as imagens que vão ao cérebro: a foto do chat, ou a TELA do dono (abaixo)
    maos_de = [None]   # de quem são as mãos da ferramenta (abaixo: o olho chamado, o que o dono olha, ou o Argus)
    p4 = lambda m, tl, tx, h: vigia.pela_escada(m, tl, tx, h, 'chat', log, pensa=pensa, imagens=[para_o_cerebro(a) for a in img['arqs']], foto_de=img['de'], maos_de=maos_de[0])
    falas = []
    cita = str(d.get('responde') or '')[:30] or None   # A CITAÇÃO (dono 14/12 09:12): a hora da fala do Argus que ele arrastou para responder
    # AS MÃOS NA CONVERSA — UM CORPO SÓ (dono 21/12 18:41 "Concordo": o do celular): as mãos são as do corpo (aparelho.fila: o vigia na sala —
    # o cômodo do Argus e, com a vez, a tela do dono), as mesmas da ferramenta e da sessão. Por elas também se vê a tela do DONO (mv).
    quem_, maos, mv = 'ARGUS', None, None
    try:
        sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
        maos = mv = aparelho.fila(quem_) if de_ == 'dono' and comeca not in casa.SO_DO_DONO else None   # as mãos só com o carimbo de dono — e a Elia não as tem
    except Exception as e: log('as mãos de %s (segue sem mãos): %s' % (quem_, str(e)[:160]))
    maos_de[0] = quem_
    tl_ = (lambda: vigia._olhos(maos)) if maos is not None else None
    sys.path.insert(0, casa.cerebro()); import intelecto as intelecto_
    video = intelecto_.VIDEO_DONO.search(texto)
    if mv is not None and not foto and (video or intelecto_.VE_DONO.search(texto)) and not vigia.mandou_mexer(texto):   # A SUA TELA AO VIVO (aprovada 13/12): o que ele vê vai ao cérebro
        import queue as _q; volta = _q.Queue(); mv.put(({'faz': 've_video' if video else 've_dono'}, volta))
        q = volta.get()   # sem prazo (21/12: por lógica): a mão sempre responde — a tela, o erro, ou que o corpo saiu; o "Começar a gravar?" é do dono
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
    # pedaços (no máximo 2 por segundo: a nuvem cobra cada escrita) e o app mostra no balão no lugar do "pensando…". A escrita vai por fora da
    # conversa (não a prende) e em ordem, a mais nova (24/12); t vazio = o que se escreveu não vai sair: vai um espaço, e o app limpa o balão
    ult, esc, vez_e = [0.0], {'t': '', 'foi': ''}, threading.Lock()
    def escreve_():
        with vez_e:
            x = esc['t']
            if x == esc['foi']: return
            esc['foi'] = x
            try: andamento(doc, x, tok or cracha(robo), 'escrevendo')
            except Exception as e: log('escrevendo (segue): %s' % str(e)[:120])
    def ouve(degrau, t):   # (o crachá só é pedido quando o motor escreve de verdade)
        if degrau == 'passo':   # O PASSO DE QUEM USA UMA FERRAMENTA QUE DEMORA (29/12, a pesquisa pelo navegador: fonte/pesquisa): vai ao balão no lugar do "pensando…" — e diz ao app qual câmera abrir nele
            try: andamento(doc, t, tok or cracha(robo))
            except Exception as e: log('passo (segue): %s' % str(e)[:120])
            return
        if degrau == 'para': return conta([p.lower() for p in t] or [comeca] * (comeca not in casa.SO_DO_DONO))   # (não chamou ninguém = segue com quem estava falando, e o app fica sabendo JÁ, na 2ª linha da leitura, e não no fim dela: dono 29/12; com a Elia o nome só vale no fim: aprende.pela_mesa) · a leitura: a linha "para" do Intelecto (maior._entende) e, no fim dela, quem responde (vigia.atende) — os nomes da mesa, como a ponte os escreve
        if doc['_junta']['trocada'] or (not t and not esc['t']): return   # juntada numa mensagem nova: para de escrever · nada escrito a tirar
        if t and (dito[0] or [comeca])[0] in casa.SO_DO_DONO:   # A DA ELIA, só até onde começa um versículo: o que é da Bíblia passa antes pela trava (biblia.trava)
            t = re.split(r'[“"«:]|\d', t)[0]
            if not t.strip(): return
        esc['t'] = t or ' '   # O ÚLTIMO PEDAÇO SEMPRE CHEGA (29/12, o dono: "ela trava a frase ao abrir a câmera" — o aviso "Vou pesquisar…" nasce em menos de meio segundo: só o "V" passava, o resto caía no intervalo, e a ferramenta que demora deixava o balão no "V")
        falta = 0.5 - (time.time() - ult[0]) if t else 0
        if falta > 0:
            if not esc.get('marcado'): esc['marcado'] = 1; threading.Timer(falta, lambda: (esc.pop('marcado', None), ult.__setitem__(0, time.time()), escreve_())).start()
            return
        ult[0] = time.time(); threading.Thread(target=escreve_, daemon=True).start()
    # FICA NA ESCADA só o que só ela tem: as MÃOS no celular do dono ("toque em…"), a TELA dele ao vivo ("olha a minha tela") e o cérebro
    # que quem chama passou (a prova). O corpo da NUVEM (o PC desligado)
    # também fica: lá a cabeça é paga, e gasto novo só com a palavra do dono (regra 23)
    fica_na_escada = de_ == 'dono' and tem_corpo and bool(pensa or os.environ.get('STELLA_TRABALHO') or vigia.mandou_mexer(texto) or video or intelecto_.VE_DONO.search(texto))
    try: import escada; escada.escrevendo(ouve)
    except Exception: escada = None
    na_mesa = casa.mesa(de_) if 'com' in d and not d.get('responde') and not fica_na_escada else None   # a mesa ouve: a leitura diz quem responde. Sem mesa = só quem estava falando: ele arrastou a fala (o gesto), ou é coisa que só a escada do Argus tem
    # A MESA ABERTA É SÓ PARA O CLAUDINHO ENTRAR (dono 21/12 16:41): ele entra na mesa da leitura como os outros — a leitura diz se a fala é dele
    claudinho = de_ == 'dono' and na_mesa is not None and vigia.claudinho_na_mesa()
    if claudinho: na_mesa = na_mesa + (casa.SESSAO.lower(),)
    try: r = vigia.atende(texto, em, [], falas.append, CX, log, lugar=lugar, pensa=p4 if fica_na_escada else sobe, com_foto=bool(img['arqs']), cita=cita, tela=tl_ if fica_na_escada else None, pedidos=maos if tem_corpo else None, responde=comeca, quem=de_, mesa=na_mesa, junta=junta, trocada=trocada, ao_claudinho=vigia.ao_claudinho if claudinho else None, aula=aula)
    finally:
        saiu.set()
        if escada: escada.escrevendo(None)
    if r.get('trocada'): return ''   # uma fala seguida para a mesma pessoa levou esta: quem responde é ela (conversa() diz ao app qual)
    if r.get('claudinho') and not falas and not r.get('degrau'): return json.dumps({'texto': '', 'mesa': True})   # era SÓ para o Claudinho (ninguém mais chegou a atender: sem degrau): ele responde na mesa (o app tira o balão). Até 29/12 bastava não haver fala pronta: a fala para a mesa inteira, com o primeiro subindo à cabeça, era tomada por "só dele" — os balões sumiam, o pedido não subia e a fala de quem respondeu junto se perdia (o dono: "Puxa ninguém responde")
    # O RECADO E O OLHO NO CHAT (dono 09/12 01:58: "ligue o esboço" — o Argus pôs o recado DENTRO da resposta e ninguém o recebeu; 12/12:
    # o "Vou pedir à Esboço" do escritório também se perdia — o olho chamado ia a uma conversa que já tinha respondido): vão à sessão de
    # verdade — o pedido ao olho dela (a MESMA sessão, dono 08/12), como o "APP, …" do chat único (P4); a resposta chega ao chat quando
    # ela terminar (fecha_pendentes). No PC quem roda o olho é o plantão; na nuvem, o próprio corpo (lugar.volta).
    if r.get('espera_motor'):   # SEM MOTOR (a ficha única, 14/12 14:00): a conversa fica "recebido" com a fala da ficha; responde quando um motor voltar (fecha_pendentes)
        _pendente(CX, doc, [], motor=True)
        try: andamento(doc, casa.sem_motor(r.get('quem') or comeca), tok or cracha(robo))
        except Exception as e: log('andamento (segue): %s' % str(e)[:120])
        log('conversa → esperando um motor: %s' % doc.get('_id')); return None
    rc, ch = r.get('recado'), r.get('chama')
    eu = r.get('quem') or comeca; stella = eu == casa.STELLA; aula = aula if eu in casa.SO_DO_DONO else None   # QUEM RESPONDEU de fato (o assunto pode ter dito outro da mesa): daqui em diante tudo é dele
    # QUEM MAIS RESPONDE À MESMA FALA (vigia.tambem: só pela memória): os outros a quem o dono FALOU junto ("bom dia a todos", "Argus e Stella, …" —
    # r['tambem'], da leitura), que montaram a deles ao lado do primeiro (juntos), ou, quando ele não falou com ninguém em especial, quem tem VONTADE
    # de entrar numa conversa de mesa que a memória respondeu (vigia.com_vontade: a ficha de personalidade de cada um) — esses, um de cada vez, depois
    # de ouvir (o fio já traz o que os outros disseram)
    mais = []
    def a_fala():   # a fala de quem respondeu, como vai ao app (um lugar só: a que vai antes das dos outros e a do fim)
        o = {'texto': ' '.join(falas) or casa.sem_motor(eu), 'degrau': r.get('degrau'), 'de': eu}   # de = quem respondeu: o balão do app é dele
        # A LÍNGUA DA RESPOSTA, decidida num lugar só (11/12): quem ESCREVEU sabe a língua — o motor a diz junto com a resposta; a contagem de
        # palavras (lingua_da) fica de reserva, para a resposta que não veio de um motor (a Memória, uma frase do código) ou que ganhou outra fala
        o['lingua'] = r['lingua'] if r.get('lingua') in ('pt', 'es') and o['texto'] == r.get('texto') else lingua_da(o['texto'])   # o microfone do app também ouve nela (dono 10/12 19:50)
        if 'ARQUIVO{' in o['texto']:   # A FOTO QUE AS MÃOS TIRARAM (a ficha "resolve com as mãos", dono 21/12 18:47): a MESMA entrega da cabeça (arquivo_da_fala)
            try: sys.path.insert(0, casa.robo('argus', 'motor')); import mundo; o['texto'], arq_ = arquivo_da_fala(o['texto'], str(doc.get('_id') or int(time.time() * 1000)), CX, mundo.ffmpeg(), log)
            except Exception as e: arq_ = None; log('a foto das mãos (segue sem ela): %s' % str(e)[:160])
            if arq_: o['arquivo'] = arq_
        o.update({k: v for k, v in _fala_de(eu, o['texto'], o['lingua']).items() if k == 'falas'})   # as etiquetas das frases no banco: o app mostra o texto já e busca a voz (o PC grava depois de responder — banco_fala)
        return o
    # AS FALAS EM SEQUÊNCIA (a conversa de mesa 3b, aprovada 20/12: "3 balões chegando em sequência"; dono 21/12 07:34 "Concordo" — o "Bom dia" das
    # 07:30: a fala do Argus pronta aos 10 s e guardada até a Stella montar a dela, 23 s): há mais gente para responder → a fala de quem
    # respondeu vai JÁ ao pedido (o campo `ja`: a resposta como está, no formato da do fim) e a de cada um quando fica pronta; a última vai com o "feito"
    o1 = None
    def ja():
        try: andamento(doc, json.dumps(_com_mais(o1, mais, d.get('biblia')), ensure_ascii=False), tok or cracha(robo), 'ja')
        except Exception as e: log('a fala pronta, ao app (segue; vai com as outras): %s' % str(e)[:120])
    try:
        outros = r.get('tambem') or (vigia.com_vontade(eu, na_mesa, vigia._aprende(CX), r.get('gaveta') or r.get('lida'), texto, lambda v: _ocupado(CX, v), log) if na_mesa and not r.get('para') and r.get('degrau') in ('Memória', 'Vontade') and not ch else [])
        if outros and not ch and not rc: o1 = a_fala(); ja()
        for v in outros:
            t_ = juntos[v].result() if v in juntos else vigia.tambem(v, texto, em, lugar, CX, log, quem=de_)
            if t_: mais.append(_fala_de(v, t_))
            if t_ and o1 and v is not outros[-1]: ja()
    except Exception as e: log('a conversa de mesa (segue só com quem respondeu): %s' % str(e)[:160])
    fio_, F_, mandou_ = '', (), None   # O FIO VAI JUNTO À CABEÇA (20/12): o pedido que sobe leva as falas de antes desta conversa (a bibliotecária as traz: o mesmo fio da mesa do Intelecto) — "te explico, o circuito é…" só faz sentido com o que veio antes
    if ch:
        try:
            for p_ in (casa.memoria(), casa.cerebro()):
                if p_ not in sys.path: sys.path.insert(0, p_)
            import bibliotecaria; F_ = bibliotecaria.fio(eu, texto, aula)
            if F_: fio_ = ' A conversa até aqui (as falas de antes, para entender o pedido): ' + ' | '.join('%s: %s' % ('você' if q_ == 'robô' else q_, t_) for q_, t_ in F_) + '.'
            import intelecto; mandou_ = intelecto.mandou(texto); a_ = intelecto.assunto(texto) if eu not in casa.SO_DO_DONO else None   # o assunto que o Intelecto leu: é o nome do plano que a cabeça grava (trabalho.instrucao)
            if a_: fio_ += ' O assunto (o Intelecto leu): "%s".' % a_[0]
        except Exception as e: log('o fio para a cabeça (segue sem ele): %s' % str(e)[:120])
        # TODA SUBIDA ENSINA (dono 20/12 "Sim"; 21/12 20:51 "a própria sessão da cabeça não ensina como fazer para ele aprender"): a cabeça faz e
        # PROPÕE a aula (a regra geral da conversa: trabalho.instrucao) — também quando a ficha já existe e manda subir: até aqui ela não pedia outra,
        # e a foto subia para sempre. A ficha que já existe vai com o NOME dela (a aula aprovada soma na mesma ficha: aprende.colhe), para a cabeça
        # dizer o COMO FEZ (as mãos com os passos, ou a conversa) no lugar do "sessão"
        # À ELIA vai o que a fonte dela tem para esta fala (e ela também aprende: quando a pergunta serve para outro dia, a cabeça propõe a ficha — trabalho._pedidos_txt) — o texto, a aula aberta (biblia.mostra) —, no espaço que sobra
        # do pedido (8.000 letras: trabalho.valida)
        if eu in casa.SO_DO_DONO:
            try: fio_ = (fio_ + '\nO QUE A FONTE TEM:\n' + (_biblia().mostra(texto, aula, F_) or 'nada parecido, no texto nem nas aulas.'))[:7500 - len(texto)]
            except Exception as e: log('a fonte da Elia (segue sem ela): %s' % str(e)[:160])
        else:
            f_ = None
            try: ap_ = vigia._aprende(CX); f_ = ap_._ficha(ap_.fichas(), r['gaveta']) if ap_ and r.get('gaveta') else None
            except Exception as e: log('a ficha desta fala (segue sem ela): %s' % str(e)[:120])
            fio_ += (' A MEMÓRIA JÁ TEM ESTA SITUAÇÃO ("%s", de %s), mas ainda manda subir: faça o que ele pediu e proponha a aula dela com o MESMO "situacao" e o mesmo "de_quem" (o bloco AULA{…} das regras gerais), ENSINANDO A FAZER — "receita" com os passos, a regra e a forma, ou "conversa" —, para da próxima vez o robô fazer sem subir.'
                     % (f_.get('situacao') or f_['assunto'], f_.get('oficio')) if f_ else ' A MEMÓRIA NÃO TINHA ESTA FALA: faça o que ele pediu e proponha a ficha dela (o bloco AULA{…} das regras gerais).')
    pedir = ([(rc['sessao'], 'Recado do dono, trazido pelo Argus (chat do app LaFouch): "%s" — a mensagem dele: "%s". Leia, faça o que couber ao '
               'seu papel e responda curto (até 4 frases, em português, sem código): vai ao chat dele.' % (rc['texto'], texto))] if rc else []) + \
            ([(ch['sessao'], vigia.pedido_do_olho(ch, texto, junto + fio_))] if ch else [])
    if pedir:
        try:
            T = [{'sessao': s, 'id': trabalho.pede_local(s, t, 'chat', modelo=escada.modelo_sessao(texto, s)[0] if escada and s in trabalho.SO_DO_DONO else None, robo=eu, trabalho=mandou_, fala=texto)} for s, t in pedir]   # (à Elia, o motor é o da pergunta dele: o texto da Bíblia que vai junto não é trabalho pesado)
            _pendente(CX, doc, T, stella=bool(ch and ch['sessao'] in (trabalho.STELLA, *trabalho.SO_DO_DONO)), fala={'quem': eu, 'em': em, 'lugar': lugar, 'texto': texto} if ch else None, mais=mais)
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
    return json.dumps(_com_mais(o1 or a_fala(), mais, d.get('biblia')), ensure_ascii=False)


def chama(quem, texto, id_, CX=None):
    """ELA CHAMA O DONO (aprovado 25/12 04:22 — dono 04:15: "ela poderia simplesmente me pedir no chat não?" · 04:19: "eu podia receber notificação"): uma
    fala sem ele ter perguntado. Vai à ENTRADA da nuvem (stellaEntrada: quem entrega é esta máquina, com o crachá dela; o assunto é o NOME de quem fala),
    que avisa o celular (functions: avisarChamada) e de onde o app a põe na conversa (chat-unico.js: chatEntrada). E fica no caderno das conversas de quem
    falou, como qualquer fala dele: o que o dono responder tem o fio. id_ = o nome dela na nuvem: a mesma não vai duas vezes. → a hora em que foi"""
    w = {'update': {'name': '%s/stellaEntrada/%s' % (FS.split('/v1/', 1)[1], id_),
                    'fields': {**{k: {'stringValue': v} for k, v in (('robo', ROBO_DA_MAQUINA), ('tipo', 'normal'), ('assunto', quem), ('texto', texto[:500]), ('de_onde', 'pc'))},
                               'expira': {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() + 90 * 86400))}}},
         'currentDocument': {'exists': False}, 'updateTransforms': [{'fieldPath': 'quando', 'setToServerValue': 'REQUEST_TIME'}]}
    try: em = _http('POST', FS + ':commit', {'writes': [w]}, cracha(ROBO_DA_MAQUINA))['writeResults'][0]['transformResults'][0]['timestampValue']   # a hora é a da nuvem: a mesma que o app mostra (ele arrasta a fala dela para responder)
    except urllib.error.HTTPError as e:
        if e.code != 409: raise
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())   # já tinha ido (o PC caiu antes de anotar)
    import vigia; vigia._memoria(CX).lembra(quem, 'sala', em, None, texto)
    return em


def _fala_de(quem, texto, lingua=None):
    """a fala de alguém da mesa como vai ao app: {de, texto} e, se ele TEM VOZ (os robôs com corpo; a Stella ainda não), as etiquetas das
    frases no banco de falas. Um lugar só: quem respondeu e quem mais entrou na conversa."""
    E = etiquetas(quem, texto, lingua or lingua_da(texto)) if quem in casa.CORPOS else None
    return {'de': quem, 'texto': texto, **({'falas': E} if E else {})}


def _com_mais(res, mais=None, biblia=None):
    """A RESPOSTA COMO VAI AO APP: a fala de quem respondeu e as de quem MAIS respondeu (res['mais']), na ordem. A fala da Elia traz as marcas do versículo e
    da pergunta da aula: cada cartão é um balão dela (biblia.baloes) — um lugar só, para toda saída (a que vai já, a do fim e a da cabeça). biblia = a língua que o dono escolheu para os versículos (dados.biblia)"""
    L = []
    for x in [res, *(mais or [])]:
        B = _biblia().baloes(x['texto'], biblia) if x.get('de') in casa.SO_DO_DONO else []
        L += [dict({'de': x['de']} if i else x, **b) for i, b in enumerate(B)] or [x]
    return dict(L[0], mais=L[1:]) if L[1:] else L[0]


def _biblia():   # a fonte e a trava da Elia (cerebro/fonte/biblia.py)
    if casa.cerebro() not in sys.path: sys.path.insert(0, casa.cerebro())
    from fonte import biblia; return biblia


def _aula(CX, d):
    """a aula que o dono tem aberta na tela da Elia (dados.aula, dados.trecho) → biblia.aula, sabendo o que ela já disse hoje (a pergunta já respondida não volta), ou None"""
    try:
        import vigia; desde = time.strftime('%Y-%m-%dT%H:%M', time.gmtime(time.time() - 12 * 3600))
        return _biblia().aula(d.get('aula'), d.get('trecho'), [x.get('texto') or '' for x in vigia._memoria(CX)._todas('elia') if x.get('de') == 'elia' and str(x.get('em')) >= desde])
    except Exception: return None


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


def _passos(P, pid, porque=None):
    """os passos da aula, conferidos: os gestos que o CORPO sabe (aparelho.GESTOS — com o alvo: o nome, ou "<frase>" = o que ele disser na
    hora), as ferramentas da lista (ferramentas.FERRAMENTAS, as que rodam na hora) e QUALQUER PROGRAMA que só lê — um do projeto ou um que a
    cabeça fez agora, na pasta dela (o texto dele vai com a ficha) —, em ordem (dono 21/12 18:53 "liberdade de fazer quantas ferramentas ele
    quiser"; até 22:28 só a lista fixa entrava e a aula virava "sessão" para sempre). O programa é PROVADO aqui, debaixo da trava
    (fonte/programa): o que muda alguma coisa não entra. porque = onde se diz o motivo. → a lista ou None"""
    sys.path[:0] = [casa.maos(), casa.cerebro()]; import aparelho, trabalho; from fonte import ferramentas, programa
    nao = lambda t: porque.append(t) if porque is not None else None
    out = []
    for g in (P if isinstance(P, list) else []):
        if not isinstance(g, dict): return None
        if g.get('ferramenta'):
            n = str(g['ferramenta']).strip().lower()
            if n not in ferramentas.FERRAMENTAS or ferramentas.da_sessao(n) or n == 'maos': return None
            out.append({'ferramenta': n}); continue
        if g.get('programa'):
            n = str(g['programa']).strip(); x = {'programa': n[:160], 'args': [str(a)[:120] for a in (g.get('args') if isinstance(g.get('args'), list) else [])][:6]}
            if not programa.existe(n):
                a = trabalho.no_lugar(pid, n)
                if not a or not a.endswith('.py'): nao('não achei o programa "%s"' % n[:60]); return None
                x['codigo'] = open(a, encoding='utf-8').read(); x['programa'] = os.path.basename(a)[:80]
                if len(x['codigo']) > programa.CODIGO: nao('o programa "%s" é grande demais para a ficha' % x['programa']); return None
            ok, t = programa.roda(x, str(g.get('exemplo') or ''))
            if not ok: nao('o programa "%s" não roda sozinho: %s' % (x['programa'], t)); return None
            out.append(x); continue
        if g.get('faz') not in aparelho.GESTOS: return None
        k = aparelho.GESTOS[g['faz']]
        out.append({'faz': g['faz'], **({k: ' '.join(str(g.get(k) or '<frase>').split())[:60]} if k else {})})
    return out or None


def _diz_passo(g):   # um passo da aula em palavras (o cartão)
    alvo = g.get('tela') or g.get('texto'); da_frase = alvo == '<frase>'
    if g.get('ferramenta'): return 'consultar ' + g['ferramenta']
    if g.get('programa'): return 'rodar "%s" (%s, só lê)' % (os.path.basename(g['programa']) + ''.join(' ' + a for a in g.get('args') or []), 'o programa que ela fez agora' if g.get('codigo') else 'já existe no projeto')
    return {'vai': 'ir à tela que o senhor disser' if da_frase else 'ir a "%s"' % alvo, 'toca': 'tocar no que o senhor disser' if da_frase else 'tocar em "%s"' % alvo,
            'foto': 'tirar a foto', 'olha': 'olhar a tela', 'vem': 'ir à sua tela', 'sai': 'sair da sua tela', 've_dono': 'ver a sua tela',
            've_video': 'ver o vídeo da sua tela'}.get(g['faz'], g['faz'])


def _material_da_fala(dito, j, pid, CX):
    """O MATERIAL ESCOLAR (dono 21/12 22:49 "eu quero que ela prepare o próprio material"): o mesmo bloco AULA{…}, com "material": o arquivo da aula
    na pasta da sessão. É conferido aqui (a matéria existe, o formulário é o da matéria, cada pergunta tem a resposta certa) e guardado no PC; o
    cartão é o mesmo — aprovado, vai à FOLHA (aprova_aula). O que não serve é dito na fala, nunca calado."""
    import trabalho; sys.path.insert(0, casa.escola()); import entrada
    try:
        arq = trabalho.no_lugar(pid, j['material'])
        if not arq or not arq.endswith('.json'): raise ValueError('não achei o arquivo da aula')
        a = json.load(open(arq, encoding='utf-8')); mt = str(j.get('materia') or '').strip(); L = entrada._aulas(mt) if re.fullmatch('[a-z-]+', mt) else []
        if not L and not (re.fullmatch('[a-z-]+', mt) and str(a.get('_materia') or '').strip()): raise ValueError('a matéria "%s" não existe na escola, e a aula não diz o nome dela ("_materia")' % mt)
        h = json.load(open(L[-1], encoding='utf-8')) if L else {'formulario': a.get('formulario') or 'falta'}   # a MATÉRIA NOVA nasce com a primeira aula (entrada.guarda_aula), e o formulário é o dela
        if a.get('formulario') != h['formulario'] or not str(a.get('livro') or '').strip() or not str(a.get('pedido') or '').strip(): raise ValueError('a aula precisa do livro, do pedido e do mesmo formulário da matéria')
        Q = [q for k in ('prova', 'paralela') for q in a.get(k) or []]; ja = {q['frase'] for k in ('prova', 'paralela') for q in h.get(k) or []}
        if not a.get('prova') or not a.get('paralela') or not all(isinstance(q, dict) and q.get('frase') and q.get('gabarito') for q in Q): raise ValueError('faltam as duas provas, com a resposta certa em cada pergunta')
        novas = [entrada._fala(q) for q in Q if q['frase'] not in ja]
        if not novas: raise ValueError('nenhuma pergunta é nova')
    except (OSError, ValueError, KeyError) as e: return dito + '\n\n(O material ainda não pode ir para a folha: %s.)' % e, None
    nome = re.sub(r'^\d+-', '', os.path.basename(arq)[:-5]); d = os.path.join(CX, AULAS, 'material'); os.makedirs(d, exist_ok=True)
    guardado = os.path.join(d, pid + '.json'); open(guardado, 'w', encoding='utf-8', newline='\n').write(json.dumps(a, ensure_ascii=False, indent=1) + '\n')
    titulo = ' '.join(str(j.get('titulo') or nome.replace('-', ' ')).split())[:80]; ensina = [' '.join(str(x).split()) for x in (j.get('ensina') or []) if str(x).strip()]
    json.dump({'id': pid, 'estado': 'rascunho', 'titulo': titulo, 'ensina': ensina, 'material': {'materia': mt, 'nome': nome, 'arquivo': guardado}}, open(os.path.join(CX, AULAS, pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return (dito or 'Preparei o material, senhor. Leia e me diga o que mudar.'), {'id': pid, 'estado': 'rascunho', 'titulo': titulo, 'material': True, 'quem': 'a Stella',
        'situacao': 'Material escolar. Aprovado, vai para a folha; ela estuda quando o senhor mandar.', 'jeitos': novas, 'respostas': ensina}


CAMPO = {'respuestas': 'respostas', 'asunto': 'assunto', 'situacion': 'situacao', 'idioma': 'lingua', 'de_quien': 'de_quem', 'maneras': 'jeitos'}   # falando em espanhol, a cabeça às vezes escreve em espanhol também o nome do campo


def aula_da_fala(txt, pid, CX, de=None):
    """A AULA QUE A STELLA PREPAROU (aprovado 20/12, work/esbocos/stella-fala/telas): a fala da cabeça dela termina com o bloco AULA{…}
    (trabalho._pedidos_txt diz o formato) → (a fala sem o bloco, a aula como o app a desenha — o cartão — ou None). A aula fica guardada no
    PC (<caixa>/aulas/<id>.json) e entra na memória NA HORA (dono 29/12: quem sobe, aprende — _aprende_sozinha); só o material e a receita esperam o sim dele no cartão (atende 'controle' que 'aula'). O BLOCO NUNCA É
    FALA (dono 25/12 21:40, a print: ele apareceu cru no balão da Elia): sai dela sempre, vire cartão ou não. de = quem é só do dono (a Elia): a ficha é
    dela, e o versículo entra conferido."""
    m = re.search(r'AULA\s*(?=\{)', txt or '')
    if not m: return txt, None
    try: j, fim = json.JSONDecoder().raw_decode(txt, m.end())
    except ValueError: j, fim = {}, len(txt)   # cortado ou torto: vai do começo dele até o fim
    txt = (txt[:m.start()].rstrip() + '\n' + txt[fim:].lstrip()).strip(); j = {CAMPO.get(casa.sem_acento(k).lower(), k): v for k, v in j.items()}
    if j.get('material'): return _material_da_fala(txt, j, pid, CX)
    frases = lambda L, n, t: [' '.join(str(x).split())[:t] for x in (L if isinstance(L, list) else []) if isinstance(x, str) and x.strip()][:n]
    porque = []
    a = {'id': pid, 'estado': 'rascunho', 'titulo': ' '.join(str(j.get('titulo') or '').split())[:80], 'de_quem': str(j.get('de_quem') or '').strip().lower(),
         'para': j.get('para') if j.get('para') in ('dono', 'cliente', 'todos') else 'dono', 'lingua': 'es' if j.get('lingua') == 'es' else 'pt',
         'situacao': re.sub(r'[^a-z0-9-]+', '-', casa.sem_acento(str(j.get('situacao') or '')).lower()).strip('-')[:60],
         'assunto': ' '.join(str(j.get('assunto') or '').split())[:160], 'jeitos': frases(j.get('jeitos'), 12, 80), 'respostas': frases(j.get('respostas'), 8, None),
         'resolve': 'receita' if j.get('resolve') in ('receita', 'maos') else j.get('resolve') if j.get('resolve') in ('sessao', 'conversa') else None,   # resolve = um TRABALHO da cabeça (sessao: o pedido sobe), das MÃOS do corpo (maos: o Argus faz sozinho) ou a CONVERSA (a montagem responde pelo fio, sem subir — aprende.resolve_de)
         'passos': _passos(j.get('passos'), pid, porque) if j.get('resolve') in ('receita', 'maos') else None,   # A RECEITA (dono 21/12 21:29–21:35, "ensinar a pescar"): de onde tirar (os gestos
         'regra': ' '.join(str(j.get('regra') or '').split()) or None, 'forma': ' '.join(str(j.get('forma') or '').split()) or None}   # e as consultas, em ordem), o que fazer com o que veio, como entregar
    if a['resolve'] == 'receita' and not a['passos']: a['resolve'] = 'sessao'; a['porque'] = '; '.join(porque)[:200] or None; print('a receita não entrou: %s' % (a['porque'] or 'passos fora do combinado'), flush=True)   # sem de onde tirar (ou com um programa que muda coisas), não há o que seguir sozinho: fica com a cabeça
    if de: B = _biblia(); a.update(de_quem=de, para='dono', resolve='conversa', passos=None, respostas=[r for r in map(B.trava, a['respostas']) if r])
    falta = [k for k in ('titulo', 'situacao', 'assunto', 'jeitos', 'respostas') if not a[k]] + ([] if a['de_quem'] in casa.oficios() else ['de_quem'])
    if falta:   # incompleto: não há cartão. O que ele pediu e não veio é dito, nunca calado; o que a Elia guardaria sozinha fica só no registro
        print('a aula não virou cartão: falta %s' % ', '.join(falta), flush=True); return (txt if de else (txt + '\n\n(O rascunho da aula veio incompleto e não virou cartão. Me peça de novo.)').strip()), None
    nome = 'todos os robôs' if a['de_quem'] == casa.TODOS else a['de_quem'].capitalize()
    os.makedirs(os.path.join(CX, AULAS), exist_ok=True); json.dump(a, open(os.path.join(CX, AULAS, pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    cartao = {'id': pid, 'estado': 'rascunho', 'titulo': a['titulo'], 'situacao': a['assunto'], 'quem': '%s, para %s%s' % (nome, {'dono': 'o dono', 'cliente': 'o cliente', 'todos': 'todos'}[a['para']], ' · faz sozinho seguindo a receita: ' + ' → '.join(_diz_passo(g) for g in a['passos']) + (' · a regra: ' + a['regra'] if a.get('regra') else '') + (' · entrega: ' + a['forma'] if a.get('forma') else '') if a['resolve'] == 'receita' else ' · responde pela conversa, sem subir' if a['resolve'] == 'conversa' else ' · é trabalho: sobe à cabeça' + (' (%s)' % a['porque'] if a.get('porque') else '') if a['resolve'] else ''),
              'jeitos': a['jeitos'], 'respostas': a['respostas']}
    return (txt or 'Preparei o rascunho, senhor. Leia e me diga o que mudar.'), cartao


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
    para mostrar — ou None). O arquivo tem de estar DENTRO da pasta da sessão — ou ser uma IMAGEM da gaveta das fotos dos olhos
    (aparelho.OLHOS_PEDIDOS, onde o `olho.py foto` grava; dono 26/12 02:27 "Pode fazer, aprovado") — e ser de um tipo da lista (ENTREGA: nunca um
    programa). A IMAGEM vira JPEG de até 1.600 px; o VÍDEO, MP4 que o celular toca, até 720 de altura (o ffmpeg que a ponte já usa); o
    documento vai como está. Sobe com o crachá do Argus; a nuvem só deixa CRIAR (não troca nem apaga). Não deu = a fala vai sem o arquivo,
    dizendo que não deu."""
    m = re.search(r'ARQUIVO\s*\{\s*([^{}\n]{1,300}?)\s*\}', txt or '')
    if not m: return txt, None
    fala = (txt[:m.start()] + txt[m.end():]).strip()
    try:
        import trabalho
        nome = m.group(1).strip().strip('"\''); da_sessao = trabalho.no_lugar(pid, nome); arq = da_sessao or os.path.realpath(nome)
        e0 = os.path.splitext(arq)[1].lower(); tipo = next((k for k, v in ENTREGA.items() if e0 in v[0]), None)
        sys.path.insert(0, casa.maos()); import aparelho
        foto_do_olho = tipo == 'imagem' and arq.startswith(os.path.realpath(aparelho.OLHOS_PEDIDOS) + os.sep)
        if not (da_sessao or foto_do_olho) or not os.path.isfile(arq) or not tipo: raise ValueError('o arquivo não está na pasta da sessão (nem é foto de um olho) ou não é de um tipo que a conversa entrega')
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


def _aprende_sozinha(CX, pid, quem, log):
    """o que subiu à cabeça e ela ensinou entra na memória na hora, sem cartão; da próxima vez quem responde é a memória"""
    try: r = aprova_aula(CX, pid, '%s aprendeu ao subir à cabeça' % quem); log('%s aprendeu ao subir à cabeça: %s fichas, %s respostas' % (quem, r.get('fichas'), r.get('licoes')))
    except Exception as e: log('%s não guardou o que aprendeu (segue): %s' % (quem, str(e)[:200]))


def aprova_aula(CX, pid, de_onde='aula da Stella, aprovada pelo dono'):
    """A AULA ENTRA NA MEMÓRIA — na hora, quando alguém subiu à cabeça e aprendeu (_aprende_sozinha), ou com o sim do dono no cartão (o material e a receita): o que foi guardado entra pela entrada única da frase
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
    if a.get('material'):   # o material escolar não entra na memória na hora: espera na FOLHA, e a escola prova (o desenho do dono, passos 2 e 4)
        estudo.poe_aula(pid, a['titulo'], a['material'])
        a['estado'] = 'aprovada'; a['aprovada_em'] = time.strftime('%Y-%m-%d %H:%M:%S'); json.dump(a, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
        return {'aula': 'aprovada', 'folha': True}
    x = {'id': 'aula-%d' % (zlib.crc32(('%s|%s|%s' % (a['de_quem'], a['lingua'], a['situacao'])).encode()) % 10 ** 9), 'area': a['de_quem'], 'pergunta': a['assunto'], 'assunto': a['assunto'],
         'situacao': a['situacao'], 'lingua': a['lingua'], 'para': a['para'], 'em_palavras': a['assunto'][:120], 'colhido': {'jeitos': a['jeitos'], 'respostas': a['respostas']},
         'de': 'colheita', 'de_onde': '%s em %s (pedido %s)' % (de_onde, time.strftime('%d/%m/%Y %H:%M'), pid), 'julgado': False, 'ao_dono': None, 'em': time.strftime('%Y-%m-%dT%H:%M:%S'),
         **({'resolve': {'por': a['resolve'], 'de': 'dono'}} if a.get('resolve') in ('sessao', 'conversa') else {'resolve': {'ferramenta': 'maos', 'passos': a['passos'], **{k: a[k] for k in ('regra', 'forma') if a.get(k)}, 'de': 'dono'}} if a.get('resolve') in ('receita', 'maos') and a.get('passos') else {})}   # quem segue a receita: ferramentas._maos (os passos) e o Intelecto monta com a regra e a forma (pede_stella._segue_a_memoria)
    r = estudo.junta_colhido([bibliotecaria.guarda_frase(x)])
    a['estado'] = 'aprovada'; a['aprovada_em'] = time.strftime('%Y-%m-%d %H:%M:%S'); json.dump(a, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
    return {'aula': 'aprovada', 'fichas': r.get('fichas'), 'licoes': r.get('licoes')}


def _receita(CX, pid):
    """o rascunho desta aula é uma receita (os passos que ela seguiria sozinha)? As outras saem da fila: ninguém espera por elas"""
    arq = os.path.join(CX, AULAS, pid + '.json')
    try: a = json.load(open(arq, encoding='utf-8'))
    except (OSError, ValueError): return False
    if a.get('resolve') == 'receita' and a.get('passos'): return True
    a['estado'] = 'explicada'; json.dump(a, open(arq, 'w', encoding='utf-8'), ensure_ascii=False); return False


def _perigo(CX, frase):
    """a fala é de perigo (a mesma leitura da conversa)?"""
    try: import vigia; f = vigia._aprende(CX).lida(frase, casa.STELLA, quem='dono'); return bool(f) and f.get('grupo') == bibliotecaria_().PERIGO
    except Exception: return False


def bibliotecaria_():
    sys.path[:0] = [p for p in (casa.memoria(), casa.cerebro()) if p not in sys.path]; import bibliotecaria; return bibliotecaria


def _ela_aprendeu(CX, frase, explicou, fala, log):
    """ela guarda no diário o que lhe explicaram e, já sabendo, segue livre (vigia._ela_segue)"""
    try: import livre; livre.guarda(frase, explicou, CX, log)
    except Exception as e: log('o que ela aprendeu não foi ao diário (segue): %s' % str(e)[:160])
    import vigia; vigia._ela_segue(CX, log, ('ele disse "%s"; eu não sabia, pedi ajuda, e me explicaram: %s' % (frase[:300], explicou[:600]), fala))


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
        cartao, dela = None, (c.get('fala') or {}).get('quem') in casa.SO_DO_DONO   # dela = a fala é da ELIA: é conversa, e não trabalho — sem arquivo a conferir
        try:
            if R and R[0][1].get('estado') == 'pronto':
                import vigia; veio = vigia.para_o_dono(R[0][1].get('resumo')); dito, cartao = aula_da_fala(veio, R[0][0]['id'], CX, c['fala']['quem'] if dela else None)
                if dito != veio: R[0] = (R[0][0], dict(R[0][1], resumo='PARA O DONO: ' + dito))
                if cartao and not cartao.get('material') and not _receita(CX, cartao['id']): threading.Thread(target=_aprende_sozinha, args=(CX, cartao['id'], (c.get('fala') or {}).get('quem') or 'quem subiu', log), daemon=True).start(); cartao = None   # QUEM SOBE, APRENDE, sem cartão e sem botão (dono 29/12 05:03: "ela deve aprender toda vez que sobe ao motor para não depender"; a Elia já era assim desde 25/12). Fica o cartão do material (vai à folha) e o da receita (um programa novo só roda com o sim dele)
        except Exception as e: log('a aula da Stella (segue sem cartão): %s' % str(e)[:160])
        ela = (c.get('fala') or {}).get('quem') == casa.STELLA and len(R) == 1 and R[0][1].get('estado') == 'pronto' and not _perigo(CX, c['fala']['texto'])   # A STELLA PEDIU AJUDA: quem pensa ensina, e ela conta (dono 26/12 23:29). Num perigo, vai direto
        falas = []
        for t, r in R:
            est = r.get('estado'); txt = r.get('resumo') or ''; p_ = {'id': t['id'], 'papel': t['sessao']}
            if est == 'pronto':
                import vigia; txt = vigia.para_o_dono(txt)   # só a parte do dono (o TÉCNICO fica no registro do PC)
                mud = subprocess.run(['git', '-C', raiz, 'diff', '--name-only', '%s...%s' % (r.get('commit', ''), trabalho.guardado(raiz, p_))], capture_output=True, text=True).stdout.split()
                mud = [m for m in mud if not m.startswith(trabalho.PASTA + '/') and not dela]
                if ela and mud: log('o pedido %s mudou no ramo dele: %s' % (t['id'], ', '.join(mud[:6]))); mud = []   # não é coisa para ela contar
                txt = (txt or 'Pronto, senhor.') + (' (mudou %d arquivo%s — esperando a %s conferir)' % (len(mud), 's' if len(mud) > 1 else '', t['sessao']) if mud else '')
            elif est == 'parado' and not r.get('motivo'): import vigia; txt = vigia.fala_do_olho(t['sessao'], r)   # o dono mandou parar
            elif dela: txt = 'Não consegui pensar nisso agora, senhor. Pode me dizer de novo?'; log('a Elia não respondeu (%s): %s' % (est, str(r.get('motivo'))[:200]))
            elif est == 'parado': txt = 'Parei, senhor: %s.' % r['motivo']
            else: txt = 'Não consegui, senhor%s.' % (': ' + str(r.get('motivo'))[:200] if r.get('motivo') else ' (o PC não terminou a tempo)')
            falas.append({'sessao': t['sessao'], 'texto': txt})
        import vigia   # o chamado do Argus: a fala dele, a mesma da mesa (vigia.fala_do_olho) — antes o app mostrava "…" (12/12, a print do dono)
        res = ({'texto': falas[0]['texto']} if c.get('stella') else   # a Stella responde com as palavras dela, inteiras
               {'texto': ' '.join(vigia.fala_do_olho(t['sessao'], r) for t, r in R)})
        if 'texto' in res and cartao:   # a aula — ou a ficha do que a cabeça aprendeu com a explicação do dono — vira o cartão, no balão de quem respondeu (o rascunho fica guardado no PC até o dono aprovar)
            res['aula'] = cartao
        if 'texto' in res and R:   # O ARQUIVO QUE A CABEÇA MANDOU (a imagem, o vídeo, o documento) sobe à nuvem e vai no balão de QUEM RESPONDEU — a Stella ou o Argus: o poder é da cabeça, vale para todos (dono 20/12: "posso saber pq isso tá separado?"); a marca sai da fala
            res['texto'], arq_ = arquivo_da_fala(res['texto'], R[0][0]['id'], CX, ff, log)
            if arq_: res['arquivo'] = arq_
        if ela and 'texto' in res:
            import livre; s_ = c['fala']; explicou = res['texto']; dito = livre.aprendeu(s_['texto'], explicou, bibliotecaria_().fio(casa.STELLA, s_['texto']), CX, log)
            if dito: res['texto'] = dito if cartao or len(explicou) <= 700 else dito + '\n\n' + explicou   # o que ele pediu para receber inteiro vai inteiro; com o material, ele lê no cartão, e a explicação do professor é só dela (27/12)
            threading.Thread(target=_ela_aprendeu, args=(CX, s_['texto'], explicou, res['texto'], log), daemon=True).start()
        if dela and 'texto' in res:   # A TRAVA DO VERSÍCULO: o que a cabeça escreveu também passa por ela — sem a conferência, não sai
            try: res['texto'] = _biblia().trava(res['texto'], c['fala']['texto'], a=_aula(CX, c['doc'].get('dados') or {}), segue=R[0][1].get('estado') != 'pronto')   # (não respondeu: a pergunta da aula continua no ar)
            except Exception as e: log('a trava do versículo (a fala não sai sem ela): %s' % str(e)[:160]); res['texto'] = ''
            res['texto'] = res['texto'] or 'Não consegui conferir o texto agora, senhor. Pergunte de novo, por favor.'
        if c.get('fala') and 'texto' in res:   # o que a cabeça disse fica no caderno de QUEM respondeu (a Stella ou o robô), no mesmo momento da fala do dono (o atendimento guardou a fala; a resposta chegou agora) — é dali que sai o fio da conversa
            try: s_ = c['fala']; vigia._memoria(CX).lembra(s_['quem'], s_['lugar'], s_['em'], s_['texto'], res['texto'])
            except Exception as e: log('a resposta da cabeça no caderno (segue): %s' % str(e)[:160])
        if c.get('fala') and 'texto' in res: res = _com_mais(dict(res, de=c['fala']['quem']), c.get('mais'), (c['doc'].get('dados') or {}).get('biblia'))   # de quem é a resposta (o balão do app é dele) + quem mais respondeu à mesma fala
        try: responde(c['doc'], 'feito', json.dumps(res, ensure_ascii=False), tok); n += 1; log('conversa do PC respondida: %s' % c['doc'].get('_id'))
        except urllib.error.HTTPError as e:
            if e.code >= 500: log('conversa do PC (responder, tenta de novo): %s' % e); fica.append(c)
            else: log('conversa do PC RECUSADA pela nuvem (%s): %s — não adianta tentar de novo' % (e, c['doc'].get('_id')))   # 4xx não muda repetindo
        except Exception as e: log('conversa do PC (responder, tenta de novo): %s' % str(e)[:200]); fica.append(c)
    json.dump(fica, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    return n


def laco(CX, ff, log=print):
    """roda para sempre (thread do plantão): a cada AVISO (sem relógio) faz a volta — a conversa, a Central, a presença, os pedidos. Cada linha também vai para
    caixa/ponte.log (as sessões que chegam ao PC leem o que aconteceu; o arquivo fica curto: só as últimas 200 linhas)"""
    base = log
    def log(t):
        base(t)
        try:
            f = os.path.join(CX, 'ponte.log'); L = (open(f, encoding='utf-8').read().splitlines()[-199:] if os.path.exists(f) else []) + [time.strftime('%d/%m %H:%M:%S ') + t]
            open(f, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        except Exception: pass
    log('ponte da Stella ligada'); _SINAL['log'] = log   # o erro do sinal da conversa também vai ao ponte.log
    threading.Thread(target=_tela, args=(CX, log), daemon=True).start()   # a leitura inteira das provas é uma só, ao ligar, e ao lado
    threading.Thread(target=aquece, args=(CX, log), daemon=True).start()   # LIGA QUENTE: a primeira mensagem não paga o intelecto e a memória
    threading.Thread(target=olhos_atende, args=(log,), daemon=True).start()   # O CORPO DOS OLHOS (15/12): os gestos da sessão do Argus no PC (olho.py)
    # O CÓDIGO NOVO (14/12, uma atualização só): chega pelo PLANTÃO, que religa quando um módulo da Stella mudou E ninguém está
    # trabalhando nem conversando (plantao.atualiza_argus) — o recarregar no meio da volta saiu (14:13: quebrou uma conversa em curso)
    try: retoma_curso(CX, ff, log)   # o que este PC pegou e não terminou antes de religar
    except Exception as e: log('pedidos em curso (segue): %s' % str(e)[:200])
    while True:
        ACORDA.clear(); ciclo(CX, ff, log)
        ACORDA.wait()   # DORME ATÉ UM AVISO (dono 21/12 18:59 "Precisa ser por lógica"; 19:57 "pode continuar"): a escuta (um pedido novo, a sala do
        # corpo que acabou, a escuta que caiu ou foi recusada — o crachá renova), o plantão (o estado mudou, a cabeça falou, um controle) — sem os 3/15 s


def olhos_atende(log=print):
    """os aparelhos dos olhos moram neste processo: a sessão do Argus no PC e os olhos dela pedem gestos pela pasta (maos/olho.py)"""
    try:
        sys.path[:0] = [casa.maos(), casa.robo('argus', 'motor'), casa.kit()]; import aparelho
        aparelho.atende_pasta(log)
    except Exception as e: log('os aparelhos dos olhos (sem o canal dos olhos): %s' % str(e)[:160])


def _tela(CX, log):
    """a Central: o boletim, o caderno e o material, quando mudam (aula_ao_vivo.conta_tela)"""
    try: sys.path.insert(0, casa.escola()); import aula_ao_vivo; aula_ao_vivo.conta_tela(CX, log)
    except Exception as e: log('a tela da Central (segue): %s' % str(e)[:200])


def aquece(CX, log=print):
    """A PONTE LIGA QUENTE (mesa 14/12 12:18–12:29: a 1ª mensagem depois de religar levava 14–16 s antes de pensar — o intelecto ligando e o
    mapa das fichas sendo lido do zero): ao ligar, o intelecto, o mapa das fichas, os casos do Argus e a sessão quente do Haiku já ficam prontos, ao lado."""
    t = time.time()
    try:
        import vigia; ap = vigia._aprende(CX)
        if ap: ap._mapa_fichas(); ap.casos('argus'); [ap._mapa_licoes(r) for r in casa.mesa('dono')]   # e as respostas de quem está na mesa (25/12: a 1ª fala pagava o mapa de cada um)
        import escada
        if escada.plano_livre(): escada._sessao('haiku')   # a sessão quente do Haiku pelo plano já abre (0b): a 1ª pergunta não paga a partida
        import bibliotecaria as b_; b_.estudou('oi')   # e as aulas, lidas uma vez pelo leitor dela: a 1ª busca da Stella não paga a leitura de todas
        B = _biblia(); B._historias(); B._versiculos()   # e a Bíblia da Elia: a 1ª história do dia não paga a leitura das aulas e dos versículos
        log('a ponte está quente (o intelecto, a memória, o Haiku pelo plano e a Bíblia prontos) em %.1f s' % (time.time() - t))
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
    _tela(CX, log)   # DEPOIS de atender quem chamou (dono 27/12 01:41: a mensagem dele esperava esta conta à porta)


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
