import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · AO VIVO da Sala (Sala do Argus parte 2, dono 03/12 15:36): a rodada que o Argus faz aparece no LaFouch Teste.
# Quem LÊ é o app de teste (src/89b-sala-argus-vivo.js, montável work/esbocos/sala-argus-2). Este arquivo é quem ESCREVE,
# num lugar só, com o formato da COFRE (recado 03/12 15:10, ramo nuvem/argus-vivo):
#   Firestore stellaArgus/{app|site|cam} — um documento por frente, sempre substituído, no máximo 1 vez a cada 2 s
#   Storage   stellaArgus/{que}/0-agora.jpg e 0-aprovado.jpg (as fotos do aviso; a foto de cada olho saiu em 16/12: a câmera é só a tela viva)
# Só o crachá do Argus escreve (stellaPasse: o login do Google do PC prova quem é, sem chave no projeto — regra 22); só o dono lê.
# Liga sozinho nas rodadas de verdade (ARGUS_PLANTAO=1, posto pela montagem no PC e na nuvem); provas e testes não escrevem nada.
# ARGUS_AOVIVO=0 desliga. No emulador do Firebase (FIRESTORE_EMULATOR_HOST + FIREBASE_STORAGE_EMULATOR_HOST) não pede crachá.
# Uma queda da nuvem NUNCA derruba a conferência: o ao vivo só fala; se não consegue, cala e tenta de novo no próximo sinal.
import os, io, json, glob, time, base64, shutil, tempfile, threading, contextlib, urllib.request, urllib.error, urllib.parse
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
PROJETO, BUCKET = 'lafouch-teste', 'lafouch-teste.firebasestorage.app'   # só existe no teste (a loja nunca recebe)
SINAL_S = 2.0          # no máximo 1 escrita a cada 2 s (junta os passos)
FOTO_W = 610           # metade do retrato (1221 = 407 × 3): cabe folgado nos 400 KB do Storage
_ULT = {}              # o último estado escrito de cada frente (o selo sai com os números da última fila)
AVISO = 0              # o lugar das fotos do aviso (os olhos são 1…8): a foto do aviso não some quando o olho segue


def ligado():
    return os.environ.get('ARGUS_AOVIVO', '1') != '0' and (os.environ.get('ARGUS_PLANTAO') == '1' or emulador())


def emulador(): return bool(os.environ.get('FIRESTORE_EMULATOR_HOST'))


# ── o crachá (stellaPasse) e o login que ele dá ──────────────────────────────────────────────────────────────────────────────────
_LOGIN = {}


def _post(url, corpo, cab=None, dados=None, metodo='POST', tempo=20):
    q = urllib.request.Request(url, data=dados if dados is not None else json.dumps(corpo).encode(), method=metodo,
                               headers=dict({'Content-Type': 'application/json'}, **(cab or {})))
    with urllib.request.urlopen(q, timeout=tempo) as r: return json.loads(r.read() or b'{}')


def _fingido(claims):   # só no emulador: o emulador aceita um login sem assinatura (nunca vale na nuvem de verdade)
    b = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
    return b({'alg': 'none', 'typ': 'JWT'}) + '.' + b(dict(claims, sub=claims['user_id'], iat=int(time.time()), exp=int(time.time()) + 3600, aud=PROJETO, iss='https://securetoken.google.com/' + PROJETO)) + '.'


def login():
    """O login do Argus: o MESMO crachá da ponte (central/ponte_stella.cracha — a conta do PC mora na casa da Stella desde 12/12; a conta
    antiga deste arquivo não existia mais e o ao vivo não escrevia: mesa 14/12 10:26, "câmera não funciona"). Guardado só na memória."""
    if _LOGIN.get('ate', 0) > time.time() + 120: return _LOGIN['id']
    if emulador():
        _LOGIN.update(id=_fingido({'user_id': 'robo-argus-pc', 'robo': 'argus', 'onde': 'pc', 'ate': int(time.time() * 1000) + 6 * 3600e3}), onde='pc', ate=time.time() + 3000)
        return _LOGIN['id']
    sys.path.insert(0, casa.central()); import ponte_stella
    t = ponte_stella.cracha('argus')
    c = json.loads(base64.urlsafe_b64decode(t.split('.')[1] + '=' * (-len(t.split('.')[1]) % 4)))   # o que o crachá diz (onde: pc ou nuvem)
    _LOGIN.update(id=t, onde=c.get('onde', 'pc'), ate=min(time.time() + 3000, c.get('exp', time.time() + 3000)))
    return t


