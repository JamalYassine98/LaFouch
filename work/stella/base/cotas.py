"""◈ A CONTA, E QUEM CONFERE: quanto já se gastou de tudo o que tem limite, e quando a torneira fecha.

    ▤ O LIVRO DAS COTAS, um só (livro_das_cotas): quem gasta pergunta antes se cabe (pode), e soma depois (gastou); o que se mede, em vez de somar, põe (tem)
    ◇ passou de 80%? UM AVISO NA CENTRAL, uma vez · 100%, ou o serviço recusou: O DEGRAU FECHA, até renovar, ou até o plano mudar
    TODA SEMANA, O TITAN pede que o dono confira o gasto com o Console, e avisa a chave que vai vencer (semanal) → ◇ bate, com 10% de folga? (confere_real) → não: PROCURAR O MOTIVO

UMA CONTA VAI ATÉ ONDE O PLANO TRAZ, MENOS O QUE O SERVIÇO DISSE QUE FALTOU. O dono muda de plano: o fim anda, e ela reabre sozinha. A reserva fica fechada: nada gasta dela.

Sem acesso ao livro, o que se paga fecha: na dúvida, não gasta. O Groq segue, porque quem diz quanto sobra é ele mesmo. De que bolso sai cada pensamento do Claude,
quem diz é a escada (cerebro/escada/quem_paga.py). É a página "QUEM PAGA · a conta, e quem confere" do circuito.

    python3 work/stella/base/cotas.py pode|gastou|tem <cota> <quanto> → para quem gasta e não é Python (quem sobe uma imagem): não cabe, sai com 1"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import calendar, datetime, time

# O QUE TEM LIMITE: o nome, quanto, em que período, e o que se diz ao dono quando acaba. plano = o limite vem do plano do mês dele · regua = o próprio serviço diz quanto sobra ·
# robo = quem avisa: o Argus cuida das máquinas, o Titan do dinheiro · vence = o dia em que a chave daquela conta vence · fechada = não se gasta dela
TABELA = {
    'claude_mes_usd':    {'nome': 'créditos do mês do Claude', 'limite': None, 'plano': 'credito_mes', 'periodo': 'ciclo', 'robo': 'titan', 'unid': 'US$', 'vence': '2027-12-15',
                          'fecha': 'daqui até renovar, o Claude só pelo plano da semana'},
    'claude_reserva_usd': {'nome': 'reserva do Claude', 'limite': None, 'plano': 'teto_reserva', 'periodo': 'mes', 'robo': 'titan', 'unid': 'US$', 'vence': '2027-12-03', 'fechada': True,
                           'fecha': 'a reserva chegou ao teto do mês'},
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
VENCE_LOGO = 15                  # dias: a chave que vence daqui a isto, ou antes, é avisada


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
    """o plano do mês do dono, escrito no livro: qual é, os créditos que traz, o teto da reserva, e o dia em que renova. Sem acesso ao livro: IOError"""
    p = _livro().le('plano'); nome = p.get('plano') if p.get('plano') in PLANOS else 'sem'
    return {'plano': nome, 'credito_mes': PLANOS[nome], 'teto_reserva': float(p.get('teto_reserva') or 0), 'dia': int(p.get('dia') or 1)}


def poe_plano(nome, dia, teto_reserva):
    """ele mudou de plano, do dia em que renova, ou do teto da reserva"""
    if nome not in PLANOS: raise ValueError('plano desconhecido: %s (sem, pro, max, ultra)' % nome)
    for campo, v in (('plano', nome), ('dia', int(dia)), ('teto_reserva', float(teto_reserva))): _livro().poe('plano', campo, v)


def periodo(cota, agora=None, M=None):
    """a página em que a cota conta: a do dia, a do mês, a do ciclo do plano (desde o dia em que renova), ou uma só, a do estado (o tamanho de agora). M = o plano, se já foi lido"""
    hoje = _dia(agora); de = TABELA[cota]['periodo']
    if de != 'ciclo': return {'dia': hoje.isoformat(), 'mes': hoje.strftime('%Y-%m'), 'estado': 'estado'}[de]
    dia = (M or plano())['dia']; d = _renova(hoje.year, hoje.month, dia); return 'ciclo-' + (d if d <= hoje else _renova(hoje.year, hoje.month - 1, dia)).isoformat()


def acaba(pagina):
    """quando a página acaba, em segundos: a conta recomeça, e o aviso dela já não vale. None = a do estado: ela não acaba"""
    if pagina == 'estado': return None
    d = datetime.date.fromisoformat(pagina[-10:] if len(pagina) > 7 else pagina + '-01')
    return calendar.timegm((d + datetime.timedelta(days=1) if len(pagina) == 10 else _renova(d.year, d.month + 1, plano()['dia'] if pagina.startswith('ciclo-') else 1)).timetuple())


def _renova(ano, mes, dia): ano, mes = ano + (mes - 1) // 12, (mes - 1) % 12 + 1; return datetime.date(ano, mes, min(dia, calendar.monthrange(ano, mes)[1]))      # (dia 31, em fevereiro: o último)
def _dia(agora=None): return datetime.datetime.fromtimestamp(agora or time.time(), datetime.timezone.utc).date()


def _conta(cota, agora=None):
    """esta conta, no livro → (a página, o que há nela, até onde ela vai; None = só o serviço sabe). Sem acesso ao livro: IOError"""
    t = TABELA[cota]; M = plano() if t.get('plano') else None; pagina = periodo(cota, agora, M); p = _livro().le(pagina); traz = M[t['plano']] if M else t['limite']
    return pagina, p, None if traz is None else traz - p.get(cota + '_falta', 0)


# ── antes de gastar, e depois ─────────────────────────────────────────────────────────────────────────

def pode(cota, quanto=0, agora=None):
    """ainda cabe?"""
    if TABELA[cota].get('fechada'): return False
    try: _, p, teto = _conta(cota, agora)
    except IOError: return bool(TABELA[cota].get('regua'))
    if teto is None: return not p.get(cota + '_fechado')
    usou, com_este, teto = (round(x, 6) for x in (p.get(cota, 0), p.get(cota, 0) + quanto, teto))      # (sem isto, no fim exato ainda parecia caber um fio de centavo)
    return usou < teto and com_este <= teto


def gastou(cota, quanto, agora=None):
    """soma, e avisa se passou de 80% ou acabou → quanto já se gastou nesta página. Não deu para escrever: None, e este gasto fica sem somar"""
    try: _livro().soma(periodo(cota, agora), cota, quanto); return _passou(cota, *_conta(cota, agora))
    except IOError: return None


def tem(cota, quanto, agora=None):
    """O TAMANHO DE AGORA, do que não se soma (o depósito de imagens): vale o que se mediu"""
    try: _livro().poe(periodo(cota, agora), cota, quanto); return _passou(cota, *_conta(cota, agora))
    except IOError: return None


def regua(cota, sobra, teto, agora=None):
    """o próprio serviço disse quanto sobra: vale o número dele"""
    if not teto: return
    try:
        pagina = periodo(cota, agora); _livro().poe(pagina, cota, teto - sobra)
        if sobra <= 0: _livro().poe(pagina, cota + '_fechado', True)
        if teto - sobra >= teto * AVISA: _passou(cota, pagina, _livro().le(pagina), teto)
    except IOError: pass


def fecha(cota, agora=None):
    """O DEGRAU FECHA: o próprio serviço recusou, porque acabou. Quem sabe o fim é ele: a conta passa a ir só até onde já se gastou"""
    t = TABELA[cota]
    try:
        pagina, p, teto = _conta(cota, agora)
        if teto is None: _livro().poe(pagina, cota + '_fechado', True)
        else: _livro().poe(pagina, cota + '_falta', max(0, teto + p.get(cota + '_falta', 0) - p.get(cota, 0)))
        _avisa(cota, pagina, p, 100, t['fecha'])
    except IOError: pass


# ── ◇ PASSOU DE 80%? ─────────────────────────────────────────────────────────────────────────────

def _passou(cota, pagina, p, teto):
    """→ quanto já se gastou"""
    usado, t = p.get(cota, 0), TABELA[cota]; n = lambda x: ('%.2f' % x).replace('.', ',') if isinstance(x, float) and x < 100 else '{:,}'.format(int(x)).replace(',', '.')
    if teto: nivel = 100 if usado >= teto else 80 if usado >= teto * AVISA else 0; _avisa(cota, pagina, p, nivel, '%s de %s %s%s' % (n(usado), n(teto), t.get('unid', ''), ' · ' + t['fecha'] if nivel == 100 else ''))
    return usado


def _avisa(cota, pagina, p, nivel, sub):
    """UM AVISO NA CENTRAL por cota, e uma vez só: quando ela passa de 80%, e quando acaba; o novo fica no lugar do de antes. O plano mudou, ou o tamanho baixou? O aviso muda com a conta, e
    some quando ela já não está no fim. Só se anota que foi dado depois de a nuvem o receber"""
    t = TABELA[cota]
    if nivel == (p.get(cota + '_aviso') or 0): return
    _central('cota-' + cota, 'Cota de %s %s' % (t['nome'], {100: 'acabou', 80: 'em 80%', 0: 'em dia'}[nivel]), sub, nivel == 100, t.get('robo', 'argus'), acaba(pagina) if nivel else time.time(), de_novo=True)
    _livro().poe(pagina, cota + '_aviso', nivel)


def _central(id_, titulo, sub, grave, robo, ate, de_novo):
    """ate = quando o aviso deixa de valer, em segundos: dali em diante o app não o mostra"""
    aviso = {'robo': robo, 'titulo': titulo[:80], 'sub': sub.strip()[:200], 'grave': grave, **({'ate': int(ate * 1000)} if ate else {})}      # (os tamanhos são os que a nuvem aceita)
    (_livro().poe_pendencia if de_novo else _livro().pendencia)(id_, aviso)


def avisa(id_, titulo, sub, grave=False, robo='titan', ate=None, de_novo=False):
    """UM AVISO NA CENTRAL. Com o mesmo nome, ele se dá uma vez só; de_novo = o novo fica no lugar do de antes → False: a nuvem não o recebeu"""
    try: _central(id_, titulo, sub, grave, robo, ate, de_novo); return True
    except IOError: return False


# ── o dinheiro do Claude ────────────────────────────────────────────────────────────────────────────

def gastou_claude(usd, b, agora=None):
    """soma na conta que pagou"""
    if b: gastou(DO_CLAUDE[b], usd, agora)


def sem_credito(b, agora=None):
    """a Anthropic recusou por falta de saldo. Cada bolso é uma conta (a do plano é a dele, a reserva é a da loja): fecha só a que recusou"""
    fecha(DO_CLAUDE[b], agora)


# ── TODA SEMANA, O TITAN ─────────────────────────────────────────────────────────────────────────────

def contado_claude(agora=None):
    """quanto se contou: os créditos deste ciclo, e a reserva deste mês. None = sem o livro"""
    try: return sum(_livro().le(periodo(c, agora)).get(c, 0) for c in DO_CLAUDE.values())
    except IOError: return None


def semanal(agora=None):
    """pede ao dono que confira o gasto com o Console, uma vez por semana; e avisa a chave que vence logo, ou que já venceu"""
    contei = contado_claude(agora)
    if contei is not None: avisa('titan-confere-%s' % _dia(agora).strftime('%G-S%V'), 'Conferir o gasto do Claude', 'eu contei US$ %s neste ciclo; o Console mostra quanto?' % dolares(contei))
    for cota in DO_CLAUDE.values(): _a_chave_vence(cota, (datetime.date.fromisoformat(TABELA[cota]['vence']) - _dia(agora)).days)


def _a_chave_vence(cota, faltam):
    """um aviso quando falta pouco, e outro se ela venceu"""
    t = TABELA[cota]; quando = 'venceu' if faltam < 0 else 'vence hoje' if faltam == 0 else 'vence em %d dia%s' % (faltam, 's' if faltam > 1 else '')
    if faltam <= VENCE_LOGO: avisa('cota-%s-chave-%s-%s' % (cota, t['vence'], quando.split()[0]), 'A chave do Claude %s (%s)' % (quando, t['nome']),
                                   'dia %s. Crie outra no Console antes disso, e ponha no computador e no cofre da nuvem: a Stella guia' % '/'.join(reversed(t['vence'].split('-'))), grave=faltam < 0)


def confere_real(real, agora=None):
    """◇ BATE, COM 10% DE FOLGA? real = o que o Console mostra, dito por ele → a diferença (0,25 = 25%). Não bate: PROCURAR O MOTIVO, um aviso urgente"""
    contei = contado_claude(agora)
    if contei is None: return None
    dif = abs(real - contei) / max(real, contei, 0.01)
    if dif > FOLGA: avisa('titan-diferenca-%s' % _dia(agora).isoformat(), 'A conta do Claude não bate', 'eu contei US$ %s; o Console mostra US$ %s — procurar o motivo' % (dolares(contei), dolares(real)), grave=True)
    return dif


def dolares(x): return ('%.2f' % x).replace('.', ',')


if __name__ == '__main__':      # QUEM GASTA E NÃO É PYTHON (quem sobe uma imagem) pergunta e soma por aqui, com o crachá desta máquina
    import cracha, livro_das_cotas
    usar(livro_das_cotas.LivroNaNuvem(lambda projeto: cracha.de('argus', projeto))); o_que, cota, quanto = sys.argv[1], sys.argv[2], float(sys.argv[3]); t = TABELA[cota]
    if o_que == 'pode': sys.exit(None if pode(cota, quanto) else '%s: não cabe agora, ou não deu para ler o livro das cotas · %s' % (t['nome'], t['fecha']))
    usado = {'gastou': gastou, 'tem': tem}[o_que](cota, quanto); print('%s: %s' % (t['nome'], 'não deu para escrever no livro das cotas' if usado is None else '%s de %s %s' % (usado, t['limite'], t.get('unid', ''))))
