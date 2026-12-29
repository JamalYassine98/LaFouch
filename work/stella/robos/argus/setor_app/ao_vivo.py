import urllib.parse, sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · TESTE AO VIVO NO CELULAR (Fila 123, aprovado pelo dono 03/12 17:39): a sessão fala com o LaFouch Teste do dono pela SALA da
# nuvem de testes. Contrato num lugar só: work/esbocos/teste-ao-vivo/COMO-FAZER.md, "O CONTRATO DA SALA".
#   o dono abre Ajustes › "Testar com o Claude" → código de 6 números (1 h) → manda na conversa
#   a sessão:  python3 work/stella/robos/argus/setor_app/ao_vivo.py <código> [roteiro.json | -]       (- = ordens pela entrada, uma por linha)
# A sessão nunca guarda chave (regra 22): entra pela função salaEntra(código), que devolve um login curto só daquela sala.
# O app só obedece ao VOCABULÁRIO fechado; aqui ele é conferido ANTES de mandar (ordem fora dele nunca sai da sessão).
# Quem compara continua sendo o Argus da sessão (motor/compara.py): o celular só junta as peças e, quando pedido, a foto.
import os, sys, json, re, time, urllib.request, urllib.error
R = casa.raiz()

PROJETO = 'lafouch-teste'      # SÓ o projeto de teste: a loja real nunca tem salas
REGIAO = 'southamerica-east1'
VOCABULARIO = {                # o mesmo do condutor do app (src/nucleo/teste-ao-vivo.js); campos obrigatórios e opcionais
    'aba': ({'aba': int}, {}),   # qual aba de baixo (0…); 'n' é só o número da ordem (a regra da nuvem o exige igual ao nome)
    'view': ({'id': str}, {}), 'toca': ({'nome': str}, {'k': int}), 'rola': ({'y': (int, float)}, {}),
    'digita': ({'campo': str, 'texto': str}, {}), 'espera': ({'ms': int}, {}), 'coleta': ({'modo': str}, {}), 'foto': ({}, {}),
    'fim': ({'total': int, 'difs': int}, {}),
    # os dois lugares (dono 09/12 18:35): sem a vez a sessão testa à vontade no cômodo dela (a réplica; não vale como prova); a tela do
    # dono é de UM olho por vez e quem a dá é o DONO (v680) — 'puxa' = PEDIR a vez: ele vê "Posso ir até a sua tela? · Pode ›" e a ordem responde
    # ok=False na hora; mande puxa de novo depois — ok=True só com o sim dele e a tela livre. SEMPRE mande puxa antes de uma sequência na
    # tela de verdade (ele pode tirar você a qualquer hora: sem a vez as ordens vão à réplica). 'solta' = devolver ao terminar
    'puxa': ({}, {}), 'solta': ({}, {}),
    # o pacote dos últimos minutos do gravador de bordo, do CÔMODO desta sessão (Fila 144 + gravador parte 2, dono 08/12); a resposta
    # traz 'diagnostico' (o texto do pacote) — o __main__ o guarda em work/relatorios/ e o lê com tools/relatorios.py pacote
    'diagnostico': ({}, {}),
    # A SUA TELA AO VIVO (aprovada pelo dono 13/12 15:25/16:16, work/esbocos/tela-ao-vivo): 'olhar' = o Android pede a permissão do dono
    # (a cada vez) e o celular passa a gravar a tela em vídeo (o anel de 20 s) e a subir um quadro a cada mudança (no máximo 1/s, sempre
    # o mesmo arquivo: a resposta traz onde — 'foto'), por 10 min a cada pedido; 'video' = os últimos 20 s em MP4. Não toca nada e não
    # precisa da vez. Ler: SalaNuvem.baixa. Sem o app novo (o APK com o LfTela): erro 'precisa do app novo'.
    'olhar': ({}, {}), 'video': ({}, {}),
}
BALDE = PROJETO + '.firebasestorage.app'   # as fotos da sala (o Storage do teste)
ESPERA_MAX = 10000             # ms, o maior "espera" que o app aceita