# ── a escrita (o formato do Firestore REST) ──────────────────────────────────────────────────────────────────────────────────────
def _v(x):
    if x is None: return {'nullValue': None}
    if isinstance(x, bool): return {'booleanValue': x}
    if isinstance(x, int): return {'integerValue': str(x)}
    if isinstance(x, float): return {'doubleValue': x}
    if isinstance(x, dict): return {'mapValue': {'fields': {k: _v(v) for k, v in x.items()}}}
    if isinstance(x, (list, tuple)): return {'arrayValue': {'values': [_v(v) for v in x]}}
    return {'stringValue': str(x)}


def _base_fs():
    h = os.environ.get('FIRESTORE_EMULATOR_HOST')
    return ('http://%s' % h if h else 'https://firestore.googleapis.com') + '/v1/projects/%s/databases/(default)/documents' % PROJETO


def escreve(que, doc):
    """Substitui stellaArgus/{que} pelo doc (o 'quando' é a hora do servidor; o 'onde' é o do crachá)."""
    login(); grava('stellaArgus/' + que, dict(doc, que=que, onde=_LOGIN.get('onde', 'pc')), quando=True)


def le(caminho):
    """Lê um documento da nuvem do teste com o crachá do Argus → {campo: valor} (só textos e números), ou None se não existe."""
    q = urllib.request.Request(_base_fs() + '/' + caminho, headers={'Authorization': 'Bearer ' + login()})
    try:
        with urllib.request.urlopen(q, timeout=20) as r: f = json.loads(r.read() or b'{}').get('fields') or {}
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
    return {k: next(iter(v.values())) for k, v in f.items()}


def grava(caminho, campos, quando=False):
    """Substitui um documento da nuvem do teste com o crachá do Argus (o formato do Firestore REST); quando = o campo 'quando' com a
    hora do servidor (o ao vivo da rodada)."""
    w = {'update': {'name': 'projects/%s/databases/(default)/documents/%s' % (PROJETO, caminho), 'fields': {k: _v(v) for k, v in campos.items()}}}
    if quando: w['updateTransforms'] = [{'fieldPath': 'quando', 'setToServerValue': 'REQUEST_TIME'}]
    _post(_base_fs() + ':commit', {'writes': [w]}, cab={'Authorization': 'Bearer ' + login()})
    if not os.environ.get('FIRESTORE_EMULATOR_HOST'):   # O APP LÊ PELO SINAL (dono 21/12 18:57 "Pode tirar" — a sala lia de 2 em 2 s): o mesmo sinal dos pedidos
        try: sys.path.insert(0, casa.central()); import ponte_stella; ponte_stella.sinal({'para': 'argus'}, ponte_stella.cracha('argus'))
        except Exception: pass   # sem o sinal, o app vê ao abrir a sala de novo — nunca derruba a conferência


