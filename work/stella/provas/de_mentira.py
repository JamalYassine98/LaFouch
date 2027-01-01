"""O MUNDO DE MENTIRA, onde toda prova roda: um PC numa pasta que some no fim, uma nuvem na memória, nenhuma chave e nenhuma internet. Nada do que uma prova faz chega ao senhor, rode ela aqui ou no PC dele.

    from de_mentira import caso, fim          a primeira linha de toda prova, antes de qualquer módulo da Stella

    caso(o que é certo, saiu certo?, o que veio)      uma linha: ok, ou FALHA e o que veio
    achado(o mesmo)                                   um defeito do código que já se conhece: aparece sempre, e não conta como quebrado agora
    fim()                                             "RESULTADO: 12/12", e o código de saída: é o que o roda.py lê
    so_no_pc(por quê)                                 a que precisa do PC, da nuvem ou da placa diz isso, e sai sem falhar
    sync_playwright = o_navegador()                   a que abre o navegador: o desta máquina; sem ele, sai do mesmo jeito

    memoria_nova() → outro PC e outra nuvem, vazios
    APP = nuvem_do_app()                              os pedidos do app, na memória: APP.pede('conversa', {…}) põe um, APP.docs diz como ele ficou
    na_hora(módulo, …)                                o que o módulo faria ao lado, noutra linha, acontece na hora

O que ela finge (um motor, as mãos, o app), troca no módulo que o faz de verdade. O livro do gasto, na memória: livro_das_cotas.LivroNaMemoria."""
import atexit, io, itertools, json, os, pathlib, re, shutil, socket, sys, tempfile, threading, time, types, urllib.error, urllib.parse

PASTA = tempfile.mkdtemp(prefix='prova-'); atexit.register(shutil.rmtree, PASTA, True)


def pasta(): return tempfile.mkdtemp(dir=PASTA)      # uma pasta nova, só desta prova


# ── O PC, SEM CHAVE NENHUMA ─────────────────────────────────────────────────────────────────────

os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', os.path.join(os.path.expanduser('~'), '.cache', 'ms-playwright'))      # (a casa muda; o navegador continua onde está)
for k in [k for k in os.environ if re.match(r'(STELLA|ARGUS|CLAUDE|ANTHROPIC|GROQ|MESA|LF|ESTUDO)_|.*(_KEY|_TOKEN|_PROXY)$', k, re.I)]: del os.environ[k]
os.environ['PATH'] = os.pathsep.join(p for p in os.environ.get('PATH', '').split(os.pathsep) if not p.startswith(('/mnt/', '/usr/lib/wsl')))      # no PC dele: nem os programas do Windows, nem a placa de vídeo
os.environ.update(HOME=PASTA, USERPROFILE=PASTA, TMPDIR=PASTA, STELLA_PC=os.path.join(PASTA, 'pc'), LF_PC=os.path.join(PASTA, 'lafouch')); tempfile.tempdir = PASTA


# ── SEM INTERNET ────────────────────────────────────────────────────────────────────────────────

_AQUI = ('localhost', '127.0.0.1', '::1')
_liga, _acha = socket.socket.connect, socket.getaddrinfo


def _so_com_ela_mesma(s, onde):
    """só um servidor que a própria prova abriu, numa porta sorteada (acima de 30.000): as fixas são as do PC dele, o Intelecto, a voz e o navegador"""
    if not isinstance(onde, tuple) or onde[0] in _AQUI and onde[1] > 30000: return _liga(s, onde)
    raise OSError('sem internet: isto é uma prova (%s:%s)' % onde[:2])


def _so_daqui(quem, *a, **k):
    if quem in (None, '', *_AQUI): return _acha(quem, *a, **k)
    raise socket.gaierror('sem internet: isto é uma prova (%s)' % quem)


socket.socket.connect, socket.getaddrinfo = _so_com_ela_mesma, _so_daqui


# ── A NUVEM DOS CADERNOS ─────────────────────────────────────────────────────────────────────────

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import casa  # a casa da Stella: o endereço de tudo
import guarda