def chave_web_teste():
    """a chave PÚBLICA de web do projeto de teste (a mesma que o app usa, src/nucleo/canal.js): no Python ela mora num lugar só, a casa
    da Stella (casa.CHAVE_PUBLICA) — antes era lida do canal.js pelo git, e o corpo do Argus na nuvem (sem git nem src/) caía ao entrar
    na mesa (registro de 09/12: FileNotFoundError: 'git')"""
    return casa.CHAVE_PUBLICA[PROJETO]


def confere(o):
    """A ordem cabe no vocabulário? Devolve o motivo da recusa (ou '' se cabe). Nada fora dele chega ao celular."""
    if not isinstance(o, dict) or o.get('faz') not in VOCABULARIO: return 'fora do vocabulário'
    obr, opc = VOCABULARIO[o['faz']]
    for k, t in obr.items():
        if not isinstance(o.get(k), t) or isinstance(o.get(k), bool): return 'falta %s' % k
    for k in o:
        if k not in obr and k not in opc and k != 'faz': return 'campo estranho: %s' % k
    if o['faz'] == 'espera' and not 0 <= o['ms'] <= ESPERA_MAX: return 'espera acima de %d ms' % ESPERA_MAX
    if o['faz'] == 'coleta' and o['modo'] != 'retrato': return 'coleta só "retrato"'
    return ''


def _n(n): return '%04d' % n   # ordens/0001, 0002… em ordem


# ── o TRANSPORTE: a sala de verdade (Firestore REST do lafouch-teste) ou a de memória (provas, com um aparelho de mentira) ──
def _val(v):
    if isinstance(v, bool): return {'booleanValue': v}
    if isinstance(v, int): return {'integerValue': str(v)}
    if isinstance(v, float): return {'doubleValue': v}
    if isinstance(v, str): return {'stringValue': v}
    if v is None: return {'nullValue': None}
    if isinstance(v, list): return {'arrayValue': {'values': [_val(x) for x in v]}}
    return {'mapValue': {'fields': {k: _val(x) for k, x in v.items()}}}
def _py(v):
    k, x = next(iter(v.items()))
    if k == 'integerValue': return int(x)
    if k == 'arrayValue': return [_py(y) for y in x.get('values', [])]
    if k == 'mapValue': return {a: _py(b) for a, b in x.get('fields', {}).items()}
    if k == 'nullValue': return None
    return x


PORTAS = os.environ.get('MESA_PORTAS', os.path.join(os.path.expanduser('~'), '.mesa'))   # nesta máquina, FORA do projeto (vence em 1 h)


def _arq_porta(sessao): return os.path.join(PORTAS, '%s.json' % sessao)


