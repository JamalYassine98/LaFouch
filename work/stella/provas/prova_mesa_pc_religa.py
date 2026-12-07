# PROVA: a mesa sobrevive ao PC religar (dono 06/12 22:52 — a Stella religou e o Argus sumiu da mesa aberta)
import json, os, sys, tempfile, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(R, 'central'), os.path.join(R, 'robos/argus/setor_app')]
import ponte_stella as P
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
class Sala:
    def __init__(s, d): s.d = d
    def entra(s): pass
    def sala(s): return s.d
def caso(bat, sala, agora=1000.0):
    CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala'))
    import vigia
    if bat is not None: json.dump({'codigo': bat['codigo']}, open(vigia.ultima_arq(CX), 'w')); json.dump(bat, open(vigia.bate_arq(CX, bat['codigo']), 'w'))
    L = []; r = P.retoma(CX, lambda t: None, abre=lambda c: Sala(sala), liga=lambda c, ve, cx: L.append((c, ve)), agora=lambda: agora)
    return r, L, (json.load(open(vigia.bate_arq(CX, bat['codigo']))) if bat is not None else None)
aberta = {'estado': 'ligada', 'vence': '1970-01-01T01:00:00Z'}   # 3600 s
r, L, b = caso({'codigo': '977556', 'batida': 900}, aberta); v(r and L == [('977556', 3600.0)], 'PC religou com a mesa aberta → o Argus volta sozinho, com o prazo da sala')
r, L, b = caso({'codigo': '977556', 'batida': 990}, aberta); v(not r and not L, 'o vigia ainda bate (há 10 s) → não entra de novo (nunca dois Argus)')
r, L, b = caso({'codigo': '977556', 'batida': 900}, {'estado': 'desligada', 'vence': '1970-01-01T01:00:00Z'}); v(not L and b.get('fechada'), 'mesa fechada → não volta e marca para não tentar mais')
r, L, b = caso({'codigo': '977556', 'batida': 900}, {'estado': 'ligada', 'vence': '1970-01-01T00:10:00Z'}); v(not L and b.get('fechada'), 'mesa vencida → não volta')
r, L, b = caso({'codigo': '977556', 'batida': 900, 'fechada': True}, aberta); v(not L, 'já marcada fechada → nem pergunta à nuvem')
r, L, b = caso(None, aberta); v(not r and not L, 'nunca houve mesa → nada')
r, L, b = caso({'codigo': '977556', 'batida': 900}, aberta); v(b['batida'] == 1000.0, 'a tentativa marca a batida (uma por vez)')
import vigia
CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala'))
json.dump({'codigo': '111111'}, open(vigia.ultima_arq(CX), 'w')); v(vigia.ultima(CX) == '111111', 'a mesa mais nova fica anotada (o sala_entra)')
v(vigia.bate_arq(CX, '111111') != vigia.bate_arq(CX, '222222'), 'cada mesa tem a sua batida (dois vigias nunca se pisam)')
src = open(vigia.__file__, encoding='utf-8').read(); v("ultima(CX) not in ('', getattr(S, 'codigo', ''))" in src, 'o vigia de uma mesa antiga sai quando o senhor abre outra')
print('%d/%d' % (ok, tot)); sys.exit(ok != tot)
