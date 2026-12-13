# A TRAVA DAS COTAS (aprovada pelo dono 06/12 00:12; esboço work/esbocos/cotas/ESBOCO.md; vem da escada oficial de 05/12 23:43).
# UM CADERNO SÓ, na casa da Stella (Firestore lafouch-stella desde 08/12, stellaCotas/<período>), somado por quem gasta — o PC e o Argus da nuvem —
# com "incremento" (duas máquinas somando juntas não se atropelam). SEM cópia no PC (dono 00:11: "um único caderno, assim NUNCA erra";
# sem internet não há o que gastar). UMA tabela só (aqui): os robôs só perguntam pode() antes e anotam gastou() depois.
#   80% → um aviso (Pendência na Central Stella, linhas do ARGUS — ele cuida das máquinas, 03/12 06:27; as do Claude são do TITAN, que
#   fala das finanças — dono 08/12), uma vez por período · 100% → urgente + o degrau fecha.
# Sem acesso ao caderno: o que se paga ou tem cota contada FECHA (na dúvida, não gasta); o Groq segue, porque a régua é dele mesmo.
# O PLANO DO MÊS (aprovado 07/12 noite: "a escada segue o plano do mês"; construído 08/12, dono: "vamos lá"): o plano do Claude é UM
# dado no caderno (página 'plano': plano = sem · pro · max · ultra, dia = o dia em que renova, teto_reserva = US$ por mês). O degrau
# pago gasta primeiro os CRÉDITOS DO MÊS do plano (Max US$ 100, Ultra US$ 200; Pro e sem plano: nenhum — support.claude.com, 08/12;
# não passam de um ciclo para o outro) e só em EMERGÊNCIA a RESERVA que o dono compra, com teto e um aviso na 1ª vez do mês.
# Prova: work/stella/provas/prova_cotas.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, time, datetime

# a TABELA: limite, período e o que acontece em 100% (o texto entra no aviso). 'regua' = o próprio serviço diz quanto sobra.
TABELA = {
    # o limite destas duas vem do PLANO DO MÊS (limite None + 'plano'): os créditos do ciclo e o teto da reserva
    'claude_mes_usd':    {'nome': 'créditos do mês do Claude', 'limite': None, 'plano': 'credito_mes', 'periodo': 'ciclo', 'robo': 'titan', 'unid': 'US$', 'fecha': 'daqui até renovar, o Claude só em emergência (a reserva)'},
    'claude_reserva_usd': {'nome': 'reserva do Claude', 'limite': None, 'plano': 'teto_reserva', 'periodo': 'mes', 'robo': 'titan', 'unid': 'US$', 'fecha': 'a reserva chegou ao teto do mês: os degraus pagos ficam de fora'},
    'estudo_claude_usd': {'nome': 'Claude do estudo (hoje)', 'limite': None, 'periodo': 'dia', 'unid': 'US$', 'fecha': 'o estudo de hoje usou a parte dele'},   # a parte da sobra do mês que o estudo usa por dia (estudo.py)
    'groq':              {'nome': 'Groq', 'limite': None, 'periodo': 'dia', 'regua': True, 'fecha': 'o Groq volta amanhã'},
    'cloudrun_vcpu_s':   {'nome': 'Argus na nuvem (processador)', 'limite': 240000, 'periodo': 'mes', 'unid': 'vCPU-s', 'fecha': 'o Argus da nuvem não liga até o dia 1'},
    'cloudrun_gib_s':    {'nome': 'Argus na nuvem (memória)', 'limite': 450000, 'periodo': 'mes', 'unid': 'GiB-s', 'fecha': 'o Argus da nuvem não liga até o dia 1'},
    'cloudbuild_min':    {'nome': 'subir imagens', 'limite': 120, 'periodo': 'dia', 'unid': 'min', 'fecha': 'a imagem sobe amanhã'},
    'testlab_fisico_min': {'nome': 'Test Lab (aparelho real)', 'limite': 30, 'periodo': 'dia', 'unid': 'min', 'fecha': 'fica para amanhã'},
    'testlab_virtual_min': {'nome': 'Test Lab (aparelho simulado)', 'limite': 60, 'periodo': 'dia', 'unid': 'min', 'fecha': 'fica para amanhã'},
    'imagens_gb':        {'nome': 'depósito de imagens', 'limite': 0.5, 'periodo': 'estado', 'unid': 'GB', 'fecha': 'a imagem nova não sobe'},
}
AVISO, FECHA = 0.8, 1.0
# os créditos de API que cada plano traz por ciclo (US$). O resto do plano (os limites de 5 h e da semana) é do Claude Code, não da API.
PLANOS = {'sem': 0.0, 'pro': 0.0, 'max': 100.0, 'ultra': 200.0}