class Nuvem:
    """como a de verdade (guarda_nuvem.Firestore): cada página guarda a HORA em que mudou, diz as horas sem o que está escrito, e só aceita gravar por cima da página que foi lida. fora = True: sem internet"""
    _HORA = itertools.count(1)
    def __init__(self): self.docs, self.h, self.fora, self.escritas, self.lidas = {}, {}, False, 0, 0
    def _de_pe(self):
        if self.fora: raise OSError('sem internet')
    def le(self, col, doc): self._de_pe(); self.lidas += 1; return list(self.docs[(col, doc)]) if (col, doc) in self.docs else guarda.NAO_EXISTE
    def horas(self, col, docs): self._de_pe(); return [self.h.get((col, d)) for d in docs]
    def grava(self, col, doc, linhas, se=None):
        self._de_pe(); k = (col, doc)
        if se and self.h.get(k) != se: raise guarda.OutroGravou('%s/%s' % k)
        self.docs[k] = list(linhas); self.escritas += 1; self.h[k] = 'hora-%d' % next(self._HORA); return self.h[k]


NUVEM = guarda.NUVEM = Nuvem()


def memoria_nova():
    """outro PC e outra nuvem, vazios: a memória recomeça do nada → a caixa dele"""
    import cadernos, conversa, guarda_nuvem
    os.environ['STELLA_PC'] = pasta(); guarda.NUVEM = NUVEM; NUVEM.docs, NUVEM.h, NUVEM.fora = {}, {}, False; guarda._VISTO.clear(); guarda_nuvem.NA_NUVEM.clear(); cadernos.PASTA = conversa.PASTA = None
    return casa.pc_central()


# ── A NUVEM DO APP ───────────────────────────────────────────────────────────────────────────────

class NuvemDoApp:
    """o escritório, por onde o app e o PC se falam: cada documento tem a sua versão, e só muda quem leu a última; o pedido já respondido não muda mais. docs = como cada um está · vivo = o canal ao vivo ·
    subiu = os arquivos · fora = True: sem internet"""
    def __init__(self): self.docs, self.versao, self.vivo, self.subiu, self.chamadas, self.fora, self._n = {}, {}, {}, [], [], False, itertools.count(1)

    def pede(self, acao, dados=None, de='dono', para='argus', id_=None):
        """um pedido novo, como o app o deixa → o nome dele"""
        id_ = id_ or 'pedido-%d' % next(self._n); self.docs['stellaPedidos/' + id_] = {'para': para, 'acao': acao, 'dados': dados or {}, 'estado': 'novo', **({'de': de} if de else {})}; self.versao['stellaPedidos/' + id_] = 'v%d' % next(self._n); return id_

    def pedido(self, id_):
        """como o pedido está, com a resposta já aberta"""
        d = self.docs['stellaPedidos/' + id_]; return dict(d, resposta=json.loads(d['resposta'])) if d.get('resposta') else d

    def chama(self, metodo, url, corpo=None, robo=None, cab=None, cru=None, prazo=60):
        import valores
        if self.fora: raise OSError('sem internet')
        self.chamadas.append((metodo, url, robo))
        if 'firebasestorage' in url: self.subiu.append((metodo, urllib.parse.unquote(url), cab, cru)); return {}
        if url.endswith(':runQuery'):
            q = corpo['structuredQuery']; quer = {f['fieldFilter']['field']['fieldPath']: valores.da_nuvem(f['fieldFilter']['value']) for f in q['where']['compositeFilter']['filters']}
            return [{'document': {'name': 'projects/p/databases/(default)/documents/' + k, 'fields': valores.campos(d), 'updateTime': self.versao[k]}} for k, d in self.docs.items() if k.startswith(q['from'][0]['collectionId'] + '/') and all(d.get(c) == v for c, v in quer.items())] or [{}]
        if metodo == 'GET':
            k = url.split('/documents/', 1)[1]
            if k not in self.docs: raise urllib.error.HTTPError(url, 404, 'não existe', {}, io.BytesIO(b'{}'))
            return {'name': k, 'fields': valores.campos(self.docs[k])}
        return {'writeResults': [self._grava(w) for w in corpo['writes']]}

    def _grava(self, w):
        import valores
        k = w['update']['name'].split('/documents/', 1)[1]; novo = valores.do_documento(w['update'], str); antes = self.docs.get(k); se = w.get('currentDocument') or {}
        nega = lambda codigo: urllib.error.HTTPError(k, codigo, 'recusado', {}, io.BytesIO(b'{}'))
        if 'updateTime' in se and se['updateTime'] != self.versao.get(k): raise nega(412)
        if se.get('exists') is False and antes is not None: raise nega(409)
        if antes and antes.get('estado') in ('feito', 'falhou'): raise nega(403)
        horas = {x['fieldPath']: '2027-01-01T12:00:%02dZ' % (next(self._n) % 60) for x in w.get('updateTransforms') or []}
        self.docs[k] = dict((antes or {}) if 'updateMask' in w else {}, **novo, **horas); self.versao[k] = 'v%d' % next(self._n); return {'transformResults': [{'timestampValue': h} for h in horas.values()]}

    def ao_vivo(self, lugar, valor=None, robo='argus', prazo=10):
        if self.fora: raise OSError('sem internet')
        if valor is None: return self.vivo.get(lugar)
        self.vivo[lugar] = valor; return valor


