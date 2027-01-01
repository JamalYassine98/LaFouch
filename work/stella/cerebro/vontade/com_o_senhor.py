"""O QUE É COM O SENHOR: ela o chama no chat, uma vez só, com as palavras dela; e, quando ele responde, ela lê e anota.

    chama: o pedido, a pergunta ou o recado que esperam vão ao chat, e o celular avisa. Ele falou enquanto ela escrevia? a conversa seguiu, e o recado não entra por cima dela
    ouviu: depois de cada fala dele com ela, e no começo do tempo livre: ELE RESPONDEU AO QUE ELA PEDIU? (intelecto.respondeu) → uma página, e a marca na que esperava
    O AVISO COM HORA MARCADA (“me avisa às 14:26”): guarda_a_hora → arma: o mais perto fica armado, e ele mesmo acorda → na_hora: ela escreve ao senhor. Nada pergunta as horas de tempo em tempo"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import datetime, re, threading, time
import personalidade
from . import diario


def _ao_chat(CX, p):
    """a página vai ao chat, com o nome dela: a mesma não vai duas vezes → a hora em que foi"""
    import saida; return saida.chama_o_dono(casa.STELLA, p['recado'], 'stella-' + re.sub(r'\D', '', p['em']), CX)


def chama(CX, P, log=print):
    """não deu (sem internet): vai na próxima vez que ela olhar"""
    import dono
    for p in (diario.aberto(P), diario.aberto(P, 'perguntar'), diario.aberto(P, 'falar')):
        if not p or not p.get('recado') or p.get('chamou'): continue
        if dono.ultima(CX)[0] > diario.hora(p): diario.marca(CX, p, resposta=diario.SEGUIU); continue
        try: foi = _ao_chat(CX, p)
        except Exception as x: log('o recado dela ainda não foi ao chat: %s' % str(x)[:160]); continue
        diario.marca(CX, p, chamou=foi); log('ela chamou o senhor no chat: "%s"' % p['recado'])


# ── O AVISO COM HORA MARCADA ──────────────────────────────────────────────────────────────────────

DIAS = ('segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo')
ATRASOU = 120                   # segundos: passou disto (o PC estava desligado), ela diz que chegou atrasada
_DESPERTA = {'timer': None}     # o aviso que está armado agora
_AVISA, _ARMA = threading.Lock(), threading.Lock()


def a_hora(r, agora=None):
    """o que ela leu na fala dele ({minutos: daqui a quantos; ou dia e hora}) → a hora, ou None: não dá para saber qual é. A conta é do programa: “às 7”, dito às 9, é amanhã; o dia da semana é o
    próximo; a que acabou de passar, enquanto ela pensava, é agora"""
    t = agora or datetime.datetime.now(); n = re.match(r'\s*(\d+)', str(r.get('minutos') or '')); m = re.match(r'\s*(\d{1,2})(?:\D+(\d{2}))?', str(r.get('hora') or '')); dia = casa.sem_acento(r.get('dia')).lower().strip()
    if n and int(n[1]): return (t + datetime.timedelta(minutes=int(n[1]))).replace(microsecond=0)
    try:
        h = t.replace(hour=int(m[1]), minute=int(m[2] or 0), second=0, microsecond=0); d = re.match(r'(\d{1,2})/(\d{1,2})', dia)
        if d: h = h.replace(day=int(d[1]), month=int(d[2])); return h if h > t else h.replace(year=h.year + 1)
    except (TypeError, ValueError): return None
    semana = next((k for k, x in enumerate(DIAS) if casa.sem_acento(x)[:5] == dia[:5]), None)
    h += datetime.timedelta(days=(semana - t.weekday()) % 7 if semana is not None else 2 if dia.startswith('depois') else 1 if dia.startswith('amanha') else 0)
    return h if h > t - datetime.timedelta(minutes=10) else h + datetime.timedelta(days=7 if semana is not None else 1)


def em_palavras(h, agora=None):
    """a hora como se diz: “hoje, às 14:26”"""
    n = (h.date() - (agora or datetime.datetime.now()).date()).days; return '%s, às %s' % ({0: 'hoje', 1: 'amanhã'}.get(n, '%s, %s' % (DIAS[h.weekday()], h.strftime('%d/%m'))), h.strftime('%H:%M'))


def guarda_a_hora(CX, h, recado, quis, log=print):
    """O AVISO FICA NO CADERNO, junto da vontade dela, já com as palavras que ela vai escrever; e fica armado"""
    P = diario.paginas(CX); diario.escreve(CX, {'em': diario.quando(), 'motivo': P[-1].get('motivo') if P else None, 'escolha': 'esperar', 'sobre': 'aviso', 'hora': h.strftime('%Y-%m-%dT%H:%M:%S'), 'quero': quis.get('quero'), 'porque': quis.get('porque'), 'tinta': recado, 'recado': recado}, log)
    arma(CX, log)


def arma(CX=None, log=print):
    """o mais perto de chegar fica armado. Chama quem guarda um, e o plantão quando liga (tempo_livre.aconteceu): o que passou com o PC desligado, ou sem internet, vai já"""
    CX = CX or casa.pc_central()
    if _arma_o_proximo(CX, log): threading.Thread(target=na_hora, args=(CX, log), daemon=True).start()


def _falta(p): return datetime.datetime.strptime(p['hora'], '%Y-%m-%dT%H:%M:%S').timestamp() - time.time()


def _arma_o_proximo(CX, log):
    """→ True: há um que já passou da hora"""
    M = diario.marcados(diario.paginas(CX)); F = [s for s in map(_falta, M) if s > 0]
    with _ARMA:
        if _DESPERTA['timer']: _DESPERTA['timer'].cancel()
        t = _DESPERTA['timer'] = threading.Timer(F[0], na_hora, (CX, log)) if F else None
        if t: t.daemon = True; t.start()
    return len(F) < len(M)


def na_hora(CX, log=print):
    """CHEGOU A HORA: ela escreve ao senhor, no meio de qualquer coisa. Não deu: fica no caderno, e vai quando algo acordar o plantão"""
    with _AVISA:
        for p in diario.marcados(diario.paginas(CX)):
            s = _falta(p)
            if s > .5: continue
            if s < -ATRASOU: p = dict(p, recado='Cheguei atrasada, senhor: era para as %s. %s' % (p['hora'][11:16], p['recado']))
            try: diario.marca(CX, p, chamou=_ao_chat(CX, p), resposta=diario.SEGUIU); log('o aviso das %s foi ao chat: "%s"' % (p['hora'][11:16], p['recado']))
            except Exception as x: log('o aviso das %s ainda não foi ao chat: %s' % (p['hora'][11:16], str(x)[:160]))
    _arma_o_proximo(CX, log)


# ── ELE RESPONDEU AO QUE ELA PEDIU? ─────────────────────────────────────────────────────────────────

_OUVE = threading.Lock()


def ouviu(CX=None, log=print):
    """lê as falas dele de onde parou (leu), até uma responder"""
    CX = CX or casa.pc_central()
    with _OUVE:
        P = diario.paginas(CX); chama(CX, P, log); E = [p for p in (diario.aberto(P), diario.aberto(P, 'perguntar')) if p and p.get('chamou')]
        if not E: return
        import conversa; T = [x for x in conversa.todas(casa.STELLA) if x.get('texto') and x.get('em')]
        for p in E: _leu(CX, p, T, log)


def _leu(CX, p, T, log):
    import intelecto
    diz = lambda x: ('dono' if x.get('de') == 'dono' else 'robô', ' '.join(x['texto'].split())[:500]); pediu = p['escolha'] == 'pedir'; r = None; F = [n for n, x in enumerate(T) if x.get('de') == 'dono' and x['em'] > (p.get('leu') or p['chamou'])]
    for n in F:
        fio = [diz(x) for x in T[:n] if x['em'] >= p['chamou']][-12:]; fala = diz(T[n])[1]; r = intelecto.respondeu(p['recado'], fio, fala, pediu)
        if r in ('outra coisa', p.get('resposta')): r = None      # (o mesmo "ainda não" outra vez já está no caderno)
        if r: break
    if r: log('o senhor respondeu ao que ela %s: %s — ela anotou: "%s"' % ('pediu' if pediu else 'perguntou', r, _anota(CX, p, fio + [('dono', fala)], fala if r == 'respondeu' else r, pediu, log)))
    if F: diario.marca(CX, p, leu=T[n]['em'], **({'resposta': r} if r else {}))


def _anota(CX, p, fio, respondeu, pediu, log):
    import intelecto; t = time.time()
    c = intelecto.caderno(personalidade.para_falar(casa.STELLA), 'anotar o que o senhor respondeu', 'O QUE VOCÊ %s NO CHAT: %s\n\nA CONVERSA:\n%s\n\nO QUE ELE RESPONDEU: %s' % ('PEDIU' if pediu else 'PERGUNTOU', p['recado'], '\n'.join('%s: %s' % x for x in fio), respondeu))
    diario.escreve(CX, {'em': diario.quando(), 'motivo': diario.paginas(CX)[-1].get('motivo'), 'escolha': 'anotar', 'sobre': 'resposta: ' + p['em'], 'lapis': c.get('lapis'), 'tinta': c.get('tinta'), 's': round(time.time() - t, 1)}, log)
    return c.get('tinta')
