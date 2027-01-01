import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A RECEITA COM UM PROGRAMA (dono 21/12 18:53 e 22:28): só o que LÊ roda sozinho; o que muda, a rede e as chaves param; a fala volta inteira ao fio.
import os, json, tempfile
sys.path[:0] = [casa.cerebro(), casa.central(), casa.memoria(), casa.robo('argus', 'motor')]
from fonte import programa as P, ferramentas as F
R = []
def ok(n, v, x=''): R.append(bool(v)); print('ok   ' if v else 'FALHA', n, '' if v else x)
roda = lambda c: P.roda({'programa': 'x.py', 'codigo': c})
ok('o que já existe roda (o boletim)', P.roda({'programa': 'work/stella/central/estuda.py', 'args': ['notas']})[0])
ok('o que ela fez e só lê, roda', roda("import casa, os\nprint(len(os.listdir(casa.escola())))")[0])
alvo = os.path.join(tempfile.mkdtemp(), 'x')
for n, c in (('gravar (mesmo escondido num try)', "try:\n open(%r, 'w').write('a')\nexcept BaseException: pass\nprint(1)" % alvo), ('apagar', "import os\nos.remove(%r)" % alvo), ('abrir uma porta nesta máquina', "import socket\ns = socket.socket()\ns.bind(('127.0.0.1', 0))"),
             ('outro programa', "import subprocess\nsubprocess.run(['ls'])"), ('as chaves', "open('/x/chaves/a.txt')")): ok('para: ' + n, not roda(c)[0] and not os.path.exists(alvo), roda(c))
ok('as chaves do ambiente não chegam a ele', roda("import os\nprint([k for k in os.environ if 'KEY' in k or 'TOKEN' in k])") == (True, '[]'))
ok('fora do projeto não existe', P.existe('/etc/passwd') is None and P.existe('work/../../a.py') is None)
passos = [{'programa': 'x.py', 'codigo': "print('recusado · não achei · tudo certo')"}]
ok('o que ele leu volta inteiro (a palavra "recusado" não é um passo que falhou)', F.consulta({'onde': 'maos', 'busca': 'x', 'quem': 'ARGUS', 'passos': passos}).endswith('tudo certo'))
ok('sem o carimbo do dono, nada roda', F.consulta({'onde': 'maos', 'busca': 'x', 'passos': passos}).startswith('não achei nada'))
import fio_da_conversa, conversa
conversa.arquivo = lambda r: __file__; conversa.todas = lambda r: [{'em': '2026-12-21T%02d' % i, 'lugar': 'sala', 'de': r, 'texto': str(i) + 'a' * 1200} for i in range(8)] if r == 'argus' else []
f = fio_da_conversa.fio('argus'); ok('o fio: a fala mais nova inteira, e o todo cabe', len(f[-1][1]) > 1200 and sum(len(t) for _, t in f) <= fio_da_conversa.FIO_LETRAS + 8 * 200 and [t[0] for _, t in f] == list('01234567'), [len(t) for _, t in f])
print('RESULTADO: %d/%d' % (sum(R), len(R))); sys.exit(0 if all(R) else 1)
