# PROVA: o corpo do Argus sobrevive ao PC religar (dono 06/12 22:52 — a Stella religou e o Argus sumiu da mesa aberta).
# 21/12 (dono 18:08: "as ordens disparadas POR LÓGICA não por TEMPO"): sem batida nem prazo — a linha viva do corpo (vigia.vivo) e a sala
# marcada acabada (vigia.ultima) decidem; só um sala_entra novo desmarca.
import json, os, sys, tempfile, threading
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'central'), os.path.join(R, 'robos/argus/setor_app')]
import ponte_stella as P, vigia
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
class Sala:
    def __init__(s, d): s.d = d
    def entra(s): pass
    def sala(s): return s.d
def caixa(u):
    CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala'))
    if u is not None: json.dump(u, open(vigia.ultima_arq(CX), 'w'))
    return CX
def caso(u, sala):
    CX = caixa(u); L = []
    r = P.retoma(CX, lambda t: None, abre=lambda c: Sala(sala), liga=lambda c, cx: L.append(c))
    return r, L, vigia.ultima(CX)
aberta = {'estado': 'ligada'}
r, L, u = caso({'codigo': '977556'}, aberta); v(r and L == ['977556'], 'PC religou com a sala aberta → o corpo volta sozinho')
r, L, u = caso({'codigo': '977556'}, {'estado': 'parada'}); v(not L and u.get('fechada'), 'sala acabada → não volta e marca para não tentar mais')
r, L, u = caso({'codigo': '977556', 'fechada': True}, aberta); v(not L, 'já marcada acabada → nem pergunta à nuvem')
r, L, u = caso(None, aberta); v(not r and not L, 'nunca houve sala → nada')
class Rec:
    def entra(s): raise SystemExit('a sala não abriu: código errado, vencido ou já em uso')
CX = caixa({'codigo': '977556'})
try: P.retoma(CX, lambda t: None, abre=lambda c: Rec(), liga=lambda c, cx: None)
except SystemExit: pass
v(vigia.ultima(CX).get('fechada') and P.retoma(CX, lambda t: None, abre=lambda c: 1 / 0, liga=lambda c, cx: None) is False, 'a sala recusou → marcada; a próxima volta não tenta de novo (o laço de "códigos errados")')
ev = threading.Event(); th = threading.Thread(target=ev.wait, daemon=True); th.start(); vigia.ATIVO['977556'] = th
v(P.retoma(caixa({'codigo': '977556'}), lambda t: None, abre=lambda c: 1 / 0, liga=lambda c, cx: 1 / 0) is False, 'corpo VIVO (a linha) → a ponte não entra de novo nem abre outro')
ev.set(); th.join(); v(not vigia.vivo('977556'), 'o corpo que acabou deixa de contar como vivo')
import importlib; vigia.ATIVO['x'] = 1; importlib.reload(vigia); v(vigia.ATIVO.get('x') == 1, 'o código novo sem religar não esquece os corpos vivos'); vigia.ATIVO.clear()
CX = caixa(None); P.atende(CX, {'acao': 'sala_entra', 'dados': {'codigo': '111111'}}, liga=lambda c, cx: None)
v(vigia.ultima(CX) == {'codigo': '111111'}, 'o sala_entra anota a sala mais nova (e desmarca a acabada)')
sys.path.insert(0, os.path.join(R, 'cerebro', 'maos')); import aparelho, inspect
v('velho.put(None)' in inspect.getsource(aparelho.na_mesa), 'o corpo de uma sala antiga sai quando a sala nova chega (uma mão só)')
print('%d/%d' % (ok, tot)); sys.exit(ok != tot)