def foto(que, n, tipo, jpg):
    """Sobe a foto stellaArgus/{que}/{n}-{tipo}.jpg (sempre o mesmo nome: não acumula)."""
    h = os.environ.get('FIREBASE_STORAGE_EMULATOR_HOST')
    base = ('http://%s' % h if h else 'https://firebasestorage.googleapis.com') + '/v0/b/%s/o' % BUCKET
    cam = 'stellaArgus/%s/%d-%s.jpg' % (que, n, tipo)
    # do jeito do próprio Firebase (multipart: os dados da foto + a foto): só o cabeçalho não leva o tipo (as regras pedem image/jpeg)
    f = 'argusvivo%d' % int(time.time() * 1000)
    corpo = ('--%s\r\nContent-Type: application/json; charset=utf-8\r\n\r\n%s\r\n--%s\r\nContent-Type: image/jpeg\r\n\r\n' % (
        f, json.dumps({'name': cam, 'contentType': 'image/jpeg'}), f)).encode() + jpg + ('\r\n--%s--' % f).encode()
    _post(base + '?name=' + urllib.parse.quote(cam, safe=''), None, dados=corpo,
          cab={'Authorization': 'Firebase ' + login(), 'Content-Type': 'multipart/related; boundary=' + f, 'X-Goog-Upload-Protocol': 'multipart'})
    return cam


def jpeg(png_ou_arquivo, largura=FOTO_W):
    """A foto em JPEG, na largura do ao vivo (até 400 KB): desce a qualidade até caber."""
    from PIL import Image
    im = Image.open(io.BytesIO(png_ou_arquivo) if isinstance(png_ou_arquivo, bytes) else png_ou_arquivo).convert('RGB')
    if im.width > largura: im = im.resize((largura, round(im.height * largura / im.width)))
    for q in (72, 60, 45, 30):
        b = io.BytesIO(); im.save(b, 'JPEG', quality=q); d = b.getvalue()
        if len(d) < 390 * 1024: return d
    return d


# ── o olho: a foto da tela que ele está conferindo (chamado de retrato._abre_tela, o único lugar onde uma tela é aberta) ────────────
def olho_viu(pg, tela):
    """Grava, na pasta da rodada, a foto da tela que este olho acabou de abrir (a tela inteira, no enquadramento do retrato)."""
    for T in _CAM: T.segue(pg)   # a câmera de uma conferência fora da rodada (camera): o vídeo passa para esta tela
    d = os.environ.get('ARGUS_OLHO_DIR')
    if not d or not (ligado() or _CAM): return
    try:
        arq = os.path.join(d, '%d.jpg' % os.getpid())
        if os.path.exists(arq) and time.time() - os.path.getmtime(arq) < SINAL_S: return
        png = pg.screenshot(full_page=True)
        tmp = arq + '.tmp'; open(tmp, 'wb').write(jpeg(png)); os.replace(tmp, arq)
        open(os.path.join(d, '%d.tela' % os.getpid()), 'w', encoding='utf-8').write(tela.get('nome', '') if isinstance(tela, dict) else str(tela))
    except Exception: pass


# ── a rodada: um sinal a cada 2 s enquanto a fila trabalha ───────────────────────────────────────────────────────────────────────
def _tela_do_item(chave):
    """O nome da tela de um item da fila (as chaves levam o id do retrato no 2º lugar)."""
    if len(chave) > 1 and isinstance(chave[1], str):
        p = os.path.join(A, 'retratos', 'app', chave[1] + '.json')
        if os.path.exists(p): return json.load(open(p, encoding='utf-8')).get('tela', chave[1])
        return chave[1]
    return str(chave[0])


def _achado(r):
    """O primeiro problema que um item achou (texto, caixa) ou None. Resultados em lista: cada linha é um achado."""
    x = r.get('resultado') if r.get('ok') else None
    if not isinstance(x, list) or not x: return None
    a = x[0]
    if isinstance(a, (list, tuple)):
        txt = ' '.join(str(p) for p in a[:2] if p is not None)
        cx = a[4] if len(a) > 4 and isinstance(a[4], (list, tuple)) and len(a[4]) == 4 else None
        return txt[:500], cx
    return str(a)[:500], None


