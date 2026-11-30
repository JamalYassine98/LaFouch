# ARGUS · prova da Parte 11b (dono 30/11 09:32): o selo visível no GitHub — num ramo de TESTE protegido (o main NÃO é tocado)
#  1 commit sem o status 'argus/selo': o GitHub NÃO vê selo · 2 a proteção (exigindo argus/selo, valendo até para administrador) RECUSA o push
#  3 o selo publicado (selo.publica_github): o GitHub vê · 4 a proteção ACEITA o push · 5 status 'failure' não conta como selo
#  No fim, tira a proteção de teste e apaga os ramos de teste.
import os, sys, json, subprocess, time, tempfile, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import selo
R_ = []
def ok(nome, cond, d=''): R_.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
SLUG = selo.GITHUB['app']; T = str(int(time.time())); PROT = 'argus-teste-protegido-' + T; PASS = 'argus-teste-passagem-' + T
W = tempfile.mkdtemp(); RAIZ = selo.REPO['app'][0]
def g(*a, check=True): return subprocess.run(['git', '-C', W] + list(a), capture_output=True, text=True, check=check)
subprocess.run(['git', '-C', RAIZ, 'fetch', '-q', 'origin', 'main'], check=True)
subprocess.run(['git', '-C', RAIZ, 'worktree', 'add', '-q', '--detach', W, 'origin/main'], check=True)
g('config', 'user.email', 'argus@users.noreply.github.com'); g('config', 'user.name', 'argus')
def commit(msg): g('commit', '-q', '--allow-empty', '-m', 'ARGUS PROVA 11b (ramo de teste, não vai ao main): ' + msg); return g('rev-parse', 'HEAD').stdout.strip()
try:
    base = commit('base'); g('push', '-q', 'origin', 'HEAD:refs/heads/' + PROT)
    r = selo._gh('-X', 'PUT', 'repos/%s/branches/%s/protection' % (SLUG, PROT), '--input', '-', entrada=json.dumps(
        {'required_status_checks': {'strict': False, 'contexts': [selo.CONTEXTO]}, 'enforce_admins': True, 'required_pull_request_reviews': None, 'restrictions': None}))
    ok('proteção de TESTE ligada (exige argus/selo, vale para administrador)', r.returncode == 0, (r.stdout + r.stderr)[:120])
    a = commit('sem selo'); okg, m = selo.confere_github('app', a, SLUG)
    ok('commit sem selo: o GitHub não vê selo', not okg, m)
    p = g('push', 'origin', 'HEAD:refs/heads/' + PROT, check=False)
    ok('push SEM selo no ramo protegido: RECUSADO', p.returncode != 0, (p.stderr.strip().splitlines() or [''])[-1][:140])
    b = commit('com selo'); okp, m = selo.publica_github('app', {'commit': b, 'data': time.strftime('%Y-%m-%d %H:%M'), 'resumo': 'prova 11b'}, repo=W, slug=SLUG, passagem=PASS)
    ok('selo publicado no GitHub (ramo de passagem + status)', okp, m)
    okg, m = selo.confere_github('app', b, SLUG); ok('commit com selo: o GitHub vê o selo', okg, m)
    p = g('push', 'origin', 'HEAD:refs/heads/' + PROT, check=False)
    ok('push COM selo no ramo protegido: ACEITO', p.returncode == 0, p.stderr.strip()[:140])
    c = commit('selo falhou'); g('push', '-q', '-f', 'origin', 'HEAD:refs/heads/' + PASS)
    selo._gh('-X', 'POST', 'repos/%s/statuses/%s' % (SLUG, c), '-f', 'state=failure', '-f', 'context=' + selo.CONTEXTO, '-f', 'description=prova 11b: rodada com falha')
    okg, m = selo.confere_github('app', c, SLUG); ok('status de falha não conta como selo', not okg, m)
finally:
    selo._gh('-X', 'DELETE', 'repos/%s/branches/%s/protection' % (SLUG, PROT))
    for br in (PROT, PASS): subprocess.run(['git', '-C', RAIZ, 'push', '-q', 'origin', '--delete', br], capture_output=True)
    subprocess.run(['git', '-C', RAIZ, 'worktree', 'remove', '--force', W], capture_output=True); shutil.rmtree(W, ignore_errors=True)
    print('limpeza: proteção de teste retirada e ramos de teste apagados (%s, %s)' % (PROT, PASS))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R_), len(R_))); sys.exit(0 if all(c for _, c, _ in R_) else 1)
