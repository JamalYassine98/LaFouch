# PROVA · O PEDIDO "TRABALHO" (sessões potenciadas, Fila 140 partes 1 e 2; work/esbocos/sessoes-potenciadas, aprovado 08/12).
# Tudo de mentira: um "GitHub" numa pasta, um main com o pedido e um "claude" falso (escreve um arquivo, faz o commit e devolve o JSON
# do -p). Prova: o pedido vira o olho–PC no ramo pc/<papel>/<id>; o modelo vem do peso; as chaves da API NÃO vão ao claude (o login do
# plano); o main não é tocado; o mesmo pedido não roda duas vezes; o "para" para; o órfão conta por quê; o pedido torto é recusado.
import os, sys, json, time, tempfile, subprocess, stat
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); import trabalho as T
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
def g(cwd, *a): return subprocess.run(['git', '-C', cwd] + list(a), capture_output=True, text=True)
B = tempfile.mkdtemp(); ORIGEM = os.path.join(B, 'origem.git'); RAIZ = os.path.join(B, 'pc'); SES = os.path.join(B, 'sessoes'); os.makedirs(SES)
subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', ORIGEM]); subprocess.run(['git', 'clone', '-q', ORIGEM, RAIZ], capture_output=True)
for k, v in (('user.name', 'prova'), ('user.email', 'p@p')): g(RAIZ, 'config', k, v)
open(os.path.join(RAIZ, 'LEIA.md'), 'w').write('projeto\n'); g(RAIZ, 'add', '-A'); g(RAIZ, 'commit', '-qm', 'base'); g(RAIZ, 'push', '-q', 'origin', 'HEAD:main')
BASE = g(RAIZ, 'rev-parse', 'HEAD').stdout.strip()
def pede(pid, papel='ESBOCO', tarefa='conta quantas telas tem o mapa', **extra):
    os.makedirs(os.path.join(RAIZ, T.PASTA), exist_ok=True)
    json.dump(dict({'id': pid, 'papel': papel, 'tarefa': tarefa, 'commit': BASE, 'quem': papel}, **extra), open(os.path.join(RAIZ, T.PASTA, pid + '.json'), 'w'))
    g(RAIZ, 'add', '-A'); g(RAIZ, 'commit', '-qm', 'pede ' + pid); g(RAIZ, 'push', '-q', 'origin', 'HEAD:main')