def plano(agora=None):
    """o plano do mês, lido do caderno: {'plano', 'credito_mes', 'teto_reserva', 'dia'}. Sem caderno = 'sem' (na dúvida, não gasta)."""
    try: p = _cad().le('plano')
    except IOError: p = {}
    nome = p.get('plano') if p.get('plano') in PLANOS else 'sem'
    return {'plano': nome, 'credito_mes': PLANOS[nome], 'teto_reserva': float(p.get('teto_reserva') or 0), 'dia': int(p.get('dia') or 1)}


def poe_plano(nome, dia, teto_reserva):
    """o dono mudou de plano (ou o dia em que renova, ou o teto da reserva): um dado só, no caderno."""
    if nome not in PLANOS: raise ValueError('plano desconhecido: %s (sem, pro, max, ultra)' % nome)
    c = _cad(); c.poe('plano', 'plano', nome); c.poe('plano', 'dia', int(dia)); c.poe('plano', 'teto_reserva', float(teto_reserva))


def _ciclo(agora, dia):
    """o começo do ciclo do plano: o último 'dia' do mês que já passou (dia 31 em fevereiro = o último dia do mês)."""
    import calendar
    d = datetime.datetime.utcfromtimestamp(agora or time.time()).date(); a, m = d.year, d.month
    ini = lambda a, m: datetime.date(a, m, min(dia, calendar.monthrange(a, m)[1]))
    if ini(a, m) > d: a, m = (a - 1, 12) if m == 1 else (a, m - 1)
    return ini(a, m).isoformat()


def limite(cota, agora=None):
    t = TABELA[cota]
    return plano(agora)[t['plano']] if t.get('plano') else t['limite']


def periodo(cota, agora=None):
    """a página do caderno onde a cota conta: o dia, o mês, o ciclo do plano (do dia em que renova) ou o estado (o tamanho de agora)."""
    t = TABELA[cota]['periodo']; d = datetime.datetime.utcfromtimestamp(agora or time.time())
    if t == 'ciclo': return 'ciclo-' + _ciclo(agora, plano(agora)['dia'])
    return {'dia': d.strftime('%Y-%m-%d'), 'mes': d.strftime('%Y-%m'), 'estado': 'estado'}[t]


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
    def pendencias(self):   # quantas estão abertas (o dono apaga a que resolveu)
        if self.fora: raise IOError('sem acesso ao caderno')
        return len(self.pend)


class CadernoNuvem:
    """stellaCotas/<página> na CASA DA STELLA (casa.CASA_NUVEM, 08/12) e as pendências no escritório (casa.ESCRITORIO: o app as lê lá
    até o passo 5), com o crachá de quem gasta para aquele projeto (token(projeto) → o idToken: PC = stellaPasse onde:pc; nuvem =
    stellaPasse onde:nuvem). A soma é um incremento do próprio Firestore; a pendência nasce com id fixo e 'só se não existe'."""
    FS = casa.firestore(casa.CASA_NUVEM)
    FS_PEND = casa.firestore(casa.ESCRITORIO)
    def __init__(self, token): self.token = token
    def _http(self, metodo, url, corpo=None):
        import json, urllib.request
        projeto = url.split('/projects/', 1)[1].split('/', 1)[0]   # o crachá é o do projeto com quem se fala
        r = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo is not None else None, method=metodo,
                                   headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + self.token(projeto)})
        with urllib.request.urlopen(r, timeout=20) as x: return json.loads(x.read() or b'{}')
    def _commit(self, w):   # grava no projeto do próprio documento (o nome dele diz onde mora)
        nome = (w.get('update') or {}).get('name') or w['transform']['document']
        try: self._http('POST', 'https://firestore.googleapis.com/v1/' + nome.split('/documents/', 1)[0] + '/documents:commit', {'writes': [w]})
        except Exception as e:
            if getattr(e, 'code', 0) == 409 or 'ALREADY_EXISTS' in str(getattr(e, 'read', lambda: b'')()): return   # a pendência já existia
            raise
    def _nome(self, col, id_): return (self.FS_PEND if col == 'stellaPendencias' else self.FS).split('/v1/', 1)[1] + '/%s/%s' % (col, id_)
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
    def pendencias(self):   # quantas estão abertas no escritório (hoje a regra só deixa o DONO ler: o robô recebe 403 e não sabe)
        n, tok = 0, ''
        while True:
            j = self._http('GET', self.FS_PEND + '/stellaPendencias?pageSize=300&mask.fieldPaths=robo' + ('&pageToken=' + tok if tok else ''))
            n += len(j.get('documents', [])); tok = j.get('nextPageToken')
            if not tok: return n


