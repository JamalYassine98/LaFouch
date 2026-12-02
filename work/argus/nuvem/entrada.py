# ARGUS · o Argus da NUVEM (Fase B3, aprovada pelo dono 02/12 07:16): roda no Google (Cloud Run Job) quando o PC não está.
# É o MESMO Argus do PC: monta o commit pedido, põe o Argus de hoje por cima (motor/montagem.py) e roda a porta do mesmo jeito
# (montagem.roda_porta). Faz tudo menos o Android emulado (esse fica no PC e no Test Lab — B4).
# Por enquanto o pedido chega pelos argumentos e o resultado sai em /saida + no registro do Google; a CAIXA COMUM na nuvem de
# testes (B1, sessão NUVEM) entra aqui quando estiver pronta.
#   python3 entrada.py app rapida [commit]
import os, sys, json, time, subprocess
HOJE = os.environ.get('ARGUS_HOJE', '/argus-hoje')          # o Argus de hoje, dentro da imagem (work/argus + work/kit)
REPO = os.environ.get('ARGUS_REPO', 'https://github.com/JamalYassine98/LaFouch.git')   # D3: muda quando sairmos do GitHub
TRAB = os.environ.get('ARGUS_TRABALHO', '/trabalho'); SAIDA = os.environ.get('ARGUS_SAIDA', '/saida')
sys.path.insert(0, os.path.join(HOJE, 'work', 'argus', 'motor')); import montagem as M


def git(*a, cwd=None): return subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True)


def monta(commit):
    """só o commit pedido, sem o histórico e sem a pasta work/ (a cópia inteira tem ~2 GB; sem work/ fica pequena — e o Argus
    de hoje vem da imagem). Volta (pasta, commit inteiro)."""
    d = os.path.join(TRAB, 'projeto'); os.makedirs(d, exist_ok=True)
    git('init', '-q', d); git('remote', 'add', 'origin', REPO, cwd=d)
    git('sparse-checkout', 'set', '--no-cone', '/*', '!/work/', cwd=d)
    r = git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', commit, cwd=d)
    if r.returncode: raise SystemExit('não busquei o commit %s: %s' % (commit, r.stderr[-300:]))
    r = git('checkout', '-q', 'FETCH_HEAD', cwd=d)
    if r.returncode: raise SystemExit('não montei o commit: ' + r.stderr[-300:])
    M.argus_de_hoje(d, origem=HOJE)
    return d, git('rev-parse', 'HEAD', cwd=d).stdout.strip()


if __name__ == '__main__':
    setor = sys.argv[1] if len(sys.argv) > 1 else 'app'; modo = sys.argv[2] if len(sys.argv) > 2 else 'rapida'
    commit = sys.argv[3] if len(sys.argv) > 3 else 'main'
    res = {'onde': 'nuvem', 'pedido': {'setor': setor, 'modo': modo, 'commit': commit}, 'inicio': time.strftime('%Y-%m-%d %H:%M:%S')}
    try:
        d, c = monta(commit); res['commit'] = c
        res.update(M.roda_porta(d, setor, modo, SAIDA))
    except SystemExit as e: res['estado'] = 'não rodou'; res['motivo'] = str(e)
    except Exception as e: res['estado'] = 'não rodou'; res['motivo'] = '%s: %s' % (type(e).__name__, e)
    res['fim'] = time.strftime('%Y-%m-%d %H:%M:%S')
    os.makedirs(SAIDA, exist_ok=True); json.dump(res, open(os.path.join(SAIDA, 'resultado.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'porta'}, ensure_ascii=False), flush=True)   # o registro do Google
    sys.exit(0 if res['estado'] != 'não rodou' else 1)
