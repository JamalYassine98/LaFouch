"""◈ A CONTA, E QUEM CONFERE: quanto já se gastou de tudo o que tem limite, e quando a torneira fecha.

    ▤ O LIVRO DAS COTAS, um só (livro_das_cotas): quem gasta pergunta antes se cabe (pode), e soma depois (gastou)
    ◇ passou de 80%? UM AVISO NA CENTRAL, uma vez por período · 100%: O DEGRAU FECHA, até renovar
    TODA SEMANA, O TITAN pede que o dono confira o gasto com o Console (semanal) → ◇ bate, com 10% de folga? (confere_real) → não: PROCURAR O MOTIVO

Sem acesso ao livro, o que se paga fecha: na dúvida, não gasta. O Groq segue, porque quem diz quanto sobra é ele mesmo. De que bolso sai cada pensamento do Claude,
quem diz é a escada (cerebro/escada/quem_paga.py). É a página "QUEM PAGA · a conta, e quem confere" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import calendar, datetime, time

# O QUE TEM LIMITE: o nome, quanto, em que período, e o que se diz ao dono quando acaba. plano = o limite vem do plano do mês dele · regua = o próprio serviço diz quanto sobra ·
# robo = quem avisa: o Argus cuida das máquinas, o Titan do dinheiro
TABELA = {
    'claude_mes_usd':    {'nome': 'créditos do mês do Claude', 'limite': None, 'plano': 'credito_mes', 'periodo': 'ciclo', 'robo': 'titan', 'unid': 'US$', 'fecha': 'daqui até renovar, o Claude só em emergência (a reserva)'},
    'claude_reserva_usd': {'nome': 'reserva do Claude', 'limite': None, 'plano': 'teto_reserva', 'periodo': 'mes', 'robo': 'titan', 'unid': 'US$', 'fecha': 'a reserva chegou ao teto do mês: os degraus pagos ficam de fora'},
    'groq':              {'nome': 'Groq', 'limite': None, 'periodo': 'dia', 'regua': True, 'fecha': 'o Groq volta amanhã'},
    'cloudrun_vcpu_s':   {'nome': 'Argus na nuvem (processador)', 'limite': 240000, 'periodo': 'mes', 'unid': 'vCPU-s', 'fecha': 'o Argus da nuvem não liga até o dia 1'},
    'cloudrun_gib_s':    {'nome': 'Argus na nuvem (memória)', 'limite': 450000, 'periodo': 'mes', 'unid': 'GiB-s', 'fecha': 'o Argus da nuvem não liga até o dia 1'},
    'cloudbuild_min':    {'nome': 'subir imagens', 'limite': 120, 'periodo': 'dia', 'unid': 'min', 'fecha': 'a imagem sobe amanhã'},
    'testlab_fisico_min': {'nome': 'Test Lab (aparelho real)', 'limite': 30, 'periodo': 'dia', 'unid': 'min', 'fecha': 'fica para amanhã'},
    'testlab_virtual_min': {'nome': 'Test Lab (aparelho simulado)', 'limite': 60, 'periodo': 'dia', 'unid': 'min', 'fecha': 'fica para amanhã'},
    'imagens_gb':        {'nome': 'depósito de imagens', 'limite': 0.5, 'periodo': 'estado', 'unid': 'GB', 'fecha': 'a imagem nova não sobe'},
}
AVISA = 0.8
PLANOS = {'sem': 0.0, 'pro': 0.0, 'max': 100.0, 'ultra': 200.0}      # os créditos que vêm com cada plano, em US$ por ciclo (support.claude.com, 08/12); não passam para o ciclo seguinte
FOLGA = 0.10                     # a conta bate com a do Console até esta diferença
DO_CLAUDE = {'mes': 'claude_mes_usd', 'reserva': 'claude_reserva_usd'}


# ── ▤ O LIVRO ───────────────────────────────────────────────────────────────────────────────

_LIVRO = [None]
def usar(livro): _LIVRO[0] = livro
def livro():
    """o desta máquina; None = ninguém o ligou ainda"""
    return _LIVRO[0]


def _livro():
    if _LIVRO[0] is None: raise IOError('o livro das cotas não foi ligado nesta máquina')
    return _LIVRO[0]


def plano():
    """o plano do mês do dono, escrito no livro: qual é, os créditos que traz, o teto da reserva, e o dia em que renova. Sem o livro: nenhum"""
    try: p = _livro().le('plano')
    except IOError: p = {}
    nome = p.get('plano') if p.get('plano') in PLANOS else 'sem'
    return {'plano': nome, 'credito_mes': PLANOS[nome], 'teto_reserva': float(p.get('teto_reserva') or 0), 'dia': int(p.get('dia') or 1)}


def poe_plano(nome, dia, teto_reserva):
    """ele mudou de plano, do dia em que renova, ou do teto da reserva"""
    if nome not in PLANOS: raise ValueError('plano desconhecido: %s (sem, pro, max, ultra)' % nome)
    for campo, v in (('plano', nome), ('dia', int(dia)), ('teto_reserva', float(teto_reserva))): _livro().poe('plano', campo, v)


def limite(cota):
    t = TABELA[cota]; return plano()[t['plano']] if t.get('plano') else t['limite']


def periodo(cota, agora=None):
    """a página em que a cota conta: a do dia, a do mês, a do ciclo do plano (desde o dia em que renova), ou uma só, a do estado (o tamanho de agora)"""
    hoje = _dia(agora); de = TABELA[cota]['periodo']
    if de != 'ciclo': return {'dia': hoje.isoformat(), 'mes': hoje.strftime('%Y-%m'), 'estado': 'estado'}[de]
    renova = lambda ano, mes: datetime.date(ano, mes, min(plano()['dia'], calendar.monthrange(ano, mes)[1]))      # (dia 31, em fevereiro: o último)
    d = renova(hoje.year, hoje.month); return 'ciclo-' + (d if d <= hoje else renova(hoje.year - (hoje.month == 1), hoje.month - 1 or 12)).isoformat()


def _dia(agora=None): return datetime.datetime.utcfromtimestamp(agora or time.time()).date()


# ── antes de gastar, e depois ─────────────────────────────────────────────────────────────────────────

def pode(cota, quanto=0, agora=None):
    """ainda cabe?"""
    t = TABELA[cota]; pagina = periodo(cota, agora)
    try: p = _livro().le(pagina)
    except IOError: return bool(t.get('regua'))
    if p.get(cota + '_fechado'): return False
    if t.get('regua'): return True
    teto = limite(cota); return bool(teto) and p.get(cota, 0) + quanto <= teto


def gastou(cota, quanto, agora=None):
    """soma, e avisa se passou de 80% ou acabou"""
    pagina = periodo(cota, agora)
    try: _livro().soma(pagina, cota, quanto); usado = _livro().le(pagina).get(cota, 0)
    except IOError: return
    teto = limite(cota)
    if teto: _passou(cota, usado, teto, pagina)


def regua(cota, sobra, teto, agora=None):
    """o próprio serviço disse quanto sobra: vale o número dele"""
    if not teto: return
    pagina = periodo(cota, agora)
    try:
        _livro().poe(pagina, cota, teto - sobra)
        if sobra <= 0: _livro().poe(pagina, cota + '_fechado', True)
    except IOError: return
    _passou(cota, teto - sobra, teto, pagina)


def fecha(cota, agora=None):
    """O DEGRAU FECHA, até o período virar: o próprio serviço recusou, porque acabou"""
    pagina = periodo(cota, agora); t = TABELA[cota]
    try: _livro().poe(pagina, cota + '_fechado', True)
    except IOError: return
    _avisa(cota, pagina, 100, 'Cota de %s acabou' % t['nome'], t['fecha'])


def abre(cota, agora=None):
    """ele recarregou"""
    try: _livro().poe(periodo(cota, agora), cota + '_fechado', False)
    except IOError: pass


# ── ◇ PASSOU DE 80%? ─────────────────────────────────────────────────────────────────────────────

def _passou(cota, usado, teto, pagina):
    t = TABELA[cota]; n = lambda x: ('%.2f' % x).replace('.', ',') if isinstance(x, float) and x < 100 else '{:,}'.format(int(x)).replace(',', '.')
    quanto = '%s de %s %s' % (n(usado), n(teto), t.get('unid', ''))
    if usado >= teto: _avisa(cota, pagina, 100, 'Cota de %s acabou' % t['nome'], quanto + ' · ' + t['fecha'])
    elif usado >= teto * AVISA: _avisa(cota, pagina, 80, 'Cota de %s em 80%%' % t['nome'], quanto)


def _avisa(cota, pagina, nivel, titulo, sub):
    """UM AVISO NA CENTRAL por cota: o novo fica no lugar do de antes, e não desce no mesmo período (o “80%” não apaga o “acabou”). Passado o período, o app não o mostra mais"""
    aviso = {'robo': TABELA[cota].get('robo', 'argus'), 'titulo': titulo, 'sub': sub.strip(' ·'), 'grave': nivel == 100, 'nivel': nivel, 'periodo': pagina}; ate = _acaba(pagina)
    if ate: aviso['ate'] = ate
    try:
        if (_livro().le(pagina).get(cota + '_aviso') or 0) >= nivel: return
        _livro().poe_pendencia('cota-' + cota, aviso); _livro().poe(pagina, cota + '_aviso', nivel)
    except IOError: pass


def _acaba(pagina):
    """quando a página do dia, ou a do mês, acaba, em milésimos. A do ciclo e a do estado não têm fim marcado"""
    if pagina[:1].isdigit() and len(pagina) == 10: d = datetime.date.fromisoformat(pagina) + datetime.timedelta(days=1)
    elif pagina[:1].isdigit() and len(pagina) == 7: ano, mes = map(int, pagina.split('-')); d = datetime.date(ano + mes // 12, mes % 12 + 1, 1)
    else: return None
    return calendar.timegm(d.timetuple()) * 1000


# ── o dinheiro do Claude ────────────────────────────────────────────────────────────────────────────

def bolso(quanto=0, emergencia=False, agora=None):
    """◇ há créditos do mês? ◇ é emergência, com o sim dele, e a reserva tem? → 'mes' · 'reserva' · None: o Claude fica de fora. A primeira vez que a reserva é tocada no mês vira um aviso"""
    if pode(DO_CLAUDE['mes'], quanto, agora): return 'mes'
    if not emergencia or not pode(DO_CLAUDE['reserva'], quanto, agora): return None
    _pede('cota-claude_reserva_usd-%s-tocada' % periodo(DO_CLAUDE['reserva'], agora), 'A reserva do Claude foi usada este mês', 'uma emergência: os créditos do plano acabaram'); return 'reserva'


def gastou_claude(usd, b, agora=None):
    if b: gastou(DO_CLAUDE[b], usd, agora)


def sem_credito(b=None, agora=None):
    """a Anthropic recusou por falta de saldo. Cada bolso é uma conta (a do plano é a dele, a reserva é a da loja): fecha só a que recusou; sem dizer qual, as duas"""
    for x in (b,) if b else DO_CLAUDE: fecha(DO_CLAUDE[x], agora)


def recarregou(b=None, agora=None):
    for x in (b,) if b else DO_CLAUDE: abre(DO_CLAUDE[x], agora)


# ── TODA SEMANA, O TITAN ─────────────────────────────────────────────────────────────────────────────

def contado_claude(agora=None):
    """quanto se contou: os créditos deste ciclo, e a reserva deste mês. None = sem o livro"""
    try: return sum(_livro().le(periodo(c, agora)).get(c, 0) for c in DO_CLAUDE.values())
    except IOError: return None


def semanal(agora=None):
    """pede ao dono que confira o gasto com o Console, uma vez por semana"""
    contei = contado_claude(agora)
    if contei is not None: _pede('titan-confere-%s' % _dia(agora).strftime('%G-S%V'), 'Conferir o gasto do Claude', 'eu contei US$ %s neste ciclo; o Console mostra quanto?' % _usd(contei))


def confere_real(real, agora=None):
    """◇ BATE, COM 10% DE FOLGA? real = o que o Console mostra, dito por ele → a diferença (0,25 = 25%). Não bate: PROCURAR O MOTIVO, um aviso urgente"""
    contei = contado_claude(agora)
    if contei is None: return None
    dif = abs(real - contei) / max(real, contei, 0.01)
    if dif > FOLGA: _pede('titan-diferenca-%s' % _dia(agora).isoformat(), 'A conta do Claude não bate', 'eu contei US$ %s; o Console mostra US$ %s — procurar o motivo' % (_usd(contei), _usd(real)), grave=True)
    return dif


def _usd(x): return ('%.2f' % x).replace('.', ',')


def _pede(id_, titulo, sub, grave=False):
    """um aviso do Titan, que se dá uma vez só"""
    try: _livro().pendencia(id_, {'robo': 'titan', 'titulo': titulo, 'sub': sub, 'grave': grave})
    except IOError: pass