def zona(cx, imagem):
    """A ZONA TRACEJADA NO LUGAR EXATO DE UMA FOTO (dono 15/12 01:34, o print: a caixa amarela fora do lugar — a zona era medida no
    retrato, com 3 px por px fixos, e desenhada na foto de agora, de outro tamanho): a caixa vem em px da página (a largura do aparelho do
    dono); cada foto da página inteira tem a sua escala (a largura dela ÷ a da página). → {t, h, l, r} em % DAQUELA foto, ou None."""
    if not cx: return None
    try:
        from PIL import Image
        sys.path.insert(0, os.path.join(A, 'motor')); import aparelhos
        W, H = Image.open(imagem).size; k = W / float(aparelhos.FAIXA[aparelhos.DONO][0])
    except Exception: return None
    return {'t': round(100 * cx[1] * k / H, 2), 'h': round(100 * cx[3] * k / H, 2), 'l': round(100 * cx[0] * k / W, 2), 'r': round(100 - 100 * (cx[0] + cx[2]) * k / W, 2)}


class Sinal:
    """O ao vivo de UMA fila (fila.roda): lê o que a fila já grava na pasta da rodada (progresso, olhos, itens) e escreve na nuvem."""
    def __init__(self, que, rodada, pasta, chaves, n0=1):
        self.que, self.rodada, self.d, self.chaves, self.n0 = que, str(rodada)[:40], pasta, chaves, n0   # n0 = a câmera do 1º olho (a rodada: 1)
        self.t0 = time.time(); self.para = threading.Event(); self.ult = None; self.aviso = None; self.erro = None
        self.th = threading.Thread(target=self._laco, daemon=True)

    def comeca(self): self.th.start(); return self

    def fim(self):
        self.para.set(); self.th.join(timeout=30); self._uma()   # o último estado sempre vai

    def _laco(self):
        while not self.para.wait(SINAL_S): self._uma()

    def _olhos(self):
        L = []
        for i, f in enumerate(sorted(glob.glob(os.path.join(self.d, 'olhos', '*.json')), key=lambda f: int(os.path.basename(f).split('.')[0])), self.n0):
            try: o = json.load(open(f))
            except Exception: continue
            pid = os.path.basename(f).split('.')[0]; ch = o.get('item')
            L.append({'n': i, 'pid': pid, 'tela': _tela_do_item(ch) if ch else '', 'estado': 'conf' if ch else 'livre', 'feitos': [], 'fila': []})
        return L[:8]

    def _uma(self):
        try:
            itens = {}
            for f in glob.glob(os.path.join(self.d, 'itens', '*.json')):
                try: x = json.load(open(f))
                except Exception: continue
                if json.dumps(x.get('chave'), ensure_ascii=False) in self.chaves: itens[f] = x
            olhos = self._olhos(); por_pid = {o['pid']: o for o in olhos}
            achados = [(x, _achado(x)) for x in sorted(itens.values(), key=lambda x: x.get('segundos', 0))]
            achados = [(x, a) for x, a in achados if a]
            # o aviso: o último achado, com a foto de agora (a do olho que achou) e a aprovada (o retrato), a zona no lugar exato
            if achados and (self.aviso is None or self.aviso['_chave'] != achados[-1][0]['chave']):
                x, (txt, cx) = achados[-1]; pid = str(x.get('olho')); o = por_pid.get(pid)
                av = {'_chave': x['chave'], 'olho': o['n'] if o else 0, 'tela': _tela_do_item(x['chave']), 'texto': txt, 'fotos': {}, 'zona': None}
                agora = os.path.join(self.d, 'olhos', '%s.jpg' % pid)
                if os.path.exists(agora):
                    av['fotos']['agora'] = foto(self.que, AVISO, 'agora', open(agora, 'rb').read()); av['zona'] = zona(cx, agora)   # a zona na foto de AGORA
                ap = os.path.join(A, 'retratos', 'app', '%s_escuro.jpg' % x['chave'][1]) if len(x['chave']) > 1 else ''
                if ap and os.path.exists(ap):
                    av['fotos']['aprovado'] = foto(self.que, AVISO, 'aprovado', jpeg(ap)); av['zona_aprovado'] = zona(cx, ap)   # e na do retrato
                self.aviso = av
            if self.aviso:
                for o in olhos:
                    if o['n'] == self.aviso['olho'] and o['tela'] == self.aviso['tela']: o['estado'] = 'at'   # o olho está na tela do aviso
            doc = {'rodada': self.rodada, 'feitas': len(itens), 'total': len(self.chaves), 'avisos': len(achados),
                   'toques': sum(1 for x in itens.values() if x.get('chave', [''])[0] == 'toques'), 'seg': int(time.time() - self.t0),
                   'olhos': [{k: v for k, v in o.items() if k != 'pid'} for o in olhos],
                   'aviso': {k: v for k, v in self.aviso.items() if k != '_chave'} if self.aviso else None, 'selo': None}
            chave = json.dumps({k: v for k, v in doc.items() if k != 'seg'}, sort_keys=True, ensure_ascii=False)
            if chave != self.ult or int(time.time() - self.t0) % 30 < SINAL_S:   # mudou, ou o sinal de vida a cada 30 s
                escreve(self.que, doc); self.ult = chave
            _ULT[self.que] = doc
            self.erro = None
        except Exception as e:   # a nuvem caiu: tenta no próximo sinal; diz uma vez no registro da rodada (nunca derruba a conferência)
            e = '%s: %s' % (type(e).__name__, str(e)[:200])
            if e != self.erro: print('ao vivo da Sala: não escreveu (%s) — tenta de novo a cada %d s' % (e, SINAL_S), flush=True)
            self.erro = e


