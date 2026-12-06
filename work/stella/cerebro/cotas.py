# A TRAVA DAS COTAS (aprovada pelo dono 06/12 00:12; esboço work/esbocos/cotas/ESBOCO.md; vem da escada oficial de 05/12 23:43).
# UM CADERNO SÓ, na nuvem de testes (Firestore lafouch-teste, stellaCotas/<período>), somado por quem gasta — o PC e o Argus da nuvem —
# com "incremento" (duas máquinas somando juntas não se atropelam). SEM cópia no PC (dono 00:11: "um único caderno, assim NUNCA erra";
# sem internet não há o que gastar). UMA tabela só (aqui): os robôs só perguntam pode() antes e anotam gastou() depois.
#   80% → um aviso (Pendência na Central Stella, linhas do ARGUS — ele cuida das máquinas, 03/12 06:27), uma vez por período · 100% → urgente + o degrau fecha.
# Sem acesso ao caderno: o que se paga ou tem cota contada FECHA (na dúvida, não gasta); o Groq segue, porque a régua é dele mesmo.
# Prova: work/stella/provas/prova_cotas.py
import time, datetime

# a TABELA: limite, período e o que acontece em 100% (o texto entra no aviso). 'regua' = o próprio serviço diz quanto sobra.
TABELA = {
    'claude_usd':        {'nome': 'crédito do Claude', 'limite': 10.0, 'periodo': 'credito', 'unid': 'US$', 'fecha': 'os degraus pagos ficam de fora até recarregar'},
    'groq':              {'nome': 'Groq', 'limite': None, 'periodo': 'dia', 'regua': True, 'fecha': 'o Groq volta amanhã'},
    'cloudrun_vcpu_s':   {'nome': 'Argus na nuvem (processador)', 'limite': 240000, 'periodo': 'mes', 'unid': 'vCPU-s', 'fecha': 'o Argus da nuvem não liga até o dia 1'},
    'cloudrun_gib_s':    {'nome': 'Argus na nuvem (memória)', 'limite': 450000, 'periodo': 'mes', 'unid': 'GiB-s', 'fecha': 'o Argus da nuvem não liga até o dia 1'},
    'cloudbuild_min':    {'nome': 'subir imagens', 'limite': 120, 'periodo': 'dia', 'unid': 'min', 'fecha': 'a imagem sobe amanhã'},
    'testlab_fisico_min': {'nome': 'Test Lab (aparelho real)', 'limite': 30, 'periodo': 'dia', 'unid': 'min', 'fecha': 'fica para amanhã'},
    'testlab_virtual_min': {'nome': 'Test Lab (aparelho simulado)', 'limite': 60, 'periodo': 'dia', 'unid': 'min', 'fecha': 'fica para amanhã'},
    'imagens_gb':        {'nome': 'depósito de imagens', 'limite': 0.5, 'periodo': 'estado', 'unid': 'GB', 'fecha': 'a imagem nova não sobe'},
}
AVISO, FECHA = 0.8, 1.0


def periodo(cota, agora=None):
    """a página do caderno onde a cota conta: o dia, o mês, o crédito (até recarregar) ou o estado (o tamanho de agora)."""
    t = TABELA[cota]['periodo']; d = datetime.datetime.utcfromtimestamp(agora or time.time())
    return {'dia': d.strftime('%Y-%m-%d'), 'mes': d.strftime('%Y-%m'), 'credito': 'credito', 'estado': 'estado'}[t]


class CadernoMemoria:
    """o mesmo caderno, em memória (as provas). A nuvem de verdade é o CadernoNuvem, com a mesma cara."""
    def __init__(self): self.pag, self.pend, self.fora = {}, {}, False
    def le(self, pag):
        if self.fora: raise IOError('sem acesso ao caderno')
        return dict(self.pag.get(pag, {}))
    def soma(self, pag, campo, valor):
        if self.fora: raise IOError('sem acesso ao caderno')
        p = self.pag.setdefault(pag, {}); p[campo] = p.get(campo, 0) + valor
    def poe(self, pag, campo, valor):
        if self.fora: raise IOError('sem acesso ao caderno')
        self.pag.setdefault(pag, {})[campo] = valor
    def pendencia(self, id_, doc):   # o mesmo id = a mesma pendência (uma vez por período): escrever de novo não duplica
        if self.fora: raise IOError('sem acesso ao caderno')
        self.pend.setdefault(id_, doc)
    def poe_pendencia(self, id_, doc):   # a pendência que MUDA (o caso do gravador: a contagem sobe) — substitui
        if self.fora: raise IOError('sem acesso ao caderno')
        self.pend[id_] = doc


