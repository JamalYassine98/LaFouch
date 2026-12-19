# PROVA do pedido "estuda" (pedido-estudar, dono 08/12): o estudo roda o script do projeto (só work/) no commit do main pedido, numa
# cópia só dos estudos, com o .log ao vivo e o .json do estado; um por vez; a voz vem primeiro; "Stella, para os estudos" para na hora.
# Tudo numa caixa e num projeto de mentira (git de verdade, em pasta temporária): nunca toca o D:\LaFouch\Stella nem o projeto.
import os, sys, json, time, glob, shutil, subprocess, tempfile
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(R, 'central')); import estuda as E

ok_ = tot = 0
def ok(nome, cond):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

T = tempfile.mkdtemp(prefix='prova-estuda-'); CX = os.path.join(T, 'caixa'); COP = os.path.join(T, 'copias')
os.makedirs(os.path.join(CX, 'pedidos'))
g = lambda *a, cwd=None: subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True)
ORI, PROJ = os.path.join(T, 'origem.git'), os.path.join(T, 'proj')
g('init', '-q', '--bare', '-b', 'main', ORI); g('clone', '-q', ORI, PROJ)
os.makedirs(os.path.join(PROJ, 'work', 'e')); os.makedirs(os.path.join(PROJ, 'src'))
open(os.path.join(PROJ, 'work', 'e', 'oi.py'), 'w').write(
    "import os, sys, time\nprint('oi', sys.argv[1:], os.environ.get('ESTUDO_DADOS'), flush=True)\n"
    "time.sleep(float(sys.argv[1]) if sys.argv[1:] else 0)\nprint('fim', flush=True)\n")
open(os.path.join(PROJ, 'work', 'e', 'quebra.py'), 'w').write("raise SystemExit(3)\n")
open(os.path.join(PROJ, 'src', 'x.py'), 'w').write("print('não')\n")
cfg = ['-c', 'user.name=prova', '-c', 'user.email=prova@x']
g('add', '-A', cwd=PROJ); g(*cfg, 'commit', '-qm', 'um', cwd=PROJ); g('push', '-q', 'origin', 'HEAD:main', cwd=PROJ)
C1 = g('rev-parse', 'HEAD', cwd=PROJ).stdout.strip()
g('switch', '-qc', 'lado', cwd=PROJ); open(os.path.join(PROJ, 'work', 'e', 'lado.py'), 'w').write("print(1)\n")
g('add', '-A', cwd=PROJ); g(*cfg, 'commit', '-qm', 'fora do main', cwd=PROJ); FORA = g('rev-parse', 'HEAD', cwd=PROJ).stdout.strip()
E.placa = lambda: None   # a placa de verdade não entra na prova (o dono pode estar jogando)
PY = sys.executable


def pede(pid, script, args=(), commit=C1):
    a = os.path.join(CX, 'pedidos', pid + '.json')
    json.dump({'id': pid, 'acao': 'estuda', 'dados': {'commit': commit, 'materia': 'voz', 'script': script, 'args': list(args), 'dados_de': '/dados', 'quem': 'PROVA'}}, open(a, 'w'))
    return a


def estado(pid): return json.load(open(os.path.join(CX, 'resultados', pid + '.json'), encoding='utf-8'))


def espera_fim(pid, s=20):
    t = time.time()
    while time.time() - t < s and E.rodando() == pid: time.sleep(0.2)
    return estado(pid)


# 1 · fora do combinado: recusa com o motivo, e o pedido sai da caixa (vai para feitos/)
for nome, script, commit in (('src/ recusado', 'src/x.py', C1), ('".." recusado', 'work/../src/x.py', C1), ('não-.py recusado', 'work/e/oi.sh', C1),
                             ('commit fora do main recusado', 'work/e/lado.py', FORA), ('commit inválido recusado', 'work/e/oi.py', 'main; rm -rf /')):
    pid = 'r-' + str(tot); r = E.comeca(CX, pede(pid, script, commit=commit), PY, PROJ, COP)
    ok(nome, r == 'erro' and estado(pid)['estado'] == 'erro' and estado(pid).get('motivo') and not os.path.exists(os.path.join(CX, 'pedidos', pid + '.json')))

# 2 · o caminho inteiro: roda na cópia do commit, os args e a pasta dos dados chegam, .log ao vivo, .json pronto, registro
# QUEM LIGA CONTA À CENTRAL (18/12): a escola de mentira anota o que o plantão conta — o programa oi.py não conta nada
sys.path.insert(0, os.path.join(R, 'escola')); import aula_ao_vivo; CONTOU = []
# A TRAVA DO NOME (19/12): com o módulo da escola já carregado NESTE programa, a porta do laboratório continua sendo a porta — o Argus pede
# `import ao_vivo` (central/vigia.abre_sala) e tem de receber a SalaNuvem (até 19/12 os dois arquivos chamavam-se ao_vivo e ele recebia o da escola)
sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'setor_app')); import ao_vivo as _porta
_TRAVA_NOME = hasattr(_porta, 'SalaNuvem') and not hasattr(aula_ao_vivo, 'SalaNuvem') and hasattr(aula_ao_vivo, 'Aula')
class _Aula:
    def __init__(s, materia, nome, total, log=print, grava=None, faz='aula'): s.x = (materia, nome, total, faz); s.fila = s
    def passo(s, n): CONTOU.append(('comeco',) + s.x)
    def put(s, v): pass