def selo(que, rodada, res):
    """O fim da porta: o selo (dado ou não) no documento da frente."""
    if not ligado(): return
    try:
        u = _ULT.get(que, {'feitas': 0, 'total': 0, 'toques': 0, 'avisos': 0, 'aviso': None})
        escreve(que, {'rodada': str(rodada)[:40], 'feitas': u['feitas'], 'total': u['total'], 'toques': u['toques'], 'avisos': u['avisos'], 'aviso': u['aviso'],
                      'seg': int(60 * res.get('minutos', 0)), 'olhos': [], 'selo': {'dado': bool(res.get('selo')), 'commit': str(res.get('commit', ''))[:12], 'resumo': str(res.get('resumo', ''))[:120]}})
    except Exception: pass


# ── A CÂMERA DE UMA CONFERÊNCIA FORA DA RODADA (dono 14/12 09:45–09:52: "por que eu não posso ver ele conferir a tela? Na câmera") ───────
# A conferência que um olho faz no APARELHO DELE (maos/aparelho.confere — a ferramenta confere_tela, a conversa e a sessão do Argus no PC)
# aparece no escritório como a da rodada: o MESMO Sinal (o olho conferindo aquela tela, a foto, o aviso no fim), filmada pelo Transmissor
# DO APARELHO DELE (o mesmo vídeo de antes e de depois da conferência: um corpo só, pacote de 15/12). Uma câmera por vez.
_CAM = []     # o Transmissor da conferência que está rodando (olho_viu o aponta para cada tela aberta; vive o mantém respondendo)
_VIVE = {}    # a última volta do Transmissor (no máximo uma por segundo)


def vive():
    """Chamado enquanto o tempo da conferência anda (abrir.anda): a câmera responde a quem pede o vídeo e liga/desliga a filmagem."""
    if not _CAM or time.time() - _VIVE.get('t', 0) < 1: return
    _VIVE['t'] = time.time()
    try: _CAM[0].volta()
    except Exception as e:
        if str(e)[:80] != _VIVE.get('erro'): _VIVE['erro'] = str(e)[:80]; print('câmera da conferência: %s' % str(e)[:160], flush=True)


