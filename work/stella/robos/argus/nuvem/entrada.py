# ARGUS · o Argus da NUVEM (Fase B3, aprovada pelo dono 02/12 07:16): roda no Google (Cloud Run Job) quando o PC não está.
# É o MESMO Argus do PC: monta o commit pedido, põe o Argus de hoje por cima (motor/montagem.py) e roda a porta do mesmo jeito
# (montagem.roda_porta). Faz tudo menos o Android emulado (esse fica no PC e no Test Lab — B4).
# Por enquanto o pedido chega pelos argumentos e o resultado sai em /saida + no registro do Google; a CAIXA COMUM na nuvem de
# testes (B1, sessão do Argus) entra aqui quando estiver pronta.
#   python3 entrada.py app rapida [commit]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, json, time, subprocess
HOJE = os.environ.get('ARGUS_HOJE', '/argus-hoje')          # o Argus de hoje, dentro da imagem (work/stella/robos/argus + work/kit)
REPO = os.environ.get('ARGUS_REPO', 'https://github.com/JamalYassine98/LaFouch.git')   # D3: muda quando sairmos do GitHub
TRAB = os.environ.get('ARGUS_TRABALHO', '/trabalho'); SAIDA = os.environ.get('ARGUS_SAIDA', '/saida')
sys.path.insert(0, casa.robo('argus', 'motor')); import montagem as M


T0 = time.time()
def diz(t): print('[argus nuvem · %4.1f min] %s' % ((time.time() - T0) / 60, t), flush=True)   # cada etapa no registro, ao vivo


def git(*a, cwd=None): return subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True)


def monta(commit):
    """o projeto SEM o conteúdo dos arquivos antigos (clone "sem blobs": a história inteira de commits e pastas pesa poucos MB e
    as conferências que olham para trás — limpeza, backup, versão antiga, origem — continuam funcionando; o conteúdo vem só
    quando alguém lê) e sem a pasta work/ (o Argus de hoje vem da imagem). Testado 02/12: um clone raso (--depth 1) inchou
    para 1,3 GB no meio da rodada, porque essas conferências puxavam a história inteira COM o conteúdo. Volta (pasta, commit)."""
    d = os.path.join(TRAB, 'projeto'); os.makedirs(TRAB, exist_ok=True)
    diz('baixando o projeto (%s)' % commit)
    r = git('clone', '-q', '--filter=blob:none', '--no-checkout', REPO, d)
    if r.returncode: raise SystemExit('não baixei o projeto: ' + r.stderr[-300:])
    git('sparse-checkout', 'set', '--no-cone', '/*', '!/work/', cwd=d)
    r = git('checkout', '-q', '--detach', commit, cwd=d)
    if r.returncode: raise SystemExit('não montei o commit %s: %s' % (commit, r.stderr[-300:]))
    diz('commit montado; pondo o Argus de hoje por cima'); M.argus_de_hoje(d, origem=HOJE)
    return d, git('rev-parse', 'HEAD', cwd=d).stdout.strip()


# A MESA na nuvem não é do Argus: é o molde da Stella (central/lugar.py + central/nuvem/mesa.py, dono 06/12 11:28).


if __name__ == '__main__':
    setor = sys.argv[1] if len(sys.argv) > 1 else 'app'; modo = sys.argv[2] if len(sys.argv) > 2 else 'rapida'
    commit = sys.argv[3] if len(sys.argv) > 3 else 'main'
    res = {'onde': 'nuvem', 'pedido': {'setor': setor, 'modo': modo, 'commit': commit}, 'inicio': time.strftime('%Y-%m-%d %H:%M:%S')}
    diz('começou: %s %s %s' % (setor, modo, commit))
    try:
        d, c = monta(commit); res['commit'] = c
        res.update(M.roda_porta(d, setor, modo, SAIDA))
    except SystemExit as e: res['estado'] = 'não rodou'; res['motivo'] = str(e)
    except Exception as e: res['estado'] = 'não rodou'; res['motivo'] = '%s: %s' % (type(e).__name__, e)
    res['fim'] = time.strftime('%Y-%m-%d %H:%M:%S')
    os.makedirs(SAIDA, exist_ok=True); json.dump(res, open(os.path.join(SAIDA, 'resultado.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'porta'}, ensure_ascii=False), flush=True)   # o registro do Google
    sys.exit(0 if res['estado'] != 'não rodou' else 1)