FALSO = os.path.join(B, 'claude'); ESPIA = os.path.join(B, 'espia.json')
open(FALSO, 'w').write('''#!/usr/bin/env python3
import os, sys, json, subprocess, time
a = sys.argv[1:]; json.dump({'args': a, 'chave': 'ANTHROPIC_API_KEY' in os.environ, 'reserva': 'ANTHROPIC_RESERVA_API_KEY' in os.environ,
                             'lf_git': os.environ.get('LF_GIT'), 'cwd': os.getcwd()}, open(%r, 'w'))
if 'DEMORA' in a[1]: time.sleep(30)
if 'LIMITE' in a[1] and 'ANTHROPIC_API_KEY' not in os.environ:   # o plano da semana no limite (só o login; com a chave, segue)
    open('meio.txt', 'w').write('metade feita pelo plano\\n')
    print(json.dumps({'type': 'system', 'subtype': 'init', 'apiKeySource': 'none'}))
    print(json.dumps({'type': 'result', 'is_error': True, 'result': 'Claude AI usage limit reached|1765300000', 'num_turns': 2, 'total_cost_usd': 0.02})); sys.exit(1)
RL = lambda st, w=0.87: print(json.dumps({'type': 'rate_limit_event', 'rate_limit_info': {'status': st, 'resetsAt': 1797051600, 'rateLimitType': 'seven_day',   # o formato REAL (PC 08/12 15:56)
    'utilization': w, 'unifiedWindows': {'five_hour': {'utilization': 0.45, 'resetsAt': 1796756400, 'status': 'allowed'}, 'seven_day': {'utilization': w, 'resetsAt': 1797051600, 'status': st}}}}))
if 'REJEITA' in a[1] and 'ANTHROPIC_API_KEY' not in os.environ:   # o plano no limite dito SÓ pelo rate_limit_event (sem frase nenhuma)
    RL('rejected', 1.0); print(json.dumps({'type': 'result', 'is_error': True, 'result': 'xyz', 'num_turns': 1})); sys.exit(1)
if 'QUEBRA' in a[1] and 'ANTHROPIC_API_KEY' not in os.environ: sys.exit(7)   # o plano caiu por outro motivo, sem dizer nada
if 'ANTHROPIC_API_KEY' not in os.environ: RL('allowed_warning')
if 'LIMITE CONTINUA' in a[1] and not os.path.exists('meio.txt'): sys.exit(3)   # a continuação tem de achar o que o plano já fez
open('feito.txt', 'w').write('o olho fez\\n'); subprocess.run(['git', 'add', '-A']); subprocess.run(['git', '-c', 'user.name=x', '-c', 'user.email=x@x', 'commit', '-qm', 'feito'])
print(json.dumps({'type': 'system', 'subtype': 'init', 'apiKeySource': 'ANTHROPIC_API_KEY' if 'ANTHROPIC_API_KEY' in os.environ else 'none'}))
print(json.dumps({'type': 'result', 'is_error': False, 'result': 'Contei 12 telas. Prova: nenhuma.', 'num_turns': 3, 'total_cost_usd': 0.01}))
''' % ESPIA)
os.chmod(FALSO, os.stat(FALSO).st_mode | stat.S_IEXEC)
os.environ['ANTHROPIC_API_KEY'] = 'mentira'; os.environ['ANTHROPIC_RESERVA_API_KEY'] = 'mentira'
olha = lambda: T.olha(RAIZ, FALSO, SES, avisa=lambda t: None)
def espera(pid, n=40):
    for _ in range(n):
        f = olha()
        if any(x == pid and e in T.ESTADOS_FIM for x, e in f): return True
        time.sleep(0.3)
    return False
