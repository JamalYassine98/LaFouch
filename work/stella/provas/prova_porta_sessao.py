# PROVA · UM CRACHÁ POR SESSÃO (Reunião parte 2, aprovada 05/12 17:26): o aparelho da sessão entra primeiro e guarda a porta nesta máquina
# (fora do projeto, só para o dono da máquina ler); as ordens da mesma sessão, na mesma sala, usam A MESMA porta (cada salaEntra abriria
# uma geração nova e derrubaria a câmera). Sala vencida ou outra sala = porta nova. Sem rede: o urlopen é de mentira.
import io, json, os, stat, sys, tempfile, time, urllib.request
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
os.environ['MESA_PORTAS'] = tempfile.mkdtemp()
sys.path.insert(0, L + '/work/stella/robos/argus/setor_app'); import ao_vivo as A
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
PEDIDOS = []; VENCE = [time.time() + 3600]
class R(io.BytesIO): pass
def falso(req, timeout=0):
    u = req.full_url; PEDIDOS.append(u.split('?')[0].rsplit('/', 1)[-1])
    if u.endswith('/salaEntra'): return R(json.dumps({'ok': True, 'sala': json.loads(req.data)['codigo'], 'vence': int(VENCE[0] * 1000), 'uid': 'u', 'token': 'cracha-%d' % len(PEDIDOS)}).encode())
    if 'signInWithCustomToken' in u: return R(json.dumps({'idToken': 'id-' + json.loads(req.data)['token']}).encode())
    return R(b'{}')
urllib.request.urlopen = falso
a = A.SalaNuvem('111111', sessao='CLAUDINHO'); a.entra(guarda=True)
caso('o aparelho entra: 1 salaEntra', PEDIDOS.count('salaEntra') == 1)
f = os.path.join(os.environ['MESA_PORTAS'], 'CLAUDINHO.json')
caso('a porta fica nesta máquina só para o dono dela ler (600)', stat.S_IMODE(os.stat(f).st_mode) == 0o600)
b = A.SalaNuvem('111111', sessao='CLAUDINHO'); b.entra()
caso('as ordens da mesma sessão usam A MESMA porta (nenhuma geração nova)', PEDIDOS.count('salaEntra') == 1 and b.porta['token'] == a.porta['token'])
c = A.SalaNuvem('111111', sessao='OLHO1'); c.entra()
caso('outra sessão: porta própria', PEDIDOS.count('salaEntra') == 2)
d = A.SalaNuvem('222222', sessao='CLAUDINHO'); d.entra()
caso('outra sala: porta nova', PEDIDOS.count('salaEntra') == 3)
json.dump({'codigo': '111111', 'porta': dict(a.porta, vence=int((time.time() + 10) * 1000))}, open(f, 'w'))
e = A.SalaNuvem('111111', sessao='CLAUDINHO'); e.entra()
caso('porta quase vencida (menos de 30 s): porta nova', PEDIDOS.count('salaEntra') == 4)
open(f, 'w').write('lixo')
g = A.SalaNuvem('111111', sessao='CLAUDINHO'); g.entra()
caso('arquivo estragado: porta nova, sem quebrar', PEDIDOS.count('salaEntra') == 5)
print('\n'.join(casos)); print('prova_porta_sessao: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