aula_ao_vivo.Aula = _Aula; aula_ao_vivo.fecha = lambda *a, **k: CONTOU.append(('fim',)); aula_ao_vivo.conta_boletim = lambda *a, **k: None
r = E.comeca(CX, pede('a', 'work/e/oi.py', ['1']), PY, PROJ, COP); time.sleep(0.5)
ok('TODO estudo que começa aparece na Central sozinho (o programa não conta nada): a matéria, o nome e o que ela faz', CONTOU == [('comeco', 'voz', 'oi.py 1', 0, 'treino')])
ok('A TRAVA DO NOME (19/12): com a peça da escola carregada, a porta do laboratório continua tendo a SalaNuvem (o Argus entra na mesa)', _TRAVA_NOME)
ok('começa: rodando', r == 'rodando' and estado('a')['estado'] == 'rodando' and estado('a')['commit'] == C1)
ok('roda na cópia dos estudos (não no projeto)', os.path.isfile(os.path.join(COP, C1[:12], 'work', 'e', 'oi.py')))
# 3 · um por vez: o segundo espera na caixa
r2 = E.comeca(CX, pede('b', 'work/e/oi.py'), PY, PROJ, COP)
ok('um por vez: o segundo espera e fica na caixa', r2 == 'esperando' and os.path.exists(os.path.join(CX, 'pedidos', 'b.json')) and 'outro estudo' in estado('b')['motivo'])
v = espera_fim('a')
log = open(os.path.join(CX, 'resultados', 'a.log'), encoding='utf-8').read()
ok('pronto, com os args e os dados no log', v['estado'] == 'pronto' and "oi ['1'] /dados" in log and 'fim' in log and v.get('fim') and v.get('comeco'))
reg = [json.loads(l) for l in open(os.path.join(CX, 'estudos', 'registro.jsonl'), encoding='utf-8')]
ok('registro: quem, script, commit, minutos', reg[-1]['id'] == 'a' and reg[-1]['quem'] == 'PROVA' and reg[-1]['commit'] == C1 and reg[-1]['minutos'] is not None)
# 4 · a voz vem primeiro
json.dump({'id': 'v', 'setor': 'voz'}, open(os.path.join(CX, 'pedidos', 'v.json'), 'w'))
ok('voz na caixa: o estudo espera', E.comeca(CX, os.path.join(CX, 'pedidos', 'b.json'), PY, PROJ, COP) == 'esperando' and 'voz' in estado('b')['motivo'])
os.remove(os.path.join(CX, 'pedidos', 'v.json'))
# 5 · erro do script = estado erro com o código de saída
E.comeca(CX, pede('q', 'work/e/quebra.py'), PY, PROJ, COP); v = espera_fim('q')
ok('script que falha: erro, saiu 3', v['estado'] == 'erro' and v['saiu'] == 3)
# 6 · "Stella, para os estudos": para o que roda na hora e o que espera sai da caixa
os.remove(os.path.join(CX, 'pedidos', 'b.json')); E.comeca(CX, pede('longo', 'work/e/oi.py', ['60']), PY, PROJ, COP); pede('fila', 'work/e/oi.py')
t = time.time(); n = E.para(CX)
ok('para na hora (o que roda e o que esperava)', n == 2 and estado('longo')['estado'] == 'parado' and estado('fila')['estado'] == 'parado'
   and time.time() - t < 10 and E.rodando() is None and not glob.glob(os.path.join(CX, 'pedidos', '*.json')))
ok('"Stella, para os estudos" é a ordem; "para de falar" não', bool(E.PARA_ORDEM.match('Stella, para os estudos')) and bool(E.PARA_ORDEM.match('para os estudos!'))
   and not E.PARA_ORDEM.match('Stella, para de falar'))
p = E.pede_parar(CX); ok('o pedido de parar vai para a caixa', json.load(open(os.path.join(CX, 'pedidos', p + '.json')))['acao'] == 'para_estudos')
# 7 · religou no meio: o que ficou "rodando" vira erro com o motivo
json.dump({'id': 'orfao', 'estado': 'rodando'}, open(os.path.join(CX, 'resultados', 'orfao.json'), 'w'))
time.sleep(0.5); ok('e todo estudo que termina some da Central (o fim contado por quem liga)', ('fim',) in CONTOU and CONTOU[0][0] == 'comeco')
E.arruma(CX, COP); ok('plantão religado: o estudo órfão conta por quê', estado('orfao')['estado'] == 'erro' and 'religou' in estado('orfao')['motivo'])

for d in glob.glob(os.path.join(COP, '*')): g('-C', PROJ, 'worktree', 'remove', '--force', d)
shutil.rmtree(T, ignore_errors=True)
try: E.valida({'dados': {'commit': 'abcdef1', 'script': 'work/x.py'}}); sem = False
except ValueError as e: sem = 'matéria' in str(e)
ok('G2: estudo sem matéria é recusado (um método só: a matéria diz o python e a pasta)', sem)
print('%d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