# 1 · o pedido vira o olho–PC e o resultado volta no ramo dele
pede('esboco-1208-100000')
p = T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, 'esboco-1208-100000.json'))))
caso('o pedido começou e terminou', espera(p['id']))
r = T.resultado(RAIZ, p)
caso('o resultado está no ramo pc/esboco/<id>, pronto, com o resumo do olho', r and r['estado'] == 'pronto' and 'Contei 12 telas' in r['resumo'], r)
E = json.load(open(ESPIA))
caso('o modelo veio do peso (contar = haiku: o simples não gasta o Opus)', E['args'][E['args'].index('--model') + 1] == 'haiku', E['args'])
caso('as chaves da API NÃO foram ao claude (usa o login do plano, nunca os créditos)', not E['chave'] and not E['reserva'], E)
caso('o status.py dentro do olho roda sem git (LF_GIT=0: nunca escreve no main)', E['lf_git'] == '0')
caso('o olho lê a memória viva da SUA sessão (FENIX-<PAPEL>.md): é a mesma sessão, só o lugar muda', 'FENIX-ESBOCO.md' in E['args'][1] and 'MESMA sessão' in E['args'][1])
caso('o olho trabalhou na pasta só do papel', E['cwd'].endswith(os.path.join('sessoes', 'esboco')), E['cwd'])
_P, _N = E['args'][E['args'].index('--allowedTools') + 1], E['args'][E['args'].index('--disallowedTools') + 1]
caso('o olho–PC É a sessão: publica no TESTE (push sem forçar, o robô publicar-app) — dono 08/12 noite', 'Bash(git push:*)' in _P and 'publicar-app.yml/dispatches' in _P and 'Edit' in _P)
caso('o OFICIAL continua fechado: push forçado, promover-app, publicar-nuvem, APK, firebase e gcloud em NUNCA', all(x in _N for x in ('git push --force', 'git push -f', 'promover-app.yml', 'publicar-nuvem.yml', 'build-apk.yml', 'Bash(firebase:*)', 'Bash(gcloud:*)')))
caso('a NUVEM ajusta a ponte do TESTE pelo robô configurar-teste (dono 08/12 noite)', 'configurar-teste.yml/dispatches' in _P)
caso('nada do oficial em PODE (nem o robô dele nem o firebase)', not any(x in _P for x in ('promover-app', 'publicar-nuvem', 'firebase', 'gcloud', 'build-apk')))
g(RAIZ, 'fetch', '-q', 'origin')
caso('o trabalho do olho está no ramo (o arquivo e o commit dele)', 'feito.txt' in g(RAIZ, 'ls-tree', '--name-only', 'origin/' + T.ramo(p)).stdout)
caso('o main NÃO foi tocado pelo olho', 'feito.txt' not in g(RAIZ, 'ls-tree', '--name-only', 'origin/main').stdout)
os.remove(ESPIA); olha(); time.sleep(0.5); olha()
caso('o mesmo pedido não roda duas vezes', not os.path.exists(ESPIA))
# 2 · o modelo escrito pela sessão vale; implementar = opus
pede('app-1208-100100', papel='APP', tarefa='implementa o item 141', modelo='sonnet'); espera('app-1208-100100')
E = json.load(open(ESPIA)); caso('o modelo escrito pela sessão vale (sonnet)', E['args'][E['args'].index('--model') + 1] == 'sonnet')
# 3 · o "para" para na hora
pede('site-1208-100200', papel='SITE', tarefa='DEMORA: implementa a faixa'); olha(); time.sleep(0.5)
caso('começou (rodando no ramo)', 'site-1208-100200' in T._RODANDO)
os.chdir(RAIZ); d = json.load(open(os.path.join(RAIZ, T.PASTA, 'site-1208-100200.json'))); d['para'] = True
json.dump(d, open(os.path.join(RAIZ, T.PASTA, 'site-1208-100200.json'), 'w')); g(RAIZ, 'add', '-A'); g(RAIZ, 'commit', '-qm', 'para'); g(RAIZ, 'push', '-q', 'origin', 'HEAD:main')
f = olha(); r = T.resultado(RAIZ, T.valida(d))
caso('o dono mandou parar: o olho para e o ramo diz "parado"', ('site-1208-100200', 'parado') in f and r and r['estado'] == 'parado', (f, r))
# 4 · o órfão: ficou "rodando" de antes de o plantão religar
pede('plantas-1208-100300', papel='PLANTAS', tarefa='DEMORA: fotografa'); olha(); time.sleep(0.5)
e = T._RODANDO.pop('plantas-1208-100300'); e['proc'].kill(); e['log'].close()   # o plantão "religou": ninguém mais o acompanha
olha(); r = T.resultado(RAIZ, T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, 'plantas-1208-100300.json')))))
caso('o órfão: o ramo passa a dizer "erro" e por quê (e não roda de novo)', r and r['estado'] == 'erro' and 'religou' in r.get('motivo', ''), r)
# 5 · o pedido torto é recusado
for bruto, n in (({'id': 'x-1', 'papel': 'ESBOCO', 'tarefa': 't', 'commit': BASE}, 'id curto'), ({'id': 'hacker-1208', 'papel': 'ROOT', 'tarefa': 't', 'commit': BASE}, 'papel'),
                 ({'id': 'esboco-1208-1', 'papel': 'ESBOCO', 'tarefa': 't', 'commit': 'main; rm -rf /'}, 'commit'), ({'id': 'esboco-1208-2', 'papel': 'ESBOCO', 'tarefa': 't', 'commit': BASE, 'modelo': 'gpt'}, 'modelo')):
    try: T.valida(bruto); caso('recusa o pedido com %s torto' % n, False)
    except ValueError: caso('recusa o pedido com %s torto' % n, True)
