# PROVA: o corpo do Argus sobrevive ao PC religar (dono 06/12 22:52 — a Stella religou e o Argus sumiu da mesa aberta)
import json, os, sys, tempfile, time
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'central'), os.path.join(R, 'robos/argus/setor_app')]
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
    L = []; r = P.retoma(CX, lambda t: None, abre=lambda c: Sala(sala), liga=lambda c, cx: L.append(c), agora=lambda: agora)
    return r, L, (json.load(open(vigia.bate_arq(CX, bat['codigo']))) if bat is not None else None)
aberta = {'estado': 'ligada'}
r, L, b = caso({'codigo': '977556', 'batida': 900}, aberta); v(r and L == ['977556'], 'PC religou com a mesa aberta → o Argus volta sozinho')
r, L, b = caso({'codigo': '977556', 'batida': 990}, aberta); v(not r and not L, 'o vigia ainda bate (há 10 s) → não entra de novo (nunca dois Argus)')
r, L, b = caso({'codigo': '977556', 'batida': 900}, {'estado': 'desligada'}); v(not L and b.get('fechada'), 'mesa fechada → não volta e marca para não tentar mais')
r, L, b = caso({'codigo': '977556', 'batida': 900}, {'estado': 'ligada', 'vence': '1970-01-01T00:10:00Z'}); v(r and L == ['977556'], 'o vence velho da sala não conta mais: ligada = viva (a mesa não tem prazo)')
r, L, b = caso({'codigo': '977556', 'batida': 900, 'fechada': True}, aberta); v(not L, 'já marcada fechada → nem pergunta à nuvem')
r, L, b = caso(None, aberta); v(not r and not L, 'nunca houve mesa → nada')
r, L, b = caso({'codigo': '977556', 'batida': 900}, aberta); v(b['batida'] == 1000.0, 'a tentativa marca a batida (uma por vez)')
import vigia, threading
class Rec:
    def entra(s): raise SystemExit('a sala não abriu: código errado, vencido ou já em uso')
class Trancada:
    def entra(s): raise SystemExit('a sala não abriu: muitos códigos errados — espere 10 min')
for S_, nome in ((Rec(), 'código recusado'), (Trancada(), 'sala trancada')):
    CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala')); b0 = {'codigo': '977556', 'batida': 900}
    json.dump({'codigo': '977556'}, open(vigia.ultima_arq(CX), 'w')); json.dump(b0, open(vigia.bate_arq(CX, '977556'), 'w'))
    try: P.retoma(CX, lambda t: None, abre=lambda c: S_, liga=lambda c, cx: None, agora=lambda: 1000.0)
    except SystemExit: pass
    r2 = P.retoma(CX, lambda t: None, abre=lambda c: 1/0, liga=lambda c, cx: None, agora=lambda: 1040.0)   # 40 s depois: se tentasse, daria ZeroDivisionError
    v(r2 is False, '%s → 30 s depois NÃO tenta de novo (o laço de "códigos errados")' % nome)
ev = threading.Event(); th = threading.Thread(target=ev.wait, daemon=True); th.start(); vigia.ATIVO['977556'] = th
CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala')); json.dump({'codigo': '977556'}, open(vigia.ultima_arq(CX), 'w')); json.dump({'codigo': '977556', 'batida': 900}, open(vigia.bate_arq(CX, '977556'), 'w'))
v(P.retoma(CX, lambda t: None, abre=lambda c: 1/0, liga=lambda c, cx: 1/0, agora=lambda: 1000.0) is False, 'vigia VIVO (só ocupado, batida velha) → a ponte não entra de novo nem abre outro')
ev.set(); th.join(); v(not vigia.vivo('977556'), 'vigia que acabou deixa de contar como vivo')
import importlib; vigia.ATIVO['x'] = 1; importlib.reload(vigia); v(vigia.ATIVO.get('x') == 1, 'o código novo sem religar não esquece os vigias vivos'); vigia.ATIVO.clear()
CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala'))
json.dump({'codigo': '111111'}, open(vigia.ultima_arq(CX), 'w')); v(vigia.ultima(CX) == '111111', 'a mesa mais nova fica anotada (o sala_entra)')
v(vigia.bate_arq(CX, '111111') != vigia.bate_arq(CX, '222222'), 'cada mesa tem a sua batida (dois vigias nunca se pisam)')
sys.path.insert(0, os.path.join(R, 'cerebro', 'maos')); import aparelho, inspect
v('velho.set()' in inspect.getsource(aparelho.na_mesa), 'o corpo de uma sala antiga sai quando a sala nova chega (uma mão só)')
print('%d/%d' % (ok, tot)); sys.exit(ok != tot)
