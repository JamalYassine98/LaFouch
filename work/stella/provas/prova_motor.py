import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# PROVA do MOTOR QUENTE da voz (conserto 05/12 13:08, dono: "vamos consertar esse problema do motor quente").
# O defeito: um motor ligado em 04/12 seguiu rodando depois da mudança da casa (05/12), por um caminho que já não existia,
# segurando a RAM e as pastas do Qwen — ninguém o desligava e o plantão o aceitava por estar "vivo".
# Trava: só vale o motor do código de hoje; o motor sai sozinho (mesmo parado) quando o código muda ou some; o plantão desliga
# o motor velho que não sai. Processos de verdade (o python daqui no lugar do venv do Windows).
import os, json, time, shutil, tempfile, subprocess, importlib.util as U, types

T = tempfile.mkdtemp(prefix='prova_motor_'); os.environ['ARGUS_CAIXA'] = os.path.join(T, 'caixa'); os.makedirs(os.environ['ARGUS_CAIXA'])
VOZ = casa.cerebro('voz')
CASA_T = os.path.join(T, os.path.relpath(casa.stella(), casa.raiz())); os.makedirs(os.path.join(CASA_T, 'cerebro')); os.symlink(casa.stella('casa.py'), os.path.join(CASA_T, 'casa.py'))   # a cópia mora numa casa (o código da voz acha a casa pelos pais)
COPIA = os.path.join(CASA_T, 'cerebro', 'voz'); IGN = shutil.ignore_patterns('__pycache__', '*.wav', '*.mp3', '*.npz')
shutil.copytree(VOZ, COPIA, ignore=IGN)
for v in (('intelecto', 'voz'), ('ouvido',)): shutil.copytree(casa.cerebro(*v), os.path.join(CASA_T, 'cerebro', *v), ignore=IGN)   # as vizinhas que o motor usa (motor_codigo.VIZINHAS)
s = U.spec_from_file_location('plantao_central', os.path.join(casa.central(), 'plantao.py')); P = U.module_from_spec(s); s.loader.exec_module(P)
P.casa = types.SimpleNamespace(**{k: getattr(casa, k) for k in dir(casa) if not k.startswith('_')}); P.casa.cerebro = lambda *m: COPIA if m == ('voz',) else casa.cerebro(*m)
sm = U.spec_from_file_location('motor_codigo', os.path.join(VOZ, 'motor_codigo.py')); MC = U.module_from_spec(sm); sm.loader.exec_module(MC)

R = []; PROCS = []
def caso(nome, ok): R.append((nome, bool(ok))); print(('ok   ' if ok else 'FALHA ') + nome, flush=True)
def vivo(pasta):
    try: return json.load(open(os.path.join(pasta, 'vivo')))
    except (OSError, ValueError): return {}
def anda(pid):
    try: os.kill(pid, 0); r = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True).stdout.strip(); return bool(r) and not r.startswith('Z')
    except OSError: return False
def espera(f, s):
    t = time.time()
    while time.time() - t < s:
        if f(): return True
        time.sleep(0.5)
    return f()