class CadernoNuvem:
    """stellaCotas/<página> no Firestore do teste, com o crachá de quem gasta (token() → o idToken: PC = stellaPasse onde:pc;
    nuvem = stellaPasse onde:nuvem). A soma é um incremento do próprio Firestore; a pendência nasce com id fixo e 'só se não existe'."""
    FS = 'https://firestore.googleapis.com/v1/projects/lafouch-teste/databases/(default)/documents'
    def __init__(self, token): self.token = token
    def _http(self, metodo, url, corpo=None):
        import json, urllib.request
        r = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo is not None else None, method=metodo,
                                   headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + self.token()})
        with urllib.request.urlopen(r, timeout=20) as x: return json.loads(x.read() or b'{}')
    def _commit(self, w):
        try: self._http('POST', self.FS.rsplit('/documents', 1)[0] + '/documents:commit', {'writes': [w]})
        except Exception as e:
            if getattr(e, 'code', 0) == 409 or 'ALREADY_EXISTS' in str(getattr(e, 'read', lambda: b'')()): return   # a pendência já existia
            raise
    def _nome(self, col, id_): return self.FS.split('/v1/', 1)[1] + '/%s/%s' % (col, id_)
    def le(self, pag):
        import urllib.error
        try: j = self._http('GET', self.FS + '/stellaCotas/' + pag)
        except urllib.error.HTTPError as e:
            if e.code == 404: return {}
            raise
        return {k: float(v.get('doubleValue', v.get('integerValue', 0))) if ('doubleValue' in v or 'integerValue' in v) else v.get('booleanValue', v.get('stringValue'))
                for k, v in j.get('fields', {}).items()}
    def soma(self, pag, campo, valor):
        self._commit({'transform': {'document': self._nome('stellaCotas', pag), 'fieldTransforms': [{'fieldPath': campo, 'increment': {'doubleValue': float(valor)}}]}})
    def poe(self, pag, campo, valor):
        v = {'booleanValue': valor} if isinstance(valor, bool) else {'doubleValue': float(valor)} if isinstance(valor, (int, float)) else {'stringValue': str(valor)}
        self._commit({'update': {'name': self._nome('stellaCotas', pag), 'fields': {campo: v}}, 'updateMask': {'fieldPaths': [campo]}})
    def pendencia(self, id_, doc):
        f = {k: ({'booleanValue': v} if isinstance(v, bool) else {'stringValue': str(v)}) for k, v in doc.items()}
        self._commit({'update': {'name': self._nome('stellaPendencias', id_), 'fields': f}, 'currentDocument': {'exists': False},
                      'updateTransforms': [{'fieldPath': 'em', 'setToServerValue': 'REQUEST_TIME'}]})
    def poe_pendencia(self, id_, doc):   # o caso do gravador (a contagem sobe): o mesmo documento, substituído
        f = {k: ({'booleanValue': v} if isinstance(v, bool) else {'stringValue': str(v)}) for k, v in doc.items()}
        self._commit({'update': {'name': self._nome('stellaPendencias', id_), 'fields': f},
                      'updateTransforms': [{'fieldPath': 'em', 'setToServerValue': 'REQUEST_TIME'}]})


_CADERNO = [None]
def usar(caderno): _CADERNO[0] = caderno
def _cad():
    if _CADERNO[0] is None: raise IOError('o caderno das cotas não foi ligado nesta máquina')
    return _CADERNO[0]


def _avisa(cota, usado, limite, pag):
    """a Pendência da Central (uma por nível e período: o id fixo não deixa repetir). 80% = atenção, 100% = urgente."""
    t = TABELA[cota]; nivel = 100 if usado >= limite * FECHA else 80 if usado >= limite * AVISO else 0
    if not nivel: return
    num = lambda x: ('%.2f' % x).replace('.', ',') if isinstance(x, float) and x < 100 else '{:,}'.format(int(x)).replace(',', '.')
    quanto = '%s de %s %s' % (num(usado), num(limite), t.get('unid', '')) if limite else ''
    texto = ('Cota de %s em %d%%' % (t['nome'], nivel)) if nivel == 80 else ('Cota de %s acabou' % t['nome'])
    sub = quanto + (' · ' + t['fecha'] if nivel == 100 else '')
    try: _cad().pendencia('cota-%s-%s-%d' % (cota, pag, nivel), {'robo': 'argus', 'titulo': texto, 'sub': sub.strip(' ·'), 'grave': nivel == 100})
    except IOError: pass


def pode(cota, quanto=0, agora=None):
    """antes de gastar: cabe? Sem acesso ao caderno, o que se paga ou é contado aqui FECHA; a régua do Groq é dele (segue)."""
    t = TABELA[cota]; pag = periodo(cota, agora)
    try: p = _cad().le(pag)
    except IOError: return bool(t.get('regua'))
    if t.get('regua'): return not p.get(cota + '_fechado')
    if p.get(cota + '_fechado'): return False
    return p.get(cota, 0) + quanto <= t['limite']


def gastou(cota, quanto, agora=None):
    """depois de gastar: soma no caderno (incremento) e avisa se passou de 80% ou chegou a 100%."""
    t = TABELA[cota]; pag = periodo(cota, agora)
    try:
        c = _cad(); c.soma(pag, cota, quanto); usado = c.le(pag).get(cota, 0)
    except IOError: return
    _avisa(cota, usado, t['limite'], pag)


def regua(cota, sobra, limite, agora=None):
    """o serviço disse quanto sobra (Groq: cabeçalhos x-ratelimit-remaining-*): anota e avisa pelo número DELE, sem adivinhar."""
    if not limite: return
    pag = periodo(cota, agora)
    try:
        c = _cad(); c.poe(pag, cota, limite - sobra)
        if sobra <= 0: c.poe(pag, cota + '_fechado', True)
    except IOError: return
    _avisa(cota, limite - sobra, limite, pag)


def fecha(cota, agora=None):
    """o próprio serviço recusou por cota (crédito acabou, 429 do dia): o degrau fecha até o período virar (ou recarregar)."""
    pag = periodo(cota, agora)
    try: _cad().poe(pag, cota + '_fechado', True)
    except IOError: return
    t = TABELA[cota]
    try: _cad().pendencia('cota-%s-%s-100' % (cota, pag), {'robo': 'argus', 'titulo': 'Cota de %s acabou' % t['nome'], 'sub': t['fecha'], 'grave': True})
    except IOError: pass


def abre(cota, agora=None):
    """recarregou (o crédito do Claude voltou a responder): o degrau abre de novo."""
    try: _cad().poe(periodo(cota, agora), cota + '_fechado', False)
    except IOError: pass
