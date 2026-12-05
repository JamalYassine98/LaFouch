# PROVA · Fila 123 Teste ao vivo: a conversa da sessão com a sala, contra um APARELHO DE MENTIRA (sem nuvem, sem celular).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'setor_app'))
import ao_vivo as A
ok = []; def_ = lambda nome, c: ok.append((nome, bool(c)))
def aparelho(o):   # responde como o app: a tela muda com 'view', 'foto' devolve o caminho da foto
    aparelho.tela = o.get('id', getattr(aparelho, 'tela', 'inicio')) if o['faz'] == 'view' else getattr(aparelho, 'tela', 'inicio')
    r = {'n': o['n'], 'ok': True, 'tela': aparelho.tela, 'ms': 5}
    if o['faz'] == 'foto': r['foto'] = 'salas/123456/fotos/%04d.jpg' % o['n']
    if o['faz'] == 'toca' and o['nome'] == 'não existe': r = {'n': o['n'], 'ok': False, 'erro': 'não achei "não existe"', 'tela': aparelho.tela}
    return r
cal = lambda *a, **k: None
r = A.roda(A.SalaMemoria('123456', aparelho), [{'faz': 'view', 'id': 'mesa'}, {'faz': 'foto'}, {'faz': 'toca', 'nome': 'Argus'}], log=cal)
def_('3 ordens certas = 3 respostas', len(r['feitas']) == 3 and not r['falhas'])
def_('a foto volta com o caminho da sala', r['feitas'][1].get('foto') == 'salas/123456/fotos/0002.jpg')
def_('a tela acompanha a ordem view', r['feitas'][1]['tela'] == 'mesa')
r = A.roda(A.SalaMemoria('123456', aparelho), [{'faz': 'eval', 'js': 'alert(1)'}, {'faz': 'espera', 'ms': 60000}, {'faz': 'toca'}, {'faz': 'foto', 'x': 1}, {'faz': 'coleta', 'modo': 'tudo'}], log=cal)
def_('ordem fora do vocabulário nunca sai', [f['erro'] for f in r['falhas']] == ['fora do vocabulário', 'espera acima de 10000 ms', 'falta nome', 'campo estranho: x', 'coleta só "retrato"'] and not r['feitas'])
r = A.roda(A.SalaMemoria('123456', aparelho), [{'faz': 'toca', 'nome': 'não existe'}], log=cal)
def_('erro do aparelho vira falha com o motivo', r['falhas'] and r['falhas'][0].get('erro', '').startswith('não achei'))
s = A.SalaMemoria('123456', aparelho); s.entra()
try: A.roda(s, [{'faz': 'foto'}], log=cal); def_('sala já ligada não abre de novo', False)
except SystemExit: def_('sala já ligada não abre de novo', True)
class Parada(A.SalaMemoria):
    def manda(self, n, o): self.estado = 'parada'
r = A.roda(Parada('123456', aparelho), [{'faz': 'foto'}, {'faz': 'foto'}], espera=3, log=cal)
def_('"Parar o teste" do dono para a sessão no passo', r.get('parada') == 1)
def_('o projeto é só o de teste', A.PROJETO == 'lafouch-teste')
def_('a conversão do Firestore vai e volta', A._py(A._val({'a': [1, 'x', True, None], 'b': 2.5})) == {'a': [1, 'x', True, None], 'b': 2.5})
for n, c in ok: print(('OK   ' if c else 'FALHA ') + n)
print('%d/%d' % (sum(c for _, c in ok), len(ok))); sys.exit(0 if all(c for _, c in ok) else 1)
