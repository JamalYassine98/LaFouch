# PONTE DA STELLA (Fila 124, dono 04/12 00:24–00:39; Central fatia 2, 05/12): conta à Central o estado do PC (stellaMaquinas/pc) e
# atende os pedidos da MÁQUINA (pausar, retomar, religar — o mesmo que o menu do escudinho). E o celular pede VOZES pela Central (stellaPedidos, acao voz_gera / voz_ensina);
# esta ponte, dentro do plantão do PC, pega os pedidos do robô com o CRACHÁ do PC (stellaPasse onde:pc — contrato da NUVEM 04/12 00:35,
# sem chave guardada: a prova de quem é vem do login do dono no gcloud do Windows), põe cada um na CAIXA LOCAL (o mesmo caminho do
# VOZ.bat: o Qwen grava 8 tomadas com a voz do robô → a régua mede → fica a melhor; ensinar = regua/aprende.py), espera o resultado
# e responde no pedido (estado feito|falhou + resposta JSON ≤ 2000) — o áudio vai para o Storage de teste stellaVozes/{robo}/{pedido}.mp3.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, json, time, glob, shutil, subprocess, urllib.request, urllib.error, urllib.parse
PROJ, REG = 'lafouch-teste', 'southamerica-east1'
FS = 'https://firestore.googleapis.com/v1/projects/%s/databases/(default)/documents' % PROJ
CHAVE_PUB = 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU'   # a chave PÚBLICA de web do projeto de teste (a mesma do app, src/97-nuvem.js NV_T)
BALDE = 'lafouch-teste.firebasestorage.app'
ROBOS_COM_VOZ = {'argus': ('qwen-argus-1/argus.wav', '¿Podés leer la frase acá frente a mí, sin esfuerzo?')}   # a voz aprovada e o que ela diz
_TOK = {}


def _http(metodo, url, corpo=None, tok=None, cab=None, cru=None):
    h = {'Content-Type': 'application/json'}; h.update(cab or {})
    if tok: h['Authorization'] = 'Bearer ' + tok
    dados = cru if cru is not None else (json.dumps(corpo).encode() if corpo is not None else None)
    r = urllib.request.Request(url, data=dados, headers=h, method=metodo)
    with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b'{}')


def cracha(robo):
    t = _TOK.get(robo)
    if t and t['ate'] > time.time() + 120: return t['id']
    sa = 'stella-pc@%s.iam.gserviceaccount.com' % PROJ; aud = 'https://%s-%s.cloudfunctions.net/stellaPasse' % (REG, PROJ)
    # o cmd.exe do Windows escreve na página de código dele (não UTF-8) e reclama da pasta do Ubuntu (UNC): roda a partir do C:
    # e lê os bytes sem quebrar; a prova é a linha que começa com eyJ (o próprio token)
    import re
    r = subprocess.run(['cmd.exe', '/c', 'gcloud', 'auth', 'print-identity-token', '--impersonate-service-account=' + sa, '--audiences=' + aud, '--include-email'],
                       capture_output=True, timeout=120, cwd='/mnt/c')
    m = re.search(rb'eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+', r.stdout)
    if not m: raise RuntimeError('o gcloud do Windows não deu a prova: ' + (r.stderr or r.stdout).decode('cp850', 'replace').strip()[-200:])
    prova = m.group(0).decode()
    p = _http('POST', aud, {'robo': robo, 'token': prova})
    s = _http('POST', 'https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=' + CHAVE_PUB, {'token': p['token'], 'returnSecureToken': True})
    _TOK[robo] = {'id': s['idToken'], 'ate': time.time() + 3300}
    return s['idToken']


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
            if f.get('acao') in ACOES_DA_PONTE: f['_nome'] = doc['name']; f['_id'] = doc['name'].rsplit('/', 1)[1]; out.append(f)
    return out