def guarda_porta(codigo, sessao, j):
    os.makedirs(PORTAS, mode=0o700, exist_ok=True); f = _arq_porta(sessao)
    fd = os.open(f + '.novo', os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as o: json.dump({'codigo': str(codigo), 'porta': j}, o)
    os.replace(f + '.novo', f)


def porta_guardada(codigo, sessao):
    """a porta que o aparelho desta sessão já abriu nesta sala, se ainda vale (mesma sala, não vencida); senão None."""
    try: d = json.load(open(_arq_porta(sessao)))
    except Exception: return None
    j = d.get('porta') or {}
    # a MESA SEM PRAZO (dono 06/12 23:40): a porta vale enquanto a sala viver — com o 'renova' (o crachá de renovar do login), ela
    # serve depois da 1ª hora; sem ele, só enquanto o token de entrada (1 h) ainda serve
    ok = j.get('renova') or j.get('vence', 0) / 1000.0 > time.time() + 30
    return j if d.get('codigo') == str(codigo) and ok else None


def partes(texto, n=500):
    """o texto em pedaços de até n letras, cortados no fim de uma frase (ou de uma palavra, se a frase for maior que n)."""
    texto, saida = (texto or '').strip(), []
    while len(texto) > n:
        corte = max(texto.rfind(x, 0, n) for x in ('. ', '? ', '! ', ': ', '\n'))
        corte = corte + 1 if corte > n // 3 else (texto.rfind(' ', 0, n) if texto.rfind(' ', 0, n) > 0 else n)
        if texto[:corte].count('```') % 2:   # o corte cairia DENTRO de um bloco ``` (o Copiar quebraria): corta antes do bloco
            ini = texto.rfind('```', 0, corte)
            corte = ini if ini > 0 else corte
        saida.append(texto[:corte].strip()); texto = texto[corte:].strip()
    return saida + ([texto] if texto else [])


class SalaNuvem:
    """A sala no Firestore do teste. base = o endereço do Firestore (o emulador: http://127.0.0.1:8080)."""
    def __init__(self, codigo, base='https://firestore.googleapis.com', funcoes=None, sessao=casa.SESSAO):
        # Fila 125 (dono 04/12 01:14): cada sessão entra na MESMA sala com o próprio login e a própria fila (ordens/<SESSÃO>-0001)
        self.codigo, self.base, self.sessao = codigo, base.rstrip('/'), sessao
        self.funcoes = funcoes or 'https://%s-%s.cloudfunctions.net' % (REGIAO, PROJETO)
        self.token, self.vence, self.renova, self.tok_vence = None, 0, None, 0
    def _renova(self):
        """o login do Firebase vence em 1 h; a mesa não (dono 06/12 23:40). Antes de vencer, troca pelo crachá de renovar."""
        base = os.environ.get('SALA_TOKEN', 'https://securetoken.googleapis.com').rstrip('/')
        r = urllib.request.Request('%s/v1/token?key=%s' % (base, chave_web_teste()), data=urllib.parse.urlencode({'grant_type': 'refresh_token', 'refresh_token': self.renova}).encode(),
                                   headers={'Content-Type': 'application/x-www-form-urlencoded'}, method='POST')
        try: t = json.load(urllib.request.urlopen(r, timeout=20))
        except urllib.error.HTTPError as e: raise SystemExit('sala: o crachá não renovou (%d)' % e.code)
        self.token, self.renova, self.tok_vence = t['id_token'], t.get('refresh_token', self.renova), time.time() + int(t.get('expires_in', 3600))
    def _pede(self, metodo, url, corpo=None, auth=True):
        if auth and self.renova and time.time() > self.tok_vence - 300: self._renova()
        h = {'Content-Type': 'application/json'}
        if auth and self.token: h['Authorization'] = 'Bearer ' + self.token
        r = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo is not None else None, headers=h, method=metodo)
        try: return json.load(urllib.request.urlopen(r, timeout=20))
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            raise SystemExit('sala: %s %s → %d %s' % (metodo, url.split('/documents/')[-1], e.code, e.read()[:200]))
    def _doc(self, caminho): return '%s/v1/projects/%s/databases/(default)/documents/salas/%s%s' % (self.base, PROJETO, self.codigo, caminho)
    def entra(self, guarda=False):
        """salaEntra (03/12 18:21): 200 {ok, sala, vence (ms), uid, token} · 403 {motivo:'codigo'} · 429 {motivo:'bloqueado'}.
        O token é de login PERSONALIZADO: troca-se pelo de uso no login do Firebase com a chave pública de web do teste.
        UM CRACHÁ POR SESSÃO (Reunião parte 2): cada salaEntra abre uma geração nova e derruba a anterior — então, se o aparelho da
        sessão já entrou nesta sala (porta guardada nesta máquina), as ordens usam a MESMA porta; guarda=True = quem entra primeiro guarda."""
        j = porta_guardada(self.codigo, self.sessao); daqui = bool(j)
        if not j:
            r = urllib.request.Request(self.funcoes + '/salaEntra', data=json.dumps({'codigo': self.codigo, 'sessao': self.sessao}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
            try: j = json.load(urllib.request.urlopen(r, timeout=20))
            except urllib.error.HTTPError as e:
                try: m = json.loads(e.read()).get('motivo', '')
                except Exception: m = ''
                raise SystemExit('a sala não abriu: %s' % {'codigo': 'código errado, vencido ou já em uso', 'bloqueado': 'muitos códigos errados — espere 10 min', 'so-teste': 'isso só existe no projeto de teste', 'sessao': 'sessão fora da lista'}.get(m, 'erro %d' % e.code))
            if guarda: guarda_porta(self.codigo, self.sessao, j)
        auth = os.environ.get('SALA_AUTH', 'https://identitytoolkit.googleapis.com')   # o emulador: http://127.0.0.1:9099/identitytoolkit.googleapis.com
        if j.get('renova'):   # a porta já tem o crachá de renovar (entrou há mais de 1 h, ou outra máquina dela): renova em vez de entrar
            self.renova = j['renova']; self._renova()
        else:
            t = self._pede('POST', '%s/v1/accounts:signInWithCustomToken?key=%s' % (auth.rstrip('/'), chave_web_teste()), {'token': j['token'], 'returnSecureToken': True}, auth=False)
            self.token, self.renova, self.tok_vence = t['idToken'], t.get('refreshToken'), time.time() + int(t.get('expiresIn', 3600))
            if self.renova and (guarda or daqui): j = dict(j, renova=self.renova); guarda_porta(self.codigo, self.sessao, j)   # a porta desta máquina ganha o renovar
        self.vence = j.get('vence', 0) / 1000.0
        self.porta = j   # a resposta da porta (o crachá desta geração): o aparelho do Argus entra com ELA, sem abrir outra geração
        # a faxina da mesa (f128, dono 22:02) passa para a sala nova as ordens SEM resposta da anterior com o mesmo nome
        # <SESSÃO>-nnnn: a numeração desta sessão continua depois da maior que já existe (nunca colide com uma ordem passada)
        # AS ORDENS DESTA SESSÃO, PERGUNTADAS PELO NOME (29/12 01:20: a lista inteira vinha só com as 300 primeiras da sala — as de ARGUS e
        # CLAUDINHO —, a de um olho não aparecia, a numeração dele recomeçava do 1 e a ordem era recusada: "409, já existe"). A sala dura dias:
        # pergunta-se só os NOMES <SESSÃO>-nnnn (sem o conteúdo), na ordem do banco, e a numeração continua depois do maior
        raiz = self._doc('').split('/v1/', 1)[1]; nome = lambda fim: {'referenceValue': '%s/ordens/%s-%s' % (raiz, self.sessao, fim)}
        campo = {'fieldPath': '__name__'}
        q = {'structuredQuery': {'from': [{'collectionId': 'ordens'}], 'select': {'fields': [campo]},
             'where': {'compositeFilter': {'op': 'AND', 'filters': [{'fieldFilter': {'field': campo, 'op': 'GREATER_THAN_OR_EQUAL', 'value': nome('0')}},
                                                                     {'fieldFilter': {'field': campo, 'op': 'LESS_THAN', 'value': nome(':')}}]}}}}
        ns = [int(m.group(1)) for x in (self._pede('POST', self._doc('') + ':runQuery', q) or []) if isinstance(x, dict) and x.get('document')
              for m in [re.match(re.escape(self.sessao) + r'-(\d+)$', x['document']['name'].rsplit('/', 1)[-1])] if m]
        self.inicio = max(ns) if ns else 0
    inicio = 0
    def sala(self):
        j = self._pede('GET', self._doc(''))
        return {k: _py(v) for k, v in (j or {}).get('fields', {}).items()}
    def _id(self, n): return '%s-%s' % (self.sessao, _n(n))
    def manda(self, n, ordem):   # a ordem nasce com 'criada' = hora do servidor (a regra exige; o celular cumpre na ordem de chegada)
        f = dict(ordem, n=n); nome = self._doc('/ordens/' + self._id(n)).split('/v1/', 1)[1]
        self._pede('POST', self._doc('').split('/documents/')[0] + '/documents:commit', {'writes': [{'update': {'name': nome, 'fields': {k: _val(v) for k, v in f.items()}},
            'currentDocument': {'exists': False}, 'updateTransforms': [{'fieldPath': 'criada', 'setToServerValue': 'REQUEST_TIME'}]}]})
    def fala(self, texto):   # balão no celular (Fale com o Claude), com o nome da sessão
        # TEXTO LONGO VAI INTEIRO (dono 06/12 23:12: "o PC não conseguiu terminar o texto dele" — tudo depois da letra 500 sumia): a regra
        # da sala aceita até 500 por balão, então o texto vira balões seguidos, cortados no fim de uma frase, na ordem (hora em ms).
        for i, parte in enumerate(partes(texto)):
            t = time.time() + i / 1000
            self._pede('POST', self._doc('/mensagens'), {'fields': {'de': {'stringValue': 'claude'}, 'sessao': {'stringValue': self.sessao}, 'texto': {'stringValue': parte},
                'em': {'stringValue': time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(t)) + '.%03dZ' % int(t % 1 * 1000)}}})
    def resposta(self, n):
        j = self._pede('GET', self._doc('/respostas/' + self._id(n)))
        return {k: _py(v) for k, v in j['fields'].items()} if j else None
    def baixa(self, caminho, desde=None):
        """uma foto da sala (Storage do teste) com o crachá desta sessão → os bytes (ou None). desde = só se ela foi gravada depois dessa hora
        (s): o quadro NOVO da tela do dono ('olhar') — sem um novo, None."""
        if self.renova and time.time() > self.tok_vence - 300: self._renova()
        u = 'https://firebasestorage.googleapis.com/v0/b/%s/o/%s' % (BALDE, urllib.parse.quote(caminho, safe=''))
        h = {'Authorization': 'Firebase ' + (self.token or '')}
        try:
            if desde is not None:
                m = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=20))
                import calendar
                if calendar.timegm(time.strptime(m.get('updated', '')[:19], '%Y-%m-%dT%H:%M:%S')) < desde: return None
            return urllib.request.urlopen(urllib.request.Request(u + '?alt=media', headers=h), timeout=30).read()
        except (urllib.error.HTTPError, ValueError): return None
    _msgs = None   # a conversa já lida por ESTE objeto: {nome do documento: mensagem}
    JANELA = 600   # s: a folga do relógio (o 'em' de cada fala é a hora de quem a escreveu — o celular e o PC podem diferir)
    def mensagens(self):
        """o chat da sala (Fale com o Claude), em ordem: [{de, sessao, texto, em}] — o vigia e as sessões leem aqui.
        LÊ SÓ O QUE É NOVO (dono 15/12 16:38 "Concordo"): o vigia chama isto a cada segundo e a nuvem cobra por documento lido — reler a
        conversa inteira a cada volta estourava a cota do dia em menos de uma hora de mesa aberta. A 1ª leitura traz a conversa; as
        seguintes pedem só as falas com 'em' depois da última vista menos a folga (JANELA) e juntam pelo NOME do documento (a fala que
        muda — o "pensando…" que vira a 1ª fala, chegou() — troca a anterior, não duplica). Quem chama recebe a lista inteira, como antes."""
        docs = None
        if self._msgs:
            import calendar
            try:
                ult = max(m.get('em', '') for m in self._msgs.values())
                desde = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(calendar.timegm(time.strptime(ult[:19], '%Y-%m-%dT%H:%M:%S')) - self.JANELA))
                r = self._pede('POST', self._doc('') + ':runQuery', {'structuredQuery': {'from': [{'collectionId': 'mensagens'}],
                    'where': {'fieldFilter': {'field': {'fieldPath': 'em'}, 'op': 'GREATER_THAN', 'value': {'stringValue': desde}}}, 'orderBy': [{'field': {'fieldPath': 'em'}}]}})
                docs = [x['document'] for x in (r or []) if isinstance(x, dict) and x.get('document')]
            except ValueError: docs = None   # um 'em' que não é hora: lê tudo, como antes
        if docs is None:
            docs = (self._pede('GET', self._doc('/mensagens?pageSize=300&orderBy=em')) or {}).get('documents', []); self._msgs = {}
        for d in docs: self._msgs[d.get('name', len(self._msgs))] = {k: _py(v) for k, v in d.get('fields', {}).items()}
        return sorted(self._msgs.values(), key=lambda m: m.get('em', ''))


