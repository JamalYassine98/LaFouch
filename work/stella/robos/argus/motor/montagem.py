import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · o Argus de HOJE por cima de um commit (um lugar só, para o plantão do PC e para o Argus da nuvem — Fase B).
# Quem confere é sempre o Argus de hoje, nunca o Argus velho que o commit carregava: o work/stella/robos/argus (retratos e provas
# também — o certo de hoje) e o work/kit (o simulador que ele usa para abrir o navegador). Os selos ficam de fora: só conta o que esta rodada der.
import os, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
PECAS = (('work/stella', ('__pycache__', 'saida', 'selos')), ('work/kit', ('__pycache__',)))   # a Stella (o sistema, dono 05/12) chega ao PC junto com o Argus, o setor dela


def argus_de_hoje(destino, origem=R):
    """troca, em <destino> (a pasta do commit montado), as peças do Argus pelas de <origem> (o projeto de hoje)."""
    for p, fora in PECAS:
        alvo = os.path.join(destino, p)
        shutil.rmtree(alvo, ignore_errors=True)
        shutil.copytree(os.path.join(origem, p), alvo, ignore=shutil.ignore_patterns(*fora))


def roda_porta(d, setor, modo, saida, env=None, python=None):
    """roda a porta do setor na pasta montada <d> e junta o resultado em <saida> (rodada.log, relatorio/). Volta um dicionário
    com minutos, saiu, porta, selo e estado. O mesmo para o PC (plantão) e para a nuvem: um jeito só de rodar e de contar."""
    import sys, json, time, subprocess
    python = python or sys.executable
    os.makedirs(saida, exist_ok=True)
    env = dict(os.environ, **(env or {}), ARGUS_PLANTAO='1',
               PATH=os.path.dirname(python) + os.pathsep + os.environ.get('PATH', ''))   # o python do Argus (com o navegador) primeiro
    res = {}; j = '/tmp/argus/porta_%s.json' % setor; rel = '/tmp/argus/relatorio/%s' % setor
    if os.path.exists(j): os.remove(j)          # o resultado de uma rodada velha nunca conta como desta
    shutil.rmtree(rel, ignore_errors=True)
    with open(os.path.join(saida, 'rodada.log'), 'w') as log:
        t = time.time()
        # -u: a porta escreve linha a linha. Cada linha vai para o rodada.log E para a saída deste programa, com os minutos na frente:
        # no PC ela cai no plantao.log, na nuvem no registro do Google — dá para acompanhar a rodada AO VIVO (dono 02/12 12:41).
        # a porta roda com o "onde estou" ligado: se ficar CALADA por 5 min, o vigia pede e ela escreve onde cada parte do programa
        # está parada (02/12: a rodada da nuvem travava sem dizer onde). Não muda nada na conferência; só fala.
        porta = os.path.join(d, os.path.relpath(casa.robo('argus', 'setor_%s' % setor), casa.raiz()), 'porta.py')
        p = subprocess.Popen([python, '-u', '-c', 'import faulthandler, signal, runpy, sys; faulthandler.register(signal.SIGUSR1, all_threads=True); '
                              'sys.argv = [%r, %r]; runpy.run_path(%r, run_name="__main__")' % (porta, modo, porta)], cwd=d, env=env,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        ult = [time.time()]
        def vigia():
            import signal
            while p.poll() is None:
                time.sleep(20)
                if p.poll() is None and time.time() - ult[0] > 300:
                    print('[argus %s %s · %4.1f min] calada há 5 min — onde ela está:' % (setor, modo, (time.time() - t) / 60), flush=True)
                    ult[0] = time.time(); p.send_signal(signal.SIGUSR1)
        import threading; threading.Thread(target=vigia, daemon=True).start()
        for linha in p.stdout:
            ult[0] = time.time(); log.write(linha); log.flush()
            print('[argus %s %s · %4.1f min] %s' % (setor, modo, (time.time() - t) / 60, linha.rstrip()), flush=True)
        rc = p.wait()
    res['minutos'] = round((time.time() - t) / 60, 1); res['saiu'] = rc
    if os.path.exists(j): res['porta'] = json.load(open(j))
    if os.path.isdir(rel): shutil.copytree(rel, os.path.join(saida, 'relatorio'), dirs_exist_ok=True)
    c = subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    s = os.path.join(d, os.path.relpath(casa.robo('argus', 'selos'), casa.raiz()), setor + '.json')
    sel = json.load(open(s)) if os.path.exists(s) else None
    res['selo'] = sel if sel and sel.get('commit') == c else None
    res['estado'] = 'SELO DADO' if res['selo'] else ('SEM SELO' if rc == 0 or res.get('porta') else 'não rodou')
    return res
