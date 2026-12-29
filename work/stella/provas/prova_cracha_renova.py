# PROVA: na mesa sem prazo, o crachá de cada um se renova sozinho (o login do Firebase vence em 1 h; a mesa não — 07/12 00:52)
import json, os, sys, tempfile, time
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'robos/argus/setor_app')]
os.environ['MESA_PORTAS'] = tempfile.mkdtemp()
import ao_vivo as A
A.PORTAS = os.environ['MESA_PORTAS']
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
velha = {'token': 't', 'vence': (time.time() - 600) * 1000}
A.guarda_porta('123456', 'CLAUDINHO', velha); v(A.porta_guardada('123456', 'CLAUDINHO') is None, 'porta de mais de 1 h SEM o renovar: não serve (o token de entrada venceu)')
A.guarda_porta('123456', 'CLAUDINHO', dict(velha, renova='r1')); v(A.porta_guardada('123456', 'CLAUDINHO') is not None, 'com o renovar, a porta serve depois da 1ª hora (a mesa não tem prazo)')
v(A.porta_guardada('654321', 'CLAUDINHO') is None, 'porta de outra mesa nunca serve')
S = A.SalaNuvem('123456', sessao='CLAUDINHO'); chamou = []
S.renova, S.tok_vence, S.token = 'r1', time.time() + 60, 'velho'
S._renova = lambda: (chamou.append(1), setattr(S, 'token', 'novo'), setattr(S, 'tok_vence', time.time() + 3600))
import urllib.request
class R_:
    def __init__(s, h): s.h = h
    def read(s): return b'{}'
    def __enter__(s): return s
    def __exit__(s, *a): pass
vistos = []
urllib.request.urlopen = lambda r, timeout=20: (vistos.append(r.headers.get('Authorization')), R_(r))[1]
A.json.load = lambda f: {}
S._pede('GET', 'https://x/documents/salas/123456')
v(chamou == [1] and vistos[-1] == 'Bearer novo', 'a 5 min de vencer, ele renova ANTES do pedido e já usa o crachá novo')
S._pede('GET', 'https://x/documents/salas/123456'); v(chamou == [1], 'crachá novo: não renova de novo à toa')
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