class SalaMemoria:
    """A mesma sala, em memória, para as provas: um aparelho de mentira responde às ordens como o app responderia."""
    inicio = 0
    def __init__(self, codigo, aparelho):
        self.codigo, self.aparelho, self.R, self.estado = codigo, aparelho, {}, 'esperando'
    def entra(self):
        if self.estado != 'esperando': raise SystemExit('a sala não abriu: já em uso')
        self.estado = 'ligada'
    def sala(self): return {'estado': self.estado, 'versao': 'mentira'}
    def manda(self, n, ordem): self.R[n] = self.aparelho(dict(ordem, n=n))
    def resposta(self, n): return self.R.get(n)
    def mensagens(self): return []


# ── a conversa: manda cada ordem, espera a resposta dela, para se o dono parar ──
def roda(sala, roteiro, espera=60, log=print):
    sala.entra(); s = sala.sala()
    log('sala %s ligada · app %s' % (sala.codigo, s.get('versao', '?')))
    feitas, falhas = [], []
    for i, o in enumerate(roteiro, sala.inicio + 1):   # depois das ordens que a faxina passou da mesa anterior
        motivo = confere(o)
        if motivo: falhas.append({'n': i, 'ordem': o, 'erro': motivo}); log('  %02d RECUSADA (%s): %s' % (i, motivo, o)); continue
        sala.manda(i, o); t = time.time(); r = None
        while time.time() - t < espera:
            r = sala.resposta(i)
            if r: break
            if sala.sala().get('estado') == 'parada': log('o dono parou o teste no passo %d' % i); return {'feitas': feitas, 'falhas': falhas, 'parada': i}
            time.sleep(1)
        if not r: falhas.append({'n': i, 'ordem': o, 'erro': 'sem resposta em %d s' % espera}); log('  %02d SEM RESPOSTA: %s' % (i, o)); break
        (feitas if r.get('ok') else falhas).append(dict(r, ordem=o))
        log('  %02d %s %s · tela %s%s' % (i, 'ok ' if r.get('ok') else 'ERRO', o['faz'], r.get('tela', '?'), (' · ' + r['erro']) if r.get('erro') else ''))
    return {'feitas': feitas, 'falhas': falhas}


