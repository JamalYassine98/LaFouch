# SONDA (só medida, nada muda no Argus): a SESSÃO QUENTE do Claude pelo plano (dono 14/12 12:44: "Isso é perfeito").
# Mede: (1) a pergunta do jeito de hoje (um `claude -p` novo por pergunta); (2) um Claude Code SEMPRE ABERTO (--input-format stream-json)
# recebendo 3 perguntas seguidas; (3) se o "/clear" dentro da sessão aberta esquece a pergunta anterior (a sessão não acumula conversa).
# Uso (no PC):  python3 work/esbocos/sessao-quente/sonda.py
import sys, os, json, time, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'stella')); import casa
sys.path.insert(0, casa.cerebro()); import escada
CB = escada.claude_bin(); os.makedirs(escada.PENSA_PASTA, exist_ok=True)
env = {k: v for k, v in os.environ.items() if k not in escada.SEM_CHAVES}
def frio(q):
    t = time.time(); r = subprocess.run([CB, '-p', q, '--model', 'haiku', '--output-format', 'json', '--max-turns', '1'], cwd=escada.PENSA_PASTA, env=env, capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    try: res = json.loads(r.stdout).get('result')
    except Exception: res = r.stdout[-200:] + r.stderr[-200:]
    return time.time() - t, res
print('JEITO DE HOJE (um claude -p por pergunta):')
for q in ('Responda só: A', 'Responda só: B'):
    s, res = frio(q); print('  %.1f s · %r' % (s, (res or '')[:60]))
t0 = time.time()
P = subprocess.Popen([CB, '-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose', '--model', 'haiku', '--max-turns', '1'],
                     cwd=escada.PENSA_PASTA, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
def pergunta(q):
    t = time.time(); P.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': q}]}}) + '\n'); P.stdin.flush()
    while True:
        l = P.stdout.readline()
        if not l: return time.time() - t, '(a sessão fechou: %s)' % P.stderr.read()[-300:]
        try: x = json.loads(l)
        except ValueError: continue
        if x.get('type') == 'result': return time.time() - t, x.get('result')
print('SESSÃO SEMPRE ABERTA:')
for q in ('Guarde a palavra MORANGO. Responda só: ok', 'Responda só: C', '/clear', 'Qual palavra eu pedi para guardar? Se não souber, responda só: nao sei'):
    s, res = pergunta(q); print('  %.1f s · %-60r · %r' % (s, q[:60], (res or '')[:80]))
P.stdin.close(); P.wait(timeout=30); print('total da sessão aberta: %.1f s' % (time.time() - t0))