LOG = open(os.path.join(T, 'log.txt'), 'w+')
try:
    caso('1 a identidade do código é a mesma dos dois lados e muda com o código', MC.codigo(COPIA) == MC.codigo(VOZ) and MC.codigo(os.path.join(T, 'nada')) == '')
    c0 = MC.codigo(COPIA); a_ = os.path.join(CASA_T, 'cerebro', 'intelecto', 'voz', 'confere.py'); open(a_, 'a').write('\n# muda\n')
    caso('1b mudar o Intelecto que julga a voz também muda o motor (14/12: o motor usa as três pastas)', MC.codigo(COPIA) != c0); open(a_, 'w').write(open(casa.cerebro('intelecto', 'voz', 'confere.py')).read())

    pasta = P.motor('voz', sys.executable, lambda x: x, LOG); v1 = vivo(pasta or '')
    caso('2 o plantão liga o motor com o código de hoje', pasta and v1.get('codigo') == MC.codigo(COPIA) and anda(v1.get('pid', 0)))
    pasta2 = P.motor('voz', sys.executable, lambda x: x, LOG)
    caso('3 com o motor certo vivo, o plantão o reaproveita (nenhum segundo motor)', pasta2 == pasta and vivo(pasta).get('pid') == v1.get('pid'))

    # o motor atende um pedido (aqui um pedido inválido: ele responde o erro e segue vivo)
    open(os.path.join(pasta, 'entra', 'p1.json'), 'w').write(json.dumps({'pedido': os.path.join(T, 'nao-existe.json'), 'saida': T}))
    caso('4 o motor atende o pedido e segue vivo', espera(lambda: os.path.exists(os.path.join(pasta, 'sai', 'p1.json')), 20) and anda(v1['pid']))

    with open(os.path.join(COPIA, 'motor_codigo.py'), 'a') as f: f.write('\n# código novo (prova)\n')
    caso('5 o código mudou: o motor sai SOZINHO, mesmo parado (sem pedido)', espera(lambda: not anda(v1['pid']), 15) and not vivo(pasta))
    pasta3 = P.motor('voz', sys.executable, lambda x: x, LOG); v3 = vivo(pasta3 or '')
    caso('6 o plantão liga o motor novo, com o código novo', v3.get('codigo') == MC.codigo(COPIA) and v3.get('pid') != v1['pid'] and anda(v3.get('pid', 0)))

    # o defeito de 05/12: a pasta do código some (a casa mudou) com o motor rodando por ela
    SUME = os.path.join(CASA_T, 'ferramentas', 'voz_que_some'); shutil.copytree(COPIA, SUME); PS = os.path.join(T, 'caixa', 'motores', 'some')
    pr = subprocess.Popen([sys.executable, os.path.join(SUME, 'motor.py'), PS], stdout=LOG, stderr=subprocess.STDOUT); PROCS.append(pr)
    espera(lambda: vivo(PS).get('pid') == pr.pid, 20); shutil.rmtree(SUME)
    caso('7 a pasta do código sumiu (mudança da casa): o motor sai sozinho', espera(lambda: pr.poll() is not None, 15))

    # um motor VELHO (de antes do conserto: não sabe sair) vivo na pasta: o plantão pede, espera e o desliga, e liga o de hoje
    P.mata(v3['pid'], False); espera(lambda: not anda(v3['pid']), 10)
    PV = os.path.join(T, 'caixa', 'motores', 'voz')
    velho = subprocess.Popen([sys.executable, '-c', 'import json,os,time,sys\nwhile True:\n json.dump({"em": time.time(), "pid": os.getpid()}, open(sys.argv[1], "w")); time.sleep(2)',
                              os.path.join(PV, 'vivo')]); PROCS.append(velho)
    espera(lambda: vivo(PV).get('pid') == velho.pid, 10)
    t0 = time.time(); pasta4 = P.motor('voz', sys.executable, lambda x: x, LOG); v4 = vivo(pasta4 or '')
    LOG.seek(0); txt = LOG.read()
    caso('8 motor velho que não sai: o plantão o desliga em ~15 s e liga o de hoje',
         espera(lambda: velho.poll() is not None, 5) and v4.get('codigo') == MC.codigo(COPIA) and 'desligado pelo plantão' in txt and time.time() - t0 < 60)
    caso('9 o pedido de sair (para) não fica para o motor novo', not os.path.exists(os.path.join(PV, 'para')) and anda(v4.get('pid', 0)))
    # e SEM pedido de voz (a voz está parada): a volta do plantão aposenta o motor velho que ficou segurando a RAM (o caso de 05/12)
    PQ = os.path.join(T, 'caixa', 'motores', 'qwen'); os.makedirs(PQ)
    velho2 = subprocess.Popen([sys.executable, '-c', 'import json,os,time,sys\nwhile True:\n json.dump({"em": time.time(), "pid": os.getpid()}, open(sys.argv[1], "w")); time.sleep(2)',
                               os.path.join(PQ, 'vivo')]); PROCS.append(velho2)
    espera(lambda: vivo(PQ).get('pid') == velho2.pid, 10)
    P.confere_motores(LOG)
    caso('10 sem pedido nenhum, a volta do plantão desliga o motor velho e deixa o de hoje', espera(lambda: velho2.poll() is not None, 5) and anda(v4.get('pid', 0)) and vivo(PV).get('pid') == v4.get('pid'))
    # um ESTUDO começou (dono 14/12 22:34: "tire a voz da placa"): sai também o motor de HOJE; a próxima fala liga outro
    P.confere_motores(LOG, estudo=True)
    caso('11 o estudo começou: o motor de hoje sai da placa (e o plantão o esquece)', espera(lambda: not anda(v4.get('pid', 0)), 20) and 'voz' not in P.MOTORES)
    pasta5 = P.motor('voz', sys.executable, lambda x: x, LOG)
    caso('12 a próxima fala liga o motor de novo (a voz vem primeiro)', bool(pasta5) and anda(vivo(pasta5).get('pid', 0)))
finally:
    for pr in PROCS:
        if pr.poll() is None: pr.kill()
    for pr in P.MOTORES.values():
        if pr.poll() is None: pr.kill()
    shutil.rmtree(T, ignore_errors=True)
ok = all(v for _, v in R)
print('PROVA %s %d/%d' % ('OK' if ok else 'FALHOU', sum(v for _, v in R), len(R)))
sys.exit(0 if ok else 1)