# 6 · sem o Claude Code instalado: erro honesto no ramo
pede('ideias-1208-100400', papel='IDEIAS', tarefa='pesquisa')
p6 = T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, 'ideias-1208-100400.json'))))
os.environ.pop('STELLA_CLAUDE', None); _w, _a = T.shutil.which, T.os.access; T.shutil.which = lambda x: None; T.os.access = lambda *x: False; T.olha(RAIZ, None, SES, avisa=lambda t: None); T.shutil.which, T.os.access = _w, _a
r = T.resultado(RAIZ, p6)
caso('sem o Claude Code no Ubuntu: o ramo diz "erro" e o que falta (nada fica mudo)', r and r['estado'] == 'erro' and 'não está instalado' in r.get('motivo', ''), r)
# 7 · PRIMEIRO O PLANO, DEPOIS OS CRÉDITOS (dono 08/12 18:5x: "o certo é ele usar o plano de uso primeiro E DEPOIS os créditos")
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 12, 10)
T.GASTOS = os.path.join(B, 'gasto.jsonl'); T.PLANO_CHEIO = os.path.join(B, 'plano-cheio.txt')
_tt = T.teto_hoje; T.teto_hoje = lambda agora=None: 25.0
def roda(pid, papel, tarefa):
    pede(pid, papel=papel, tarefa=tarefa); espera(pid)
    return json.load(open(ESPIA)), T.resultado(RAIZ, T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, pid + '.json')))))
