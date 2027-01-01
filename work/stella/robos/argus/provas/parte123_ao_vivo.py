# PROVA · Fila 123 Teste ao vivo: a conversa da sessão com a sala, contra um APARELHO DE MENTIRA (sem nuvem, sem celular).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'setor_app'))
import sala_do_app as A
import valores


class SalaMemoria:
    """A mesma sala, em memória, para as provas: um aparelho de mentira responde às ordens como o app responderia."""
    inicio = 0
    def __init__(self, codigo, aparelho):
        self.codigo, self.aparelho, self.R, self.estado = codigo, aparelho, {}, 'esperando'
    def entra(self):
        if self.estado != 'esperando': raise SystemExit('a sala não abriu: já em uso')
        self.estado = 'ligada'
    def sala(self): return {'estado': self.estado, 'versao': 'mentira'}
    def manda(self, n, ordem): self.R[n] = self.aparelho(dict(ordem, n=n))
    def resposta(self, n): return self.R.get(n)
    def mensagens(self): return []


ok = []; def_ = lambda nome, c: ok.append((nome, bool(c)))
def aparelho(o):   # responde como o app: a tela muda com 'view', 'foto' devolve o caminho da foto
    aparelho.tela = o.get('id', getattr(aparelho, 'tela', 'inicio')) if o['faz'] == 'view' else getattr(aparelho, 'tela', 'inicio')
    r = {'n': o['n'], 'ok': True, 'tela': aparelho.tela, 'ms': 5}
    if o['faz'] == 'foto': r['foto'] = 'salas/123456/fotos/%04d.jpg' % o['n']
    if o['faz'] == 'toca' and o['nome'] == 'não existe': r = {'n': o['n'], 'ok': False, 'erro': 'não achei "não existe"', 'tela': aparelho.tela}
    return r
cal = lambda *a, **k: None
r = A.roda(SalaMemoria('123456', aparelho), [{'faz': 'view', 'id': 'mesa'}, {'faz': 'foto'}, {'faz': 'toca', 'nome': 'Argus'}], log=cal)
def_('3 ordens certas = 3 respostas', len(r['feitas']) == 3 and not r['falhas'])
def_('a foto volta com o caminho da sala', r['feitas'][1].get('foto') == 'salas/123456/fotos/0002.jpg')
def_('a tela acompanha a ordem view', r['feitas'][1]['tela'] == 'mesa')
r = A.roda(SalaMemoria('123456', aparelho), [{'faz': 'eval', 'js': 'alert(1)'}, {'faz': 'espera', 'ms': 60000}, {'faz': 'toca'}, {'faz': 'foto', 'x': 1}, {'faz': 'coleta', 'modo': 'tudo'}], log=cal)
def_('ordem fora do vocabulário nunca sai', [f['erro'] for f in r['falhas']] == ['fora do vocabulário', 'espera acima de 10000 ms', 'falta nome', 'campo estranho: x', 'coleta só "retrato"'] and not r['feitas'])
r = A.roda(SalaMemoria('123456', aparelho), [{'faz': 'toca', 'nome': 'não existe'}], log=cal)
def_('erro do aparelho vira falha com o motivo', r['falhas'] and r['falhas'][0].get('erro', '').startswith('não achei'))
s = SalaMemoria('123456', aparelho); s.entra()
try: A.roda(s, [{'faz': 'foto'}], log=cal); def_('sala já ligada não abre de novo', False)
except SystemExit: def_('sala já ligada não abre de novo', True)
class Parada(SalaMemoria):
    def manda(self, n, o): self.estado = 'parada'
r = A.roda(Parada('123456', aparelho), [{'faz': 'foto'}, {'faz': 'foto'}], espera=3, log=cal)
def_('"Parar o teste" do dono para a sessão no passo', r.get('parada') == 1)
def_('o projeto é só o de teste', A.PROJETO == 'lafouch-teste')
def_('a conversão do Firestore vai e volta', valores.da_nuvem(valores.para_a_nuvem({'a': [1, 'x', True, None], 'b': 2.5})) == {'a': [1, 'x', True, None], 'b': 2.5})
# a faxina da mesa (COFRE f128) passa ordens sem resposta para a sala nova com o mesmo nome: a sessão continua DEPOIS delas
_s = A.SalaNuvem('123456', sessao='OBRA'); _vistos = []
def _pede(m, u, c=None, auth=True):
    if '/ordens?' in u: return {'documents': [{'name': 'x/ordens/OBRA-0003'}, {'name': 'x/ordens/TRACO-0007'}, {'name': 'x/ordens/OBRA-0001'}]}
    if 'signInWithCustomToken' in u: return {'idToken': 't'}
    if 'commit' in u: _vistos.append(c['writes'][0]['update']['name'].rsplit('/', 1)[-1])
    return None
_s._pede = _pede
import urllib.request as _ur, io as _io
_orig = _ur.urlopen; _ur.urlopen = lambda *a, **k: _io.BytesIO(b'{"ok":true,"token":"c","vence":1}')
try:
    _s.entra(); _s.manda(_s.inicio + 1, {'faz': 'foto'})
finally: _ur.urlopen = _orig
def_('depois da faxina, a numeração continua depois das ordens passadas (OBRA-0004, não OBRA-0001)', _s.inicio == 3 and _vistos == ['OBRA-0004'])
for n, c in ok: print(('OK   ' if c else 'FALHA ') + n)
print('%d/%d' % (sum(c for _, c in ok), len(ok))); sys.exit(0 if all(c for _, c in ok) else 1)