if __name__ == '__main__':
    a = sys.argv[1:]; ses = casa.SESSAO
    if '--sessao' in a: i = a.index('--sessao'); ses = a[i + 1].upper(); del a[i:i + 2]   # Fila 125: cada sessão com o próprio nome
    if not a or not a[0].isdigit() or len(a[0]) != 6: raise SystemExit('uso: ao_vivo.py <código de 6 números> --sessao <SUA SESSÃO> [roteiro.json | -]')
    sys.argv = [sys.argv[0]] + a
    arq = sys.argv[2] if len(sys.argv) > 2 else None
    roteiro = [json.loads(l) for l in sys.stdin if l.strip()] if arq == '-' else json.load(open(arq)) if arq else [{'faz': 'foto'}]
    r = roda(SalaNuvem(sys.argv[1], base=os.environ.get('SALA_FIRESTORE', 'https://firestore.googleapis.com'), funcoes=os.environ.get('SALA_FUNCOES'), sessao=ses), roteiro)
    for f in r['feitas']:   # o diagnóstico: guardado fora do repositório (work/relatorios/ no .gitignore) e lido na hora
        if f.get('diagnostico'):
            sys.path.insert(0, os.path.join(R, 'tools')); import relatorios
            arq = relatorios.guarda_pacote(f['diagnostico'], '%s-%04d' % (ses, f.get('n', 0)))
            print(relatorios.le_pacote(f['diagnostico'])); print('guardado em', os.path.relpath(arq, R))
    print(json.dumps({'feitas': len(r['feitas']), 'falhas': r['falhas']}, ensure_ascii=False, indent=1))