_CADERNO = [None]
def usar(caderno): _CADERNO[0] = caderno
def _cad():
    if _CADERNO[0] is None: raise IOError('o caderno das cotas não foi ligado nesta máquina')
    return _CADERNO[0]


def _fim(pag):
    """quando a página da cota vira (o aviso dela deixa de valer): o fim do dia/mês em ms; o ciclo e o estado não vencem sozinhos."""
    try:
        if len(pag) == 10: d = datetime.datetime.strptime(pag, '%Y-%m-%d') + datetime.timedelta(days=1)
        elif len(pag) == 7: y, m = map(int, pag.split('-')); d = datetime.datetime(y + m // 12, m % 12 + 1, 1)
        else: return None
    except ValueError: return None
    return int((d - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)


def _poe(cota, pag, doc, nivel):
    """UMA pendência por cota (dono 12/12 22:16: as pendências do Argus "stackando" urgências como "groq acabou"): o id é a COTA, não o
    dia nem o nível — o aviso novo SUBSTITUI o anterior (80% → acabou; o dia seguinte → o novo), e leva até quando vale ('ate'): o app
    não mostra o aviso vencido. Nunca desce de nível no mesmo período (o 80% não apaga o "acabou")."""
    doc = dict(doc, nivel=nivel, periodo=pag); ate = _fim(pag)
    if ate: doc['ate'] = ate
    try:
        c = _cad()
        if (c.le(pag).get(cota + '_aviso') or 0) >= nivel: return   # o nível já avisado neste período mora no caderno (o robô não lê as pendências)
        c.poe_pendencia('cota-' + cota, doc); c.poe(pag, cota + '_aviso', nivel)
    except IOError: pass


def _avisa(cota, usado, limite, pag):
    """a Pendência da Central (uma por nível e período: o id fixo não deixa repetir). 80% = atenção, 100% = urgente."""
    t = TABELA[cota]; nivel = 100 if usado >= limite * FECHA else 80 if usado >= limite * AVISO else 0
    if not nivel: return
    num = lambda x: ('%.2f' % x).replace('.', ',') if isinstance(x, float) and x < 100 else '{:,}'.format(int(x)).replace(',', '.')
    quanto = '%s de %s %s' % (num(usado), num(limite), t.get('unid', '')) if limite else ''
    texto = ('Cota de %s em %d%%' % (t['nome'], nivel)) if nivel == 80 else ('Cota de %s acabou' % t['nome'])
    sub = quanto + (' · ' + t['fecha'] if nivel == 100 else '')
    _poe(cota, pag, {'robo': t.get('robo', 'argus'), 'titulo': texto, 'sub': sub.strip(' ·'), 'grave': nivel == 100}, nivel)


def pode(cota, quanto=0, agora=None):
    """antes de gastar: cabe? Sem acesso ao caderno, o que se paga ou é contado aqui FECHA; a régua do Groq é dele (segue)."""
    t = TABELA[cota]; pag = periodo(cota, agora)
    try: p = _cad().le(pag)
    except IOError: return bool(t.get('regua'))
    if t.get('regua'): return not p.get(cota + '_fechado')
    if p.get(cota + '_fechado'): return False
    lim = limite(cota, agora)
    return bool(lim) and p.get(cota, 0) + quanto <= lim


def gastou(cota, quanto, agora=None):
    """depois de gastar: soma no caderno (incremento) e avisa se passou de 80% ou chegou a 100%."""
    t = TABELA[cota]; pag = periodo(cota, agora)
    try:
        c = _cad(); c.soma(pag, cota, quanto); usado = c.le(pag).get(cota, 0)
    except IOError: return
    if limite(cota, agora): _avisa(cota, usado, limite(cota, agora), pag)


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
    _poe(cota, pag, {'robo': t.get('robo', 'argus'), 'titulo': 'Cota de %s acabou' % t['nome'], 'sub': t['fecha'], 'grave': True}, 100)


def abre(cota, agora=None):
    """recarregou (o crédito do Claude voltou a responder): o degrau abre de novo."""
    try: _cad().poe(periodo(cota, agora), cota + '_fechado', False)
    except IOError: pass


def bolso(quanto=0, emergencia=False, agora=None):
    """de onde sai o próximo gasto do Claude: 'mes' (os créditos do plano) · 'reserva' (só em emergência, com teto; a 1ª vez no mês
    vira um aviso ao dono) · None (o degrau pago fica de fora)."""
    if pode('claude_mes_usd', quanto, agora): return 'mes'
    if emergencia and pode('claude_reserva_usd', quanto, agora):
        pag = periodo('claude_reserva_usd', agora)
        try: _cad().pendencia('cota-claude_reserva_usd-%s-tocada' % pag, {'robo': 'titan', 'titulo': 'A reserva do Claude foi usada este mês',
                                 'sub': 'uma emergência: os créditos do plano acabaram', 'grave': False})
        except IOError: pass
        return 'reserva'
    return None


def gastou_claude(usd, b, agora=None):
    """o gasto de um degrau pago, no bolso de onde saiu ('mes' ou 'reserva')."""
    if b: gastou('claude_%s_usd' % b, usd, agora)


def sem_credito(b=None, agora=None):
    """a Anthropic recusou por falta de saldo ('credit balance'). Cada bolso é uma CONTA própria (dono 08/12: o plano na conta pessoal,
    a reserva na da loja): fecha só a conta que recusou ('mes' ou 'reserva'); sem dizer qual, as duas."""
    for x in ((b,) if b else ('mes', 'reserva')): fecha('claude_%s_usd' % x, agora)


def recarregou(b=None, agora=None):
    for x in ((b,) if b else ('mes', 'reserva')): abre('claude_%s_usd' % x, agora)


# A CONFERÊNCIA DO TITAN (dono 08/12: "para não ter absurdos como 120 pela Stella e 30 reais"): uma vez por semana o Titan mostra ao dono
# quanto a Stella contou do Claude no ciclo; o dono olha o Console e diz o real; diferença acima de 10% vira aviso para achar o motivo.
DIFERENCA = 0.10
def contado_claude(agora=None):
    """quanto a Stella contou do Claude: os créditos do mês (no ciclo) + a reserva (no mês)."""
    try:
        c = _cad()
        return c.le(periodo('claude_mes_usd', agora)).get('claude_mes_usd', 0) + c.le(periodo('claude_reserva_usd', agora)).get('claude_reserva_usd', 0)
    except IOError: return None


def semanal(agora=None):
    """a pendência da semana (uma por semana: o id fixo não repete) — o Titan pede ao dono para conferir no Console."""
    y = contado_claude(agora)
    if y is None: return
    sem = datetime.datetime.utcfromtimestamp(agora or time.time()).strftime('%G-S%V')
    try: _cad().pendencia('titan-confere-%s' % sem, {'robo': 'titan', 'titulo': 'Conferir o gasto do Claude',
                          'sub': 'eu contei US$ %s neste ciclo; o Console mostra quanto?' % ('%.2f' % y).replace('.', ','), 'grave': False})
    except IOError: pass


def confere_real(real, agora=None):
    """o dono disse o real do Console: volta a diferença (0,25 = 25%); acima de 10% vira um aviso do Titan para achar o motivo."""
    y = contado_claude(agora)
    if y is None: return None
    dif = abs(real - y) / max(real, y, 0.01)
    if dif > DIFERENCA:
        num = lambda x: ('%.2f' % x).replace('.', ',')
        try: _cad().pendencia('titan-diferenca-%s' % datetime.datetime.utcfromtimestamp(agora or time.time()).strftime('%Y-%m-%d'),
                              {'robo': 'titan', 'titulo': 'A conta do Claude não bate',
                               'sub': 'eu contei US$ %s; o Console mostra US$ %s — procurar o motivo' % (num(y), num(real)), 'grave': True})
        except IOError: pass
    return dif


# A SOBRA QUE ESTUDA (dono 08/12: "isso é matemática — se eu tenho 50% do plano e já é quinta, ele reseta no sábado, e a Stella viu que
# todas as minhas pendências acabaram, ela pode estudar; sobra 10%, eu digo se ela estuda esse resto ou se uso para outra coisa").
# Só nos últimos dias do ciclo; a conta usa o RITMO do próprio ciclo (com folga) para não tirar o que o dono ainda vai usar; o ÚLTIMO
# pedaço (10% do mês) é sempre do dono. Ela CONSULTA primeiro (uma pendência do Titan); se o dono esquecer (24 h sem resposta) e as
# pendências dele acabaram, pode estudar. O pedido do dono para o estudo na hora (o estudo diário aprovado; não é daqui).
DIAS_FINAIS, FOLGA_RITMO, ULTIMO, ESPERA_H = 3, 1.3, 0.10, 24


def _proximo_ciclo(agora, dia):
    import calendar
    ini = datetime.date.fromisoformat(_ciclo(agora, dia)); a, m = (ini.year + 1, 1) if ini.month == 12 else (ini.year, ini.month + 1)
    return datetime.date(a, m, min(dia, calendar.monthrange(a, m)[1]))


def resposta_sobra(agora=None):
    """(dono, ultimo, esperou_h) da pergunta da sobra DESTE ciclo — a página 'sobra-<ciclo>' do caderno: {dono: 'sim' | 'nao', ultimo:
    'estuda' | 'guarda', perguntou: epoch}. Sem a página (a resposta do dono ainda não tem lugar na nuvem) = não respondeu e acabou de
    perguntar: nunca libera sozinho."""
    try: p = _cad().le('sobra-' + periodo('claude_mes_usd', agora))
    except Exception: return None, None, 0
    d = p.get('dono') if p.get('dono') in ('sim', 'nao') else None; u = p.get('ultimo') if p.get('ultimo') in ('estuda', 'guarda') else None
    q = p.get('perguntou')
    return d, u, max(((agora or time.time()) - q) / 3600, 0) if isinstance(q, (int, float)) and q else 0


def pendencias_do_dono():
    """quantas pendências da Central o dono tem abertas. Sem conseguir ler = 1 (não sei = conta como aberta: não libera sozinho)."""
    try: return _cad().pendencias()
    except Exception: return 1


def sobra_estudo(agora=None, pendencias_do_dono=0, dono=None, ultimo=None, esperou_h=0):
    """quanto dos CRÉDITOS DO MÊS a Stella pode usar para estudar agora (US$) e se precisa perguntar.
    dono = a resposta à pergunta ('sim' / 'nao' / None = não respondeu); ultimo = o que o dono decidiu do último pedaço ('estuda' /
    'guarda' / None); esperou_h = horas desde que perguntou. Volta {'pode', 'sobra', 'ultimo', 'pergunta', 'motivo'}."""
    p = plano(agora); lim = p['credito_mes']
    nada = lambda m: {'pode': 0.0, 'sobra': 0.0, 'ultimo': 0.0, 'pergunta': False, 'motivo': m}
    if not lim: return nada('o plano não traz créditos do mês')
    if not pode('claude_mes_usd', 0, agora): return nada('os créditos do mês estão fechados')
    hoje = datetime.datetime.utcfromtimestamp(agora or time.time()).date()
    ini = datetime.date.fromisoformat(_ciclo(agora, p['dia'])); fim = _proximo_ciclo(agora, p['dia'])
    faltam, passaram = (fim - hoje).days, max((hoje - ini).days, 1)
    if faltam > DIAS_FINAIS: return nada('ainda faltam %d dias para renovar' % faltam)
    try: usado = _cad().le(periodo('claude_mes_usd', agora)).get('claude_mes_usd', 0)
    except IOError: return nada('sem o caderno das cotas')
    previsto = usado / passaram * faltam * FOLGA_RITMO   # o que o dono ainda deve usar até renovar, pelo ritmo do ciclo, com folga
    livre = max(lim - usado - previsto, 0.0); ult = min(lim * ULTIMO, livre); sobra = livre - ult
    r = {'pode': 0.0, 'sobra': round(sobra, 2), 'ultimo': round(ult, 2), 'pergunta': False, 'motivo': ''}
    if sobra <= 0 and ult <= 0: r['motivo'] = 'não sobra nada (o ritmo do mês usa tudo)'; return r
    if dono == 'nao': r['motivo'] = 'o dono disse não'; return r
    if dono is None:
        if esperou_h < ESPERA_H or pendencias_do_dono:
            r['pergunta'] = esperou_h == 0; r['motivo'] = 'perguntar ao dono' if esperou_h == 0 else 'esperando a resposta do dono'
            if r['pergunta']:
                num = lambda x: ('%.2f' % x).replace('.', ',')
                try: _cad().pendencia('titan-sobra-%s' % periodo('claude_mes_usd', agora), {'robo': 'titan', 'titulo': 'Sobraram créditos do mês',
                                     'sub': 'US$ %s até renovar em %s; posso estudar? (os últimos US$ %s são seus)' % (num(sobra), fim.strftime('%d/%m'), num(ult)), 'grave': False})
                except IOError: pass
            return r
        r['motivo'] = 'o dono não respondeu em %d h e as pendências dele acabaram' % ESPERA_H
    else: r['motivo'] = 'o dono disse sim'
    r['pode'] = round(sobra + (ult if ultimo == 'estuda' else 0), 2)
    return r


# ---------- O FUNCIONAMENTO DOS DEGRAUS (13/12, a arrumação pelo circuito, parte 4): este caderno diz se um degrau PODE ser usado agora —
# o bolso e as cotas (acima) e a SAÚDE (abaixo, vinda da escada). O que se APRENDE (o placar da escada, stellaAprendizado/roteador) fica
# com a escola; aqui só o que funciona ou não neste momento.
# DEGRAU DOENTE (teste da v655, 06/12 18:41: o PC devolvia resposta ilegível em TODA mensagem do Argus e cada uma perdia ~20 s antes
# do Groq): o degrau que falha 3 vezes seguidas fica pulado por 10 minutos e volta sozinho; um acerto zera a conta. Na memória do
# processo (cada máquina sabe do seu); a causa continua sendo consertada no degrau — isto só não deixa o dono esperando por ela.
FALHAS_SEGUIDAS, PAUSA_DOENTE = 3, 600
SAUDE = {}   # nome do degrau -> {'falhas': n, 'ate': instante em que volta}
# (b) A SAÚDE DOS DEGRAUS NA NUVEM (07/12, aprovada): o degrau doente numa máquina fica doente para TODAS (o PC e o Argus da nuvem não
# perdem 20 s cada um descobrindo a mesma coisa) — SAUDE_NA_NUVEM, pela guarda (sem nuvem, vale a memória desta máquina).
SAUDE_NA_NUVEM = ('stellaAprendizado', 'saude')   # o endereço na nuvem (a regra da nuvem de teste: firestore.rules · stellaAprendizado)
_SAUDE_NUVEM = [0.0, {}]   # (quando li, {degrau: até quando está doente})
def saude_arq():
    p = casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'saude.jsonl')
def saude_le():
    if time.time() - _SAUDE_NUVEM[0] > 60:
        try:
            import guarda; L = guarda.le(*SAUDE_NA_NUVEM, saude_arq())
            _SAUDE_NUVEM[1] = {x['degrau']: x['ate'] for x in L if isinstance(x, dict) and x.get('degrau')}
        except Exception: pass
        _SAUDE_NUVEM[0] = time.time()
    return _SAUDE_NUVEM[1]
def saude_grava(nome, ate):
    try:
        import guarda; L = [x for x in guarda.le(*SAUDE_NA_NUVEM, saude_arq()) if isinstance(x, dict) and x.get('degrau') != nome]
        guarda.grava(*SAUDE_NA_NUVEM, saude_arq(), L + ([{'degrau': nome, 'ate': ate}] if ate else []))
        _SAUDE_NUVEM[1][nome] = ate; _SAUDE_NUVEM[1] = {k: v for k, v in _SAUDE_NUVEM[1].items() if v}
    except Exception: pass
def culpa(nome, e):   # a falha conta para a saúde do degrau? (sem a chave neste computador = não é doença)
    if 'sem a chave' not in str(e): falhou(nome)
def doente(nome):
    s = SAUDE.get(nome) or {}
    return s.get('ate', 0) > time.time() or saude_le().get(nome, 0) > time.time()
def falhou(nome):
    s = SAUDE.setdefault(nome, {'falhas': 0, 'ate': 0}); s['falhas'] += 1
    if s['falhas'] >= FALHAS_SEGUIDAS: s['ate'] = time.time() + PAUSA_DOENTE; s['falhas'] = 0; saude_grava(nome, s['ate'])
def acertou(nome):
    if SAUDE.pop(nome, None) is not None or saude_le().get(nome): saude_grava(nome, 0)
def volta(nome):   # quando o degrau doente volta (o maior dos dois: esta máquina e a nuvem)
    return max((SAUDE.get(nome) or {}).get('ate', 0), saude_le().get(nome, 0))

