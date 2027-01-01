"""O QUE É COM O SENHOR: ela o chama no chat, uma vez só, com as palavras dela; e, quando ele responde, ela lê e anota.

    chama: o pedido, a pergunta ou o recado que esperam vão ao chat, e o celular avisa. Ele falou enquanto ela escrevia? a conversa seguiu, e o recado não entra por cima dela
    ouviu: depois de cada fala dele com ela, e no começo do tempo livre: ELE RESPONDEU AO QUE ELA PEDIU? (intelecto.respondeu) → uma página, e a marca na que esperava"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re, threading, time
import personalidade
from . import diario


def chama(CX, P, log=print):
    """não deu (sem internet): vai na próxima vez que ela olhar"""
    import dono, saida
    for p in (diario.aberto(P), diario.aberto(P, 'perguntar'), diario.aberto(P, 'falar')):
        if not p or not p.get('recado') or p.get('chamou'): continue
        if dono.ultima(CX)[0] > diario.hora(p): diario.marca(CX, p, resposta=diario.SEGUIU); continue
        try: foi = saida.chama_o_dono(casa.STELLA, p['recado'], 'stella-' + re.sub(r'\D', '', p['em']), CX)
        except Exception as x: log('o recado dela ainda não foi ao chat: %s' % str(x)[:160]); continue
        diario.marca(CX, p, chamou=foi); log('ela chamou o senhor no chat: "%s"' % p['recado'])


_OUVE = threading.Lock()


def ouviu(CX=None, log=print):
    """lê as falas dele de onde parou (leu), até uma responder"""
    CX = CX or casa.pc_central()
    with _OUVE:
        P = diario.paginas(CX); chama(CX, P, log); E = [p for p in (diario.aberto(P), diario.aberto(P, 'perguntar')) if p and p.get('chamou')]
        if not E: return
        import conversa; T = [x for x in conversa._todas(casa.STELLA) if x.get('texto') and x.get('em')]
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