def nuvem_do_app():
    """a caixa de pedidos do app, vazia, no lugar da de verdade → ela"""
    import cracha; N = NuvemDoApp(); cracha.chama, cracha.ao_vivo, cracha.de, cracha.passe = N.chama, N.ao_vivo, lambda robo, projeto=None: 'crachá de ' + robo, lambda robo: 'passe de ' + robo; return N


def na_hora(*modulos):
    """o que estes módulos fariam ao lado, noutra linha, acontece na hora, em ordem: o caso vê o que saiu sem esperar"""
    class Linha:
        def __init__(self, target, args=(), kwargs=None, daemon=None): self.start = lambda: target(*args, **(kwargs or {}))
        def join(self, *a): pass
        def is_alive(self): return False
    for m in modulos: m.threading = types.SimpleNamespace(**dict(vars(threading), Thread=Linha))


def espera(o_que, prazo=10):
    """o que acontece noutra linha de verdade: até acontecer (→ True), ou desiste"""
    fim_ = time.time() + prazo
    while not o_que() and time.time() < fim_: time.sleep(0.005)
    return bool(o_que())


# ── O QUE ELA DIZ ────────────────────────────────────────────────────────────────────────────────

_CASOS = []


def caso(nome, certo, veio=''):
    _CASOS.append(bool(certo)); print(('ok     ' if certo else 'FALHA  ') + nome + (' · veio: %s' % str(veio)[:900] if not certo and veio != '' else ''), flush=True); return bool(certo)


def achado(nome, certo, veio=''):
    """UM DEFEITO DO CÓDIGO que já se conhece: aparece sempre, e não conta como algo que se quebrou agora. Consertado, ele diz: aí vira um caso"""
    print(('CONSERTADO  ' if certo else 'ACHADO ') + nome + (' (troque o achado por um caso)' if certo else ' · veio: %s' % str(veio)[:900] if veio != '' else ''), flush=True)


def fim():
    """acaba aqui, sem esperar pelo que ficou ao lado (um relógio do código, marcado para daqui a duas horas)"""
    print('RESULTADO: %d/%d' % (sum(_CASOS), len(_CASOS)), flush=True); sys.stderr.flush(); shutil.rmtree(PASTA, True); os._exit(not (_CASOS and all(_CASOS)))
def so_no_pc(porque): print('SÓ NO PC: %s' % porque, flush=True); sys.exit(0)


def o_navegador():
    """→ sync_playwright, se o navegador abre nesta máquina; senão, a prova diz isso, e sai sem falhar"""
    try: import sim; from playwright.sync_api import sync_playwright
    except ImportError as e: so_no_pc('não há navegador nesta máquina (%s)' % e)
    with sync_playwright() as pw: ha = os.path.exists(sim.EXE or pw.chromium.executable_path)
    return sync_playwright if ha else so_no_pc('não há navegador nesta máquina')