E, r = roda('app-1208-100500', 'APP', 'conta as telas')
caso('com créditos sobrando, o olho começa pelo LOGIN DO PLANO (a chave não vai ao claude)', not E['chave'] and r and r.get('conta') == 'plano' and r.get('fonte_chave') == 'none', (E['chave'], r and r.get('conta')))
caso('pelo plano, nada é anotado como gasto dos créditos', T.gasto_hoje(T.GASTOS) == 0)
E, r = roda('nuvem-1208-100550', 'NUVEM', 'LIMITE CONTINUA: conta as regras')
caso('o plano bateu no limite NO MEIO: o MESMO trabalho segue pelos CRÉDITOS, na mesma pasta (achou o que o plano fez)', E['chave'] and r and r['estado'] == 'pronto' and r.get('conta') == 'api' and r.get('do_plano'), r)
caso('a continuação sabe que é continuação (o pedido diz para conferir o que já foi feito)', 'CONTINUAÇÃO' in E['args'][1])
caso('o resultado guarda a FONTE DA CHAVE que o próprio Claude Code disse (os créditos)', r and r.get('fonte_chave') == 'ANTHROPIC_API_KEY', r and r.get('fonte_chave'))
caso('o custo dos créditos é anotado (no diário de hoje e no caderno das cotas)', abs(T.gasto_hoje(T.GASTOS) - 0.01) < 1e-9 and abs(C.le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0) - 0.01) < 1e-9, (T.gasto_hoje(T.GASTOS), C.le(cotas.periodo('claude_mes_usd'))))
E, r = roda('site-1208-100600', 'SITE', 'conta as telas')
caso('com o plano no limite (menos de 1 h): o próximo já começa pelos créditos', E['chave'] and r and r.get('conta') == 'api', (E['chave'], r and r.get('conta')))
caso('passada 1 h, o plano é tentado de novo', T.conta(time.time() + T.PLANO_DESCANSA + 5) == 'plano')
T.teto_hoje = lambda agora=None: 0.005; os.remove(T.PLANO_CHEIO)   # passou do teto de hoje e o plano também acaba
E, r = roda('ideias-1208-100650', 'IDEIAS', 'LIMITE: pesquisa')
caso('plano no limite E créditos de hoje acabados: para com o motivo (nunca gasta além do teto)', not E['chave'] and r and r['estado'] == 'erro' and 'limite' in r.get('motivo', ''), r)
os.remove(T.PLANO_CHEIO) if os.path.exists(T.PLANO_CHEIO) else None; T.teto_hoje = lambda agora=None: 25.0
E, r = roda('app-1208-100700', 'APP', 'conta os botões')
caso('o olho lê o USO DO PLANO que o Claude Code manda (semana 87%, 5 h 45%) e guarda', r and r.get('plano', {}).get('semana') == 0.87 and T.plano().get('cinco_horas') == 0.45 and not T.plano_cheio(), (r and r.get('plano'), T.plano()))
E, r = roda('esboco-1208-100800', 'ESBOCO', 'REJEITA: confere o mapa')
caso('o plano no limite dito SÓ pelo Claude Code (rate_limit_event "rejected", sem frase): segue pelos créditos', E['chave'] and r and r['estado'] == 'pronto' and r.get('conta') == 'api' and r['do_plano']['limite'], r)
caso('fica nos créditos até a HORA que o Claude Code disse que o plano volta (e volta ao plano depois)', T.plano_cheio(1797051600 - 60) and not T.plano_cheio(1797051600 + 60) and T.conta(1797051600 + 60) == 'plano')
os.remove(T.PLANO_CHEIO)
E, r = roda('pc-1208-100900', 'PC', 'QUEBRA: fotografa')
caso('o plano falhou por OUTRO motivo, sem dizer nada: o mesmo trabalho segue UMA vez pelos créditos (o projeto não estanca)', E['chave'] and r and r['estado'] == 'pronto' and r.get('conta') == 'api', r)
caso('…e isso não marca o plano como cheio (o próximo tenta o plano)', not T.plano_cheio() and T.conta() == 'plano')
T.teto_hoje = _tt
caso('o teto do dia = o que sobra ÷ os dias até o dia 11 (hoje 08/12 com 100 = 25; dia 12 = 0)', abs(T.teto_hoje(time.mktime(time.strptime('2026-12-08 18:00', '%Y-%m-%d %H:%M'))) - (100 - 0.01) / 4) < 0.01 and T.teto_hoje(time.mktime(time.strptime('2026-12-12 08:00', '%Y-%m-%d %H:%M'))) == 0)
for pid in list(T._RODANDO): T.para(pid)
print('\n'.join(casos)); # 09/12: o recomeço do plantão (código novo no main) NUNCA no meio de um trabalho — app-1209-023728 morreu assim
import importlib.util as _u
_sp = _u.spec_from_file_location('_pl_src', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'central', 'plantao.py'))
_src = open(_sp.origin, encoding='utf-8').read(); _ns = {}
exec(compile(_src[_src.index('def recomeco('):_src.index('def atualiza_argus(')], 'recomeco', 'exec'), _ns)
caso('código novo do plantão com trabalho rodando = ESPERA (nunca mata o trabalho)', _ns['recomeco'](True, {'app-1': {}}) == 'espera')
caso('código novo sem ninguém trabalhando = recomeça agora', _ns['recomeco'](True, {}) == 'agora')
caso('código igual = nada', _ns['recomeco'](False, {'x': 1}) is None)
# a sessão não nasce do zero (dono 09/12 08:55): o mesmo papel, na mesma conta, dentro do cache → retoma; outra conta ou tarde → nasce nova
_R = tempfile.mkdtemp(); T.guarda_conversa('APP', 'sid-1', 'api', _R, agora=1000)
caso('retoma a conversa do papel na mesma conta dentro do cache; outra conta, outro papel ou depois do cache = nova',
     T.conversa_viva('APP', 'api', _R, agora=1100) == 'sid-1' and T.conversa_viva('APP', 'plano', _R, agora=1100) is None
     and T.conversa_viva('SITE', 'api', _R, agora=1100) is None and T.conversa_viva('APP', 'api', _R, agora=1000 + T.RETOMA_SEG + 1) is None)
print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