def responde(doc, estado, resposta, tok):
    w = {'update': {'name': doc['_nome'], 'fields': {'estado': {'stringValue': estado}, **({'resposta': {'stringValue': resposta[:2000]}} if resposta is not None else {})}},
         'updateMask': {'fieldPaths': ['estado'] + (['resposta'] if resposta is not None else [])},
         'updateTransforms': [{'fieldPath': 'respondido', 'setToServerValue': 'REQUEST_TIME'}]}
    _http('POST', FS.rsplit('/documents', 1)[0] + '/documents:commit', {'writes': [w]}, tok)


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
    return {'por': ROBO_DA_MAQUINA,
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
    chave = json.dumps([c['fazendo'] and c['fazendo']['o_que'], c['pausado'], s['situacao'], s['online'], s['etapa']], ensure_ascii=False)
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
ACOES_CONVERSA = ('conversa',)   # o dono fala com o robô na Sala dele ou na Mesa de reunião, sem código (dono 05/12 15:41)
ACOES_DA_PONTE = ('voz_gera', 'voz_ensina') + ACOES_MAQUINA + ACOES_CONVERSA


# MESA · CHAMAR (dono 19:47, work/esbocos/mesa-compartilhada/CHAMAR.md): o dono abre a mesa e marca quem vem → o sala_entra traz
# 'chama' → o Argus toca o PORTEIRO da Mesa (uma tarefa na nuvem do Claude) pela API oficial; o porteiro acorda a campainha de cada
# sessão marcada. O endereço de disparo e a chave do porteiro moram só no PC (variáveis ARGUS_PORTEIRO_URL e ARGUS_PORTEIRO_CHAVE do
# Windows, que o WSLENV traz ao Ubuntu — regra 22: nunca no projeto; o dono recria o porteiro e só troca as duas, o código não muda).
# Abrir a mesa É a autorização do dono para acordar quem ele marcou (regra 23).
API_DISPARO = re.compile(r'^https://api\.anthropic\.com/v1/claude_code/routines/trig_[A-Za-z0-9]+/fire$')
SESSOES_DA_MESA = ('ESBOCO', 'APP', 'NUVEM', 'SITE', 'PC', 'IDEIAS', 'RETRATOS')   # as das regras (firestore.rules chama.hasOnly), menos o ARGUS: ele já está aqui


def toca_porteiro(nomes, chave=None, url=None):
    """um toque no porteiro com 'chama: ESBOCO, APP' → devolve o endereço da sessão que o porteiro abriu"""
    chave = chave or os.environ.get('ARGUS_PORTEIRO_CHAVE', '').strip()
    url = url or os.environ.get('ARGUS_PORTEIRO_URL', '').strip()
    if not chave: raise RuntimeError('sem a chave do porteiro no PC (ARGUS_PORTEIRO_CHAVE)')
    if not API_DISPARO.match(url): raise RuntimeError('sem o endereço de disparo do porteiro no PC (ARGUS_PORTEIRO_URL)')
    r = _http('POST', url, {'text': 'chama: ' + ', '.join(nomes)}, chave,
              {'anthropic-beta': 'experimental-cc-routine-2026-04-01', 'anthropic-version': '2023-06-01', 'User-Agent': 'LaFouch-Argus/1.0'})
    return r.get('claude_code_session_url') or r.get('claude_code_session_id') or 'tocou'


def chama_sessoes(pasta, cod, chama, toca=None):
    """um toque por sala: quem já foi chamado nesta sala não é chamado de novo (o pedido pode chegar duas vezes); nomes fora da lista saem"""
    nomes = [n for n in SESSOES_DA_MESA if n in {str(x).strip().upper() for x in (chama or [])}]
    if not nomes: return None
    reg = os.path.join(pasta, 'porteiro.json')
    try: r = json.load(open(reg, encoding='utf-8'))
    except Exception: r = {}
    ja = set(r.get('chamou', [])) if r.get('codigo') == cod else set()
    novos = [n for n in nomes if n not in ja]
    if not novos: return 'já chamados: ' + ', '.join(nomes)
    try: onde = (toca or toca_porteiro)(novos)
    except Exception as e: return 'não tocou: %s' % str(e)[:200]
    json.dump({'codigo': cod, 'chamou': sorted(ja | set(novos)), 'quando': time.time(), 'sessao': onde}, open(reg, 'w', encoding='utf-8'), ensure_ascii=False)
    return 'tocou: ' + ', '.join(novos)


def atende(CX, doc, liga=None, toca=None):
    """um pedido da máquina vindo da Central → a caixa do PC; devolve a resposta (JSON) para o celular."""
    a, pausa = doc.get('acao'), os.path.join(CX, 'pausa.json')
    if a == 'sala_entra':   # um vigia só por sala: a batida dele (de 1 em 1 s) diz se já está lá
        d = doc.get('dados') or {}; cod, vence = str(d.get('codigo', '')), float(d.get('vence') or 0)
        if not (cod.isdigit() and len(cod) == 6) or vence <= time.time(): raise ValueError('sala_entra sem código válido ou já vencida')
        pasta = os.path.join(CX, 'sala'); os.makedirs(pasta, exist_ok=True); bat = os.path.join(pasta, 'vigia.json')
        porteiro = chama_sessoes(pasta, cod, d.get('chama'), toca)   # o porteiro toca mesmo com o vigia já na sala (o dono pode marcar mais gente)
        extra = {'porteiro': porteiro} if porteiro else {}
        try: b = json.load(open(bat, encoding='utf-8'))
        except Exception: b = {}
        if b.get('codigo') == cod and time.time() - b.get('batida', 0) < 15: return json.dumps({'vigia': 'já estava', **extra}, ensure_ascii=False)
        json.dump({'codigo': cod, 'batida': time.time()}, open(bat, 'w'))
        if liga: liga(cod, vence, CX)
        else:
            import vigia; vigia.liga(cod, vence, CX)
        return json.dumps({'vigia': 'ligado', **extra}, ensure_ascii=False)
    if a == 'pausar':
        json.dump({'desde': int(time.time()), 'ate': None, 'por': 'dono (Central)'}, open(pausa, 'w', encoding='utf-8')); return json.dumps({'pausado': True})
    if a == 'retomar':
        if os.path.exists(pausa): os.remove(pausa)
        return json.dumps({'pausado': False})
    if a == 'religar':
        pid = 'religar-central-' + str(doc.get('_id', int(time.time())))
        json.dump({'id': pid, 'religar': True, 'pedido_por': 'dono (Central)'}, open(os.path.join(CX, 'pedidos', pid + '.json'), 'w', encoding='utf-8'))
        return json.dumps({'religar': True})
    raise ValueError('a ponte não faz "%s" pela máquina' % a)


def caixa_local(CX, p, espera=1500):
    json.dump(p, open(os.path.join(CX, 'pedidos', p['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    r = os.path.join(CX, 'resultados', p['id'], 'resultado.json'); t = time.time()
    while not os.path.exists(r):
        if time.time() - t > espera: raise RuntimeError('o plantão não terminou %s em %d min' % (p['id'], espera // 60))
        time.sleep(5)
    time.sleep(2); return json.load(open(r, encoding='utf-8')).get('voz') or {}


def acabamento(ff, ent, sai):
    """o acabamento da ferramenta (geracao/prosodia.py) só com o ffmpeg: −19 LUFS e pico 0,5, sem o 'auto level' do limitador"""
    g = 0.0
    for _ in range(4):
        subprocess.run([ff, '-loglevel', 'error', '-y', '-i', ent, '-af', 'acompressor=threshold=-24dB:ratio=3:attack=5:release=80,volume=%.2fdB,alimiter=limit=0.50:level=0' % g, sai], check=True)
        m = subprocess.run([ff, '-i', sai, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True).stderr.decode('utf-8', 'replace')
        L = float(m.rsplit('I:', 1)[1].split('LUFS')[0])
        if abs(L + 19) < 0.3: break
        g += -19 - L


def gera(CX, doc, tok, robo, ff):
    d = doc.get('dados') or {}; frase = (d.get('frase') or '').strip()[:300]
    if robo not in ROBOS_COM_VOZ: raise RuntimeError('a voz de %s ainda não foi escolhida' % robo)
    ref, txt = ROBOS_COM_VOZ[robo]; pid = 'stella-' + doc['_id']
    os.makedirs(os.path.join(CX, 'voz', pid), exist_ok=True); shutil.copy(os.path.join(CX, 'voz', ref), os.path.join(CX, 'voz', pid, 'voz.wav'))
    g = caixa_local(CX, {'id': pid, 'setor': 'voz', 'desenho': {'frase': frase, 'lingua': 'Spanish', 'voz_fixa': {'audio': 'voz.wav', 'texto': txt}, 'tomadas': 8, 'semente': int(time.time()) % 1000}})
    tom = [f['arquivo'] for f in g.get('falas', []) if f.get('ok')]
    if not tom: raise RuntimeError('o Qwen não gravou')
    rid = pid + '-regua'; os.makedirs(os.path.join(CX, 'voz', rid), exist_ok=True)
    for a in tom: shutil.copy(os.path.join(CX, 'resultados', pid, a), os.path.join(CX, 'voz', rid, a))
    r = caixa_local(CX, {'id': rid, 'setor': 'voz', 'audios': [{'arquivo': a, 'texto': frase, 'lingua': 'es', 'voz': robo} for a in tom]})
    fs = r.get('falas', [])
    for f in fs: f['p'] = [x for x in f.get('problemas', []) if not x.startswith('acabamento')]
    fs.sort(key=lambda f: (len(f['p']), -(f.get('natural') or 0))); m = fs[0]
    wav = os.path.join(CX, 'resultados', pid, m['arquivo']); mp3 = os.path.join(CX, 'resultados', pid, 'ESCOLHIDA.mp3')
    # o acabamento da ferramenta (−19 LUFS, pico 0,5) e o mp3 para o celular
    fin = os.path.join(CX, 'resultados', pid, 'ESCOLHIDA.wav'); acabamento(ff, wav, fin)
    subprocess.run([ff, '-loglevel', 'error', '-y', '-i', fin, '-b:a', '128k', mp3], check=True)
    cam = 'stellaVozes/%s/%s.mp3' % (robo, doc['_id'])
    _http('POST', 'https://firebasestorage.googleapis.com/v0/b/%s/o?uploadType=media&name=%s' % (BALDE, urllib.parse.quote(cam, safe='')),
          tok=tok, cab={'Content-Type': 'audio/mpeg'}, cru=open(mp3, 'rb').read())
    json.dump({'robo': robo, 'frase': frase, 'wav': fin}, open(os.path.join(CX, 'resultados', pid, 'ponte.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    import re
    pals = [w for w in re.findall(r"[\wáéíóúñü]+", frase, re.I)]
    return json.dumps({'audio': cam, 'natural': m.get('natural'), 'semelhanca': m.get('semelhanca'), 'problemas': m['p'][:6], 'palavras': pals[:40], 'estudo': doc['_id'], 'frase': frase}, ensure_ascii=False)


def ensina(CX, doc):
    d = doc.get('dados') or {}; j = os.path.join(CX, 'resultados', 'stella-' + str(d.get('estudo', '')), 'ponte.json')
    if not os.path.exists(j): raise RuntimeError('não achei a voz %s' % d.get('estudo'))
    pj = json.load(open(j, encoding='utf-8'))
    r = caixa_local(CX, {'id': 'ensina-stella-' + doc['_id'], 'setor': 'voz', 'ensina': {'arquivo': pj['wav'], 'texto': pj['frase'], 'lingua': 'es',
        'fala': 'bom' if d.get('fala') in ('boa', 'bom') else 'ruim', 'palavras': {p: 'ruim' for p in (d.get('palavras') or [])}, 'motivo': d.get('motivo', '')}})
    a = r.get('aprendeu') or {}; o = a.get('ouvido') or {}
    return json.dumps({'aprendeu': list((a.get('escolha') or {}).keys()), 'ouvido': 'ligado' if o.get('ativo') else 'dormindo', 'ruins': o.get('palavras_ruins'), 'boas': o.get('palavras_boas')}, ensure_ascii=False)


# A CONVERSA sem código (dono 05/12 15:41: "prepare tudo para eu interagir com ele na mesa de reunião e no escritório dele"): o app
# cria stellaPedidos {para: <robô>, acao: 'conversa', dados: {texto ≤ 500, lugar: 'sala' | 'mesa'}}; a ponte responde pela STELLA no
# jeito do robô (a ficha dele, onde está, a conversa recente de cada lugar guardada na caixa) e devolve {texto, degrau}. Com conversa
# acontecendo a ponte olha a cada 3 s (por 2 min); parada, a cada 15 s (as leituras da nuvem de teste ficam no grátis).
CONVERSANDO = [0.0]
def espera(): return 3 if time.time() < CONVERSANDO[0] else 15


def conversa(CX, doc, robo, pensa=None):
    d = doc.get('dados') or {}; texto = str(d.get('texto') or '')[:500]; lugar = d.get('lugar') if d.get('lugar') in ('sala', 'mesa') else 'sala'
    if not texto.strip(): raise ValueError('conversa sem texto')
    CONVERSANDO[0] = time.time() + 120
    pasta = os.path.join(CX, 'conversa', robo); os.makedirs(pasta, exist_ok=True); arq = os.path.join(pasta, lugar + '.jsonl')
    try: hist = [json.loads(l) for l in open(arq, encoding='utf-8').read().splitlines()[-12:] if l.strip()]
    except FileNotFoundError: hist = []
    if pensa is None:
        sys.path.insert(0, casa.robo(robo, 'motor')); import pede_stella
        pensa = lambda m, h: pede_stella.conversa(m, None, (), h, lugar=lugar)
    try: r = pensa(texto, hist + [{'de': 'dono', 'texto': texto}])
    except Exception as e: r = {'texto': None, 'degrau': None, 'caminho': ['%s: %s' % (type(e).__name__, e)]}
    fala = r.get('texto') or 'Senhor, não consegui pensar agora. Tento de novo na próxima mensagem.'
    with open(arq, 'a', encoding='utf-8') as f:
        agora = time.strftime('%Y-%m-%dT%H:%M:%S')
        f.write(json.dumps({'em': agora, 'de': 'dono', 'texto': texto}, ensure_ascii=False) + '\n')
        f.write(json.dumps({'em': agora, 'de': robo, 'texto': fala, 'degrau': r.get('degrau'), 'caminho': r.get('caminho')}, ensure_ascii=False) + '\n')
    return json.dumps({'texto': fala, 'degrau': r.get('degrau')}, ensure_ascii=False)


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
    log('ponte da Stella ligada')
    while True:
        try:   # a ponte se atualiza sozinha (o plantão traz o Argus novo a cada 5 min): cada volta usa o código de agora
            import importlib, ponte_stella as P; guarda = P._TOK; importlib.reload(P); P._TOK.update(guarda)   # o crachá continua (não pede um novo a cada volta)
            if P.ciclo is not ciclo: P.ciclo(CX, ff, log); time.sleep(P.espera()); continue
        except Exception as e: log('ponte (recarregar): %s' % str(e)[:200])
        ciclo(CX, ff, log); time.sleep(espera())


def ciclo(CX, ff, log):
    try: conta_maquina(CX, log)   # a Central sabe o que o PC faz (fatia 2)
    except Exception as e: log('Central (segue): %s' % str(e)[:200])
    if True:
        for robo in ROBOS_COM_VOZ:
            try:
                tok = cracha(robo)
                for doc in novos(robo, tok):
                    responde(doc, 'recebido', None, tok); log('ponte: %s %s' % (doc['acao'], doc['_id']))
                    try:
                        res = (atende(CX, doc) if doc['acao'] in ACOES_MAQUINA else conversa(CX, doc, robo) if doc['acao'] in ACOES_CONVERSA else
                               gera(CX, doc, cracha(robo), robo, ff) if doc['acao'] == 'voz_gera' else ensina(CX, doc))
                        responde(doc, 'feito', res, cracha(robo))
                    except Exception as e:
                        responde(doc, 'falhou', json.dumps({'erro': str(e)[:300]}, ensure_ascii=False), cracha(robo)); log('ponte falhou: %s' % e)
            except Exception as e: log('ponte (segue): %s' % str(e)[:200])