def olha(pg, D, olho='RETRATOS'):
    """O OLHO APONTA O ERRO (dono 14/12 10:34 "só falta o ponteiro dele"; 15/12 01:34: "o olho mostrando onde está o erro", aprovado 01/12:
    "o olho fica parado na tela do defeito"): o olho aprovado (o ponteiro dos olhos, 08/12 — src/nucleo/teste-ao-vivo.js, __tvOlho.confere)
    LÊ a tela, passa por cada diferença piscando e FICA na primeira (a aba continua aberta como a tela do olho). Sempre — com ou sem
    alguém olhando: quem abrir a câmera depois encontra o olho parado no defeito. A aba está no tempo de mentira da foto: o tempo anda aqui
    em passos curtos de verdade, para o olho andar como anda no celular."""
    cx = [list(d[4]) for d in (D or []) if len(d) > 4 and isinstance(d[4], (list, tuple)) and len(d[4]) == 4][:6]
    if not pg.evaluate("([q,c])=>{if(!(window.__tvOlho&&__tvOlho.confere))return 0;window.__argusOlhou=0;__tvOlho.confere(q,c.concat(c.slice(0,1))).then(()=>{window.__argusOlhou=1});return 1}", [olho, cx]): return
    for _ in range(400):   # no máximo ~20 s
        if pg.evaluate("()=>{if(window.__argusTempo)__argusTempo.avanca(50);return window.__argusOlhou}"): break
        vive(); pg.wait_for_timeout(50)
    pg.wait_for_timeout(600)   # o último pisco aparece no vídeo


@contextlib.contextmanager
def camera(retrato, olho='RETRATOS', T=None, que='app', log=print):
    """A conferência de UMA tela (o retrato) fora da rodada, ao vivo no escritório: o olho aparece conferindo aquela tela e o vídeo do
    aparelho dele (T, o Transmissor dele) segue cada aba que a conferência abre. Devolve fim(diferenças) — o resultado vira o aviso, como na
    rodada. Desligado (ARGUS_AOVIVO=0) ou sem a nuvem: a conferência segue igual, só não aparece."""
    if os.environ.get('ARGUS_AOVIVO', '1') == '0' or _CAM: yield (lambda D: None); return
    d = tempfile.mkdtemp(prefix='argus-confere-'); chave = ['tela', retrato['id']]; pid = os.getpid(); t0 = time.time()
    os.makedirs(os.path.join(d, 'olhos')); os.makedirs(os.path.join(d, 'itens'))
    json.dump({'item': chave}, open(os.path.join(d, 'olhos', '%d.json' % pid), 'w'))
    antes = os.environ.get('ARGUS_OLHO_DIR'); os.environ['ARGUS_OLHO_DIR'] = os.path.join(d, 'olhos')
    S = Sinal(que, 'conversa ' + time.strftime('%H:%M'), d, {json.dumps(chave, ensure_ascii=False)}, n0=_n_do_olho(olho)).comeca()
    if T is not None: _CAM.append(T)
    def fim(D):
        json.dump({'chave': chave, 'ok': True, 'resultado': [[str(p[0]), str(p[1]), None, None, list(p[4]) if len(p) > 4 and p[4] else None] for p in (D or [])],   # a caixa = a zona do aviso
                   'olho': pid, 'segundos': time.time() - t0}, open(os.path.join(d, 'itens', '1.json'), 'w'), ensure_ascii=False)
    try: yield fim
    finally:
        if T in _CAM: _CAM.remove(T)
        if antes is None: os.environ.pop('ARGUS_OLHO_DIR', None)
        else: os.environ['ARGUS_OLHO_DIR'] = antes
        def acaba(): S.fim(); shutil.rmtree(d, ignore_errors=True)   # o último estado (o aviso) vai ao lado: a resposta ao dono não espera a nuvem
        threading.Thread(target=acaba, daemon=True).start()


def _n_do_olho(olho):
    """a câmera do olho na sala do app (SA_NOMES, src/89a-sala-argus.js: TRACO, OBRA, VITRINE, COFRE, OFICINA, RETRATOS, ARAUTO, ATALHO) — 1 a 8"""
    L = casa.OLHOS_TODOS
    return L.index(olho) + 1 if olho in L else 1
