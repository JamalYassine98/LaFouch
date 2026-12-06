# ARGUS · o Argus da NUVEM (Fase B3, aprovada pelo dono 02/12 07:16): roda no Google (Cloud Run Job) quando o PC não está.
# É o MESMO Argus do PC: monta o commit pedido, põe o Argus de hoje por cima (motor/montagem.py) e roda a porta do mesmo jeito
# (montagem.roda_porta). Faz tudo menos o Android emulado (esse fica no PC e no Test Lab — B4).
# Por enquanto o pedido chega pelos argumentos e o resultado sai em /saida + no registro do Google; a CAIXA COMUM na nuvem de
# testes (B1, sessão NUVEM) entra aqui quando estiver pronta.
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


# ── B8 · A MESA (aprovada pelo dono 05/12 23:54, work/esbocos/argus-nuvem/ESBOCO.md): PC ausente → a NUVEM liga este trabalho com
#    `mesa <código> <vence em segundos desde 1970>`; ele roda o MESMO vigia do PC (conversa, mãos, câmera). Um Argus só: a 1ª fala troca o
#    "pensando…" e diz que o PC está desligado; o PC voltou (presença ao vivo, B2 da NUVEM: presenca/argus/pc) → termina as respostas
#    em curso e sai calado. Nenhum caminho a mais para a troca: o PC sabe até onde o Argus respondeu lendo a própria conversa da sala
#    (vigia.respondido_ate) e espera presenca/argus/nuvem apagar.
CPU, GIB = 1, 2   # o tamanho do trabalho stella-argus-mesa (sobe_mesa.sh): a cota soma o que ele usa
RTDB = os.environ.get('ARGUS_RTDB', '')   # https://lafouch-teste-default-rtdb.firebaseio.com (B2); vazio = sem troca


PASSE = 'https://southamerica-east1-lafouch-teste.cloudfunctions.net/stellaPasse'
CHAVE_PUB = 'AIzaSyDifvgzljzelUrabP903Z0F1m9m6snC_kU'   # a chave PÚBLICA de web do teste (a mesma do app)
_PASSE = {}


def passe():
    """O CRACHÁ DO ARGUS NA NUVEM (NUVEM 06/12 00:50): sem chave — o trabalho roda com a conta stella-nuvem e o Google dá a prova de
    identidade (metadata, format=full traz o e-mail) → stellaPasse {robo:'argus'} → login → idToken. Serve para a presença e as cotas;
    a sala usa o login dela (salaEntra). Vale ~1 h: renova sozinho."""
    import urllib.request
    if _PASSE.get('ate', 0) > time.time() + 120: return _PASSE['id']
    r = urllib.request.Request('http://metadata.google.internal/computeMetadata/v1/instance/service-account/identity?audience=%s&format=full' % PASSE,
                               headers={'Metadata-Flavor': 'Google'})
    prova = urllib.request.urlopen(r, timeout=10).read().decode()
    pede = lambda u, c: json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(c).encode(), headers={'Content-Type': 'application/json'}), timeout=20))
    p = pede(PASSE, {'robo': 'argus', 'token': prova})
    s = pede('https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=' + CHAVE_PUB, {'token': p['token'], 'returnSecureToken': True})
    _PASSE.update(id=s['idToken'], ate=time.time() + 3300); return s['idToken']


def rtdb(S, caminho, valor=None):
    """lê (valor None) ou grava no Realtime Database com o CRACHÁ do Argus (passe). Falhou = None (nunca derruba a mesa)."""
    import urllib.request
    if not RTDB: return None
    try:
        u = '%s/%s.json?auth=%s' % (RTDB.rstrip('/'), caminho, passe())
        r = urllib.request.Request(u, data=None if valor is None else json.dumps(valor).encode(), method='GET' if valor is None else 'PUT', headers={'Content-Type': 'application/json'})
        return json.load(urllib.request.urlopen(r, timeout=10))
    except Exception: return None


def mesa(codigo, vence, S=None, vigia=None, log=diz, dorme=time.sleep, cada=3):
    sys.path.insert(0, casa.central()); vigia = vigia or __import__('vigia')
    sys.path.insert(0, casa.cerebro()); import cotas
    if RTDB and cotas._CADERNO[0] is None: cotas.usar(cotas.CadernoNuvem(passe))   # o caderno único (a escada daqui anota nele)
    S = S or vigia.abre_sala(codigo); olhado = [0]; t0 = time.time()
    def troca():   # o PC está presente? (lido no máximo a cada 3 s)
        if time.time() - olhado[0] < cada: return False
        olhado[0] = time.time(); return bool((rtdb(S, 'presenca/argus/pc') or {}).get('on'))
    marca = lambda on: rtdb(S, 'presenca/argus/nuvem', {'on': on, 'desde': {'.sv': 'timestamp'}})   # o Argus está trabalhando na nuvem
    os.makedirs(TRAB, exist_ok=True)
    try: vigia.vigia(S, TRAB, log, vence, dorme=dorme, abertura=vigia.SEM_PC, troca=troca, ao_sair=lambda visto: marca(False), ao_entrar=lambda: marca(True))
    finally:
        marca(False)   # caiu no meio: a nuvem apaga mesmo assim
        seg = time.time() - t0   # o que esta mesa gastou da cota do mês (1 vCPU, 2 GiB — o trabalho stella-argus-mesa)
        cotas.gastou('cloudrun_vcpu_s', seg * CPU); cotas.gastou('cloudrun_gib_s', seg * GIB)
    return 0


if __name__ == '__main__' and len(sys.argv) > 3 and sys.argv[1] == 'mesa':
    sys.exit(mesa(sys.argv[2], float(sys.argv[3])))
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
