# PROVA · O PEDIDO "TRABALHO" (sessões potenciadas, Fila 140 partes 1 e 2; work/esbocos/sessoes-potenciadas, aprovado 08/12).
# Tudo de mentira: um "GitHub" numa pasta, um main com o pedido e um "claude" falso (escreve um arquivo, faz o commit e devolve o JSON
# do -p). Prova: o pedido vira o olho–PC no ramo pc/<papel>/<id>; o modelo vem do peso; as chaves da API NÃO vão ao claude (o login do
# plano); o main não é tocado; o mesmo pedido não roda duas vezes; o "para" para; o órfão conta por quê; o pedido torto é recusado.
import os, sys, json, time, tempfile, subprocess, stat
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); import trabalho as T
sys.path.insert(0, L + '/work/stella/cerebro'); import escada as _E; _E._linhas = lambda: []   # o caderno da escada VAZIO: a prova mede o palpite, não o caderno real
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
def g(cwd, *a): return subprocess.run(['git', '-C', cwd] + list(a), capture_output=True, text=True)
B = tempfile.mkdtemp(); ORIGEM = os.path.join(B, 'origem.git'); RAIZ = os.path.join(B, 'pc'); SES = os.path.join(B, 'sessoes'); os.makedirs(SES)
subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', ORIGEM]); subprocess.run(['git', 'clone', '-q', ORIGEM, RAIZ], capture_output=True)
for k, v in (('user.name', 'prova'), ('user.email', 'p@p')): g(RAIZ, 'config', k, v)
open(os.path.join(RAIZ, 'LEIA.md'), 'w').write('projeto\n'); g(RAIZ, 'add', '-A'); g(RAIZ, 'commit', '-qm', 'base'); g(RAIZ, 'push', '-q', 'origin', 'HEAD:main')
BASE = g(RAIZ, 'rev-parse', 'HEAD').stdout.strip()
def pede(pid, papel='TRACO', tarefa='conta quantas telas tem o mapa', **extra):
    os.makedirs(os.path.join(RAIZ, T.PASTA), exist_ok=True)
    json.dump(dict({'id': pid, 'papel': papel, 'tarefa': tarefa, 'commit': BASE, 'quem': papel}, **extra), open(os.path.join(RAIZ, T.PASTA, pid + '.json'), 'w'))
    g(RAIZ, 'add', '-A'); g(RAIZ, 'commit', '-qm', 'pede ' + pid); g(RAIZ, 'push', '-q', 'origin', 'HEAD:main')
FALSO = os.path.join(B, 'claude'); ESPIA = os.path.join(B, 'espia.json')
open(FALSO, 'w').write('''#!/usr/bin/env python3
import os, sys, json, subprocess, time
a = sys.argv[1:]
_l = sys.stdin.readline() if '--input-format' in a else ''   # o pedido chega pela ENTRADA em stream-json (12/12, um Argus só), não no argv
try: _m = json.loads(_l); TX = ' '.join(c.get('text', '') for c in (_m.get('message') or {}).get('content') or [] if isinstance(c, dict)) or _l
except ValueError: TX = _l
TX = TX or (a[1] if len(a) > 1 else '')
json.dump({'args': a, 'texto': TX, 'chave': 'ANTHROPIC_API_KEY' in os.environ, 'reserva': 'ANTHROPIC_RESERVA_API_KEY' in os.environ,
                             'lf_git': os.environ.get('LF_GIT'), 'cwd': os.getcwd()}, open(%r, 'w'))
if 'DEMORA' in TX[TX.find('PEDIDO ', TX.find('OS PEDIDOS DESTA VEZ')):]: time.sleep(30)   # (o que os outros lugares fazem vem antes do pedido: não é dele)
if 'LIMITE' in TX and 'ANTHROPIC_API_KEY' not in os.environ:   # o plano da semana no limite (só o login; com a chave, segue)
    open('meio.txt', 'w').write('metade feita pelo plano\\n')
    print(json.dumps({'type': 'system', 'subtype': 'init', 'apiKeySource': 'none'}))
    print(json.dumps({'type': 'result', 'is_error': True, 'result': 'Claude AI usage limit reached|1765300000', 'num_turns': 2, 'total_cost_usd': 0.02})); sys.exit(1)
RL = lambda st, w=0.87: print(json.dumps({'type': 'rate_limit_event', 'rate_limit_info': {'status': st, 'resetsAt': 1797051600, 'rateLimitType': 'seven_day',   # o formato REAL (OFICINA 08/12 15:56)
    'utilization': w, 'unifiedWindows': {'five_hour': {'utilization': 0.45, 'resetsAt': 1796756400, 'status': 'allowed'}, 'seven_day': {'utilization': w, 'resetsAt': 1797051600, 'status': st}}}}))
if 'REJEITA' in TX and 'ANTHROPIC_API_KEY' not in os.environ:   # o plano no limite dito SÓ pelo rate_limit_event (sem frase nenhuma)
    RL('rejected', 1.0); print(json.dumps({'type': 'result', 'is_error': True, 'result': 'xyz', 'num_turns': 1})); sys.exit(1)
if 'QUEBRA' in TX and 'ANTHROPIC_API_KEY' not in os.environ: sys.exit(7)   # o plano caiu por outro motivo, sem dizer nada
if 'ANTHROPIC_API_KEY' not in os.environ: RL('allowed_warning')
if 'LIMITE CONTINUA' in TX and not os.path.exists('meio.txt'): sys.exit(3)   # a continuação tem de achar o que o plano já fez
import re as _re   # o Argus CONFERE cada parte (dono 12/12: obrigatório) — o falso grava a conferência de cada PEDIDO, como o confere.py parte
for _pid in set(_re.findall(r'PEDIDO ([a-z0-9-]+)', TX)):
    os.makedirs('docs/status/pc/resultados', exist_ok=True); json.dump({'passou': True, 'motivo': 'conferido'}, open('docs/status/pc/resultados/%%s.conferencia.json' %% _pid, 'w'))
open('feito.txt', 'w').write('o olho fez\\n'); subprocess.run(['git', 'add', '-A']); subprocess.run(['git', '-c', 'user.name=x', '-c', 'user.email=x@x', 'commit', '-qm', 'feito'])
print(json.dumps({'type': 'system', 'subtype': 'init', 'apiKeySource': 'ANTHROPIC_API_KEY' if 'ANTHROPIC_API_KEY' in os.environ else 'none'}))
_mu = _re.search(r'MUDA ([a-z0-9-]+):', TX)   # a fala muda o trabalho de outra vaga: quem a pegou só diz de quem é, e espera
if _mu: print(json.dumps({'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'PEDIDO %%s: É DE %%s' %% (_re.findall(r'PEDIDO ([a-z0-9-]+)', TX[TX.find('OS PEDIDOS DESTA VEZ'):])[0], _mu.group(1))}]}}), flush=True); time.sleep(1.5)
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
caso('o olho lê a memória viva da SUA sessão (FENIX-<PAPEL>.md): é a mesma sessão, só o lugar muda', 'FENIX-TRACO.md' in E['texto'] and 'memória viva' in E['texto'])
caso('o Argus trabalhou na pasta dele (uma só: é por ela que a conversa continua — 13/12, parte 2)', E['cwd'].endswith(os.path.join('sessoes', 'argus')), E['cwd'])
_P, _N = E['args'][E['args'].index('--allowedTools') + 1], E['args'][E['args'].index('--disallowedTools') + 1]
caso('o olho–PC É a sessão: publica no TESTE (push sem forçar, o robô publicar-app) — dono 08/12 noite', 'Bash(git push:*)' in _P and 'publicar-app.yml/dispatches' in _P and 'Edit' in _P)
caso('o OFICIAL continua fechado: push forçado, promover-app, Windows, firebase e gcloud em NUNCA', all(x in _N for x in ('git push --force', 'git push -f', 'promover-app.yml', 'build-windows.yml', 'Bash(firebase:*)', 'Bash(gcloud:*)')))
caso('o APK do TESTE pelo comando exato (dono 14/12 15:14): só o ramo do Teste, sem curinga', ('Bash(%s)' % T.APK_TESTE) in _P and T.APK_TESTE.endswith('-f ref=app/atualiza-ao-vivo') and 'build-apk.yml:*' not in _P and 'build-apk.yml/dispatches:*' not in _P)
caso('as REGRAS do TESTE pelo comando exato (dono 14/12 09:52): só regras, só teste, só main — sem curinga no robô da nuvem',
     ('Bash(%s)' % T.PUBLICA_REGRAS_TESTE) in _P and 'inputs[onde]=teste' in T.PUBLICA_REGRAS_TESTE and 'publicar-nuvem.yml/dispatches:*' not in _P and 'publicar-nuvem.yml:*' not in _P)
caso('as FUNÇÕES do TESTE pelo comando exato (dono 16/12 01:24): só functions, só teste, só main — e é o único outro comando do robô da nuvem',
     ('Bash(%s)' % T.PUBLICA_FUNCOES_TESTE) in _P and T.PUBLICA_FUNCOES_TESTE.endswith('-f inputs[o_que]=functions -f inputs[onde]=teste -f inputs[ramo]=main')
     and _P.count('publicar-nuvem.yml/dispatches') == 2 and 'onde]=loja' not in _P and 'o_que]=tudo' not in _P)
caso('a COFRE ajusta a ponte do TESTE pelo robô configurar-teste (dono 08/12 noite)', 'configurar-teste.yml/dispatches' in _P)
caso('nada do oficial em PODE (nem o robô dele nem o firebase)', not any(x in _P.replace('Bash(%s)' % T.PUBLICA_REGRAS_TESTE, '').replace('Bash(%s)' % T.PUBLICA_FUNCOES_TESTE, '').replace('Bash(%s)' % T.APK_TESTE, '') for x in ('promover-app', 'publicar-nuvem.yml/dispatches', 'firebase', 'gcloud', 'build-apk')))
caso('os Pythons da casa sem pedir (14/12 07:39): o do plantão e os comandos de ler/organizar (cd, mkdir, cp, wc)', ('Bash(%s:*)' % sys.executable) in _P and all(('Bash(%s:*)' % c) in _P for c in ('cd', 'mkdir', 'cp', 'wc')))
caso('…e apagar continua fora: nem rm nem find (o -delete) na lista; rm -rf em NUNCA', 'Bash(rm' not in _P and 'Bash(find' not in _P and 'Bash(rm -rf:*)' in _N)
g(RAIZ, 'fetch', '-q', 'origin')
caso('o trabalho do olho está no ramo (o arquivo e o commit dele)', 'feito.txt' in g(RAIZ, 'ls-tree', '--name-only', 'origin/' + T.ramo(p)).stdout)
caso('o main NÃO foi tocado pelo olho', 'feito.txt' not in g(RAIZ, 'ls-tree', '--name-only', 'origin/main').stdout)
os.remove(ESPIA); olha(); time.sleep(0.5); olha()
caso('o mesmo pedido não roda duas vezes', not os.path.exists(ESPIA))
# 2 · o modelo escrito pela sessão vale; implementar = opus
pede('app-1208-100100', papel='OBRA', tarefa='implementa o item 141', modelo='sonnet'); espera('app-1208-100100')
E = json.load(open(ESPIA)); caso('o modelo escrito pela sessão vale (sonnet) para a PARTE do olho (um Argus só, 13/12: o --model é o do Argus; o da parte vai no pedido)', 'MOTOR que a escada escolheu para esta parte: sonnet' in E['texto'], E['texto'][:300])
# 3 · o "para" para na hora
pede('site-1208-100200', papel='VITRINE', tarefa='DEMORA: implementa a faixa'); olha(); time.sleep(0.5)
caso('começou (rodando no ramo)', 'site-1208-100200' in T._RODANDO)
os.chdir(RAIZ); d = json.load(open(os.path.join(RAIZ, T.PASTA, 'site-1208-100200.json'))); d['para'] = True
json.dump(d, open(os.path.join(RAIZ, T.PASTA, 'site-1208-100200.json'), 'w')); g(RAIZ, 'add', '-A'); g(RAIZ, 'commit', '-qm', 'para'); g(RAIZ, 'push', '-q', 'origin', 'HEAD:main')
f = olha(); r = T.resultado(RAIZ, T.valida(d))
caso('o dono mandou parar: o olho para e o ramo diz "parado"', ('site-1208-100200', 'parado') in f and r and r['estado'] == 'parado', (f, r))
# 4 · o órfão: ficou "rodando" de antes de o plantão religar
pede('retratos-1208-100300', papel='RETRATOS', tarefa='DEMORA: fotografa'); olha(); time.sleep(0.5)
e = T._RODANDO.pop('retratos-1208-100300'); e['proc'].kill(); e['log'].close()   # o plantão "religou": ninguém mais o acompanha
olha(); r = T.resultado(RAIZ, T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, 'retratos-1208-100300.json')))))
caso('o órfão: o ramo passa a dizer "erro" e por quê (e não roda de novo)', r and r['estado'] == 'erro' and 'religou' in r.get('motivo', ''), r)
# 5 · o pedido torto é recusado
for bruto, n in (({'id': 'x-1', 'papel': 'TRACO', 'tarefa': 't', 'commit': BASE}, 'id curto'), ({'id': 'hacker-1208', 'papel': 'ROOT', 'tarefa': 't', 'commit': BASE}, 'papel'),
                 ({'id': 'esboco-1208-1', 'papel': 'TRACO', 'tarefa': 't', 'commit': 'main; rm -rf /'}, 'commit'), ({'id': 'esboco-1208-2', 'papel': 'TRACO', 'tarefa': 't', 'commit': BASE, 'modelo': 'gpt'}, 'modelo')):
    try: T.valida(bruto); caso('recusa o pedido com %s torto' % n, False)
    except ValueError: caso('recusa o pedido com %s torto' % n, True)
# 6 · sem o Claude Code instalado: erro honesto no ramo
pede('ajudante-1208-100400', papel='ATALHO', tarefa='pesquisa')
p6 = T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, 'ajudante-1208-100400.json'))))
os.environ.pop('STELLA_CLAUDE', None); _w, _a = T.shutil.which, T.os.access; T.shutil.which = lambda x: None; T.os.access = lambda *x: False; T.olha(RAIZ, None, SES, avisa=lambda t: None); T.shutil.which, T.os.access = _w, _a
r = T.resultado(RAIZ, p6)
caso('sem o Claude Code no Ubuntu: o ramo diz "erro" e o que falta (nada fica mudo)', r and r['estado'] == 'erro' and 'não está instalado' in r.get('motivo', ''), r)
# 7 · PRIMEIRO O PLANO, DEPOIS OS CRÉDITOS (dono 08/12 18:5x: "o certo é ele usar o plano de uso primeiro E DEPOIS os créditos")
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 12, 10)
T.E.PLANO_CHEIO = os.path.join(B, 'plano-cheio.txt')   # os créditos: a regra da escada (o caderno das cotas), não mais um teto próprio (13/12)
def roda(pid, papel, tarefa):
    pede(pid, papel=papel, tarefa=tarefa); espera(pid)
    return json.load(open(ESPIA)), T.resultado(RAIZ, T.valida(json.load(open(os.path.join(RAIZ, T.PASTA, pid + '.json')))))
E, r = roda('app-1208-100500', 'OBRA', 'conta as telas')
caso('com créditos sobrando, o olho começa pelo LOGIN DO PLANO (a chave não vai ao claude)', not E['chave'] and r and r.get('conta') == 'plano' and r.get('fonte_chave') == 'none', (E['chave'], r and r.get('conta')))
caso('pelo plano, nada é anotado como gasto dos créditos', C.le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0) == 0)
E, r = roda('nuvem-1208-100550', 'COFRE', 'LIMITE CONTINUA: conta as regras')
caso('o plano bateu no limite NO MEIO: o MESMO trabalho segue pelos CRÉDITOS, na mesma pasta (achou o que o plano fez)', E['chave'] and r and r['estado'] == 'pronto' and r.get('conta') == 'api' and r.get('do_plano'), r)
caso('a continuação sabe que é continuação (o pedido diz para conferir o que já foi feito)', 'CONTINUAÇÃO' in E['texto'])
caso('o resultado guarda a FONTE DA CHAVE que o próprio Claude Code disse (os créditos)', r and r.get('fonte_chave') == 'ANTHROPIC_API_KEY', r and r.get('fonte_chave'))
caso('o custo dos créditos é anotado no caderno das cotas (o único)', abs(C.le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0) - 0.01) < 1e-9, C.le(cotas.periodo('claude_mes_usd')))
E, r = roda('site-1208-100600', 'VITRINE', 'conta as telas')
caso('com o plano no limite (menos de 1 h): o próximo já começa pelos créditos', E['chave'] and r and r.get('conta') == 'api', (E['chave'], r and r.get('conta')))
caso('passada 1 h, o plano é tentado de novo', T.conta(time.time() + T.E.PLANO_DESCANSA + 5) == 'plano')
cotas.sem_credito('mes'); os.remove(T.E.PLANO_CHEIO)   # o bolso do mês fechou (a Anthropic recusou) e o plano também acaba
E, r = roda('ajudante-1208-100650', 'ATALHO', 'LIMITE: pesquisa')
caso('plano no limite E os créditos do mês acabados: para com o motivo (nunca gasta sem saldo)', not E['chave'] and r and r['estado'] == 'erro' and 'limite' in r.get('motivo', ''), r)
os.remove(T.E.PLANO_CHEIO) if os.path.exists(T.E.PLANO_CHEIO) else None; cotas.recarregou('mes')
E, r = roda('app-1208-100700', 'OBRA', 'conta os botões')
caso('o olho lê o USO DO PLANO que o Claude Code manda (semana 87%, 5 h 45%) e guarda', r and r.get('plano', {}).get('semana') == 0.87 and T.E.plano().get('cinco_horas') == 0.45 and not T.E.plano_cheio(), (r and r.get('plano'), T.E.plano()))
E, r = roda('esboco-1208-100800', 'TRACO', 'REJEITA: confere o mapa')
caso('o plano no limite dito SÓ pelo Claude Code (rate_limit_event "rejected", sem frase): segue pelos créditos', E['chave'] and r and r['estado'] == 'pronto' and r.get('conta') == 'api' and r['do_plano']['limite'], r)
caso('fica nos créditos até a HORA que o Claude Code disse que o plano volta (e volta ao plano depois)', T.E.plano_cheio(1797051600 - 60) and not T.E.plano_cheio(1797051600 + 60) and T.conta(1797051600 + 60) == 'plano')
os.remove(T.E.PLANO_CHEIO)
E, r = roda('pc-1208-100900', 'OFICINA', 'QUEBRA: fotografa')
caso('o plano falhou por OUTRO motivo, sem dizer nada: o mesmo trabalho segue UMA vez pelos créditos (o projeto não estanca)', E['chave'] and r and r['estado'] == 'pronto' and r.get('conta') == 'api', r)
caso('…e isso não marca o plano como cheio (o próximo tenta o plano)', not T.E.plano_cheio() and T.conta() == 'plano')
caso('os créditos das sessões seguem a MESMA regra da escada: o caderno das cotas sem saldo = sem créditos', (cotas.sem_credito('mes'), not T.creditos(), cotas.recarregou('mes'))[1])
# 8 · CADA UM TEM A SUA VEZ (dono 26/12 14:19: "se eu falar com a stella a stella devia me responder · se eu falar com o Argus ele também · o trabalho DE NINGUÉM devia atropelar ou fazer fila"): o Argus trabalha e ninguém espera
T.SESSOES = SES
def diz(papel, tarefa, **k): return T.pede_local(papel, tarefa, raiz=RAIZ, pasta=os.path.join(SES, 'pedidos'), modelo='haiku', robo=papel.lower(), fala=tarefa.split(': ')[-1], **k)
def onde(pid): return T._lugar(next(x for x in T._RODANDO[T._grupo(pid)]['P'] if x['id'] == pid)) if T.rodando(pid) else None
def volta(pid, n=40):
    for _ in range(n):
        olha(); r = T.resultado(RAIZ, {'id': pid, 'papel': pid.split('-')[0].upper()}) or {}
        if r.get('estado') in T.ESTADOS_FIM: return r
        time.sleep(0.3)
    return {}
obra = diz('ARGUS', 'DEMORA: conserta as cameras', trabalho=True); olha(); time.sleep(0.5)
caso('o Argus trabalha no lugar dele', onde(obra) == 'argus' and T._RODANDO[obra]['pasta'].endswith('argus'), list(T._RODANDO))
s1 = diz('STELLA', 'uma pergunta', trabalho=False); r = volta(s1); E = json.load(open(ESPIA))
caso('a Stella responde na hora, no lugar dela, com o Argus trabalhando', r.get('estado') == 'pronto' and r.get('lugar') == 'stella' and E['cwd'].endswith('stella') and T.rodando(obra), r)
caso('…e sabe o que o Argus está fazendo, e que ali é só conversa', 'conserta as cameras' in E['texto'] and 'SÓ CONVERSA OU PERGUNTA' in E['texto'], E['texto'][:400])
a1 = diz('ARGUS', 'outra pergunta', trabalho=False); r = volta(a1)
caso('o próprio Argus responde enquanto trabalha (o Arauto)', r.get('estado') == 'pronto' and r.get('lugar') == 'argus-2' and T.rodando(obra), r)
a2 = diz('ARGUS', 'DEMORA: a proposta das telas', trabalho=True); olha(); time.sleep(0.5)
caso('outro trabalho do Argus anda ao mesmo tempo, sem atropelar o primeiro', onde(a2) == 'argus-2' and onde(obra) == 'argus' and T._grupo(a2) != obra, T._grupo(a2))
a3 = diz('ARGUS', 'MUDA %s: usa o azul' % obra, trabalho=True); n_ = 0
while n_ < 40 and onde(a3) != 'argus': olha(); time.sleep(0.2); n_ += 1
caso('o que MUDA um trabalho, quem pegou passa à conversa dele', T._grupo(a3) == obra and 'usa o azul' in [x['fala'] for x in T._espera(T._RODANDO[obra])] and T.resultado(RAIZ, {'id': a3, 'papel': 'ARGUS'}).get('lugar') == 'argus', (T._grupo(a3), n_))
s2, s3 = diz('STELLA', 'DEMORA: pensa', trabalho=False), diz('STELLA', 'mais uma', trabalho=False); olha(); time.sleep(0.3)
caso('duas perguntas à mesma: uma não espera a outra', onde(s2) == 'stella' and volta(s3).get('lugar') == 'stella-2')
e1 = diz('ELIA', 'DEMORA: ora comigo', trabalho=None); olha(); caso('a Elia também, no lugar dela; e o que ele diz a ela não se conta a mais ninguém', onde(e1) == 'elia' and T.o_que(T._RODANDO[e1]['p']) == 'a conversa com o senhor')
R_ = [dict(T.valida(dict(id='argus-1226-99999%d' % n, papel='ARGUS', tarefa='x', commit=BASE)), quem='chat', trabalho=(n > 0)) for n in range(3)]; _nos, T._nos_lugares = T._nos_lugares, lambda: []
caso('a última vaga é só para ele responder: nenhum trabalho a ocupa', [x[1][0]['lugar'] for x in T._reparte(R_)] == ['argus', 'argus-2', 'argus-3'] and all(l in T._vagas('argus')[:-1] or P == [R_[1]] for l, P in ((x[1][0]['lugar'], x[1]) for x in T._reparte([dict(R_[1], id='argus-1226-88888%d' % n) for n in range(5)])))); T._nos_lugares = _nos
caso('as câmeras: o olho que conversa é o Arauto', 'ARAUTO' not in T.olhos_agora() and (diz('ARGUS', 'DEMORA: fala', trabalho=False), olha(), T.olhos_agora().get('ARAUTO') or {})[2].get('faz') == 'conversando com o senhor')
P_, S_ = T.para_tudo(['argus']); caso('"Argus, para": para o que é dele, na hora, e diz o que era; os outros seguem', {x[0] for x in P_} == {'argus'} and ('argus', 'conserta as cameras') in P_ and {x[0] for x in S_} == {'stella', 'elia'} and not any(map(T.rodando, (obra, a2, a3))) and T.rodando(s2) and T.resultado(RAIZ, {'id': obra, 'papel': 'ARGUS'})['estado'] == 'parado', (P_, S_))
T.para_tudo(); caso('"parem": todos param', not T._nos_lugares(), list(T._RODANDO))
open(os.path.join(SES, 'stella', 'x.txt'), 'w').write('x'); caso('o arquivo que ela deixou é achado no lugar dela, e nada de fora', (T.no_lugar(s1, 'x.txt') or '').endswith('stella/x.txt') and T.no_lugar(s1, '../argus-sessao.json') is None)
for pid in list(T._RODANDO): T.para(pid)
print('\n'.join(casos)); # 09/12: o recomeço do plantão (código novo no main) NUNCA no meio de um trabalho — app-1209-023728 morreu assim
import importlib.util as _u
_sp = _u.spec_from_file_location('_pl_src', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'central', 'plantao.py'))
_src = open(_sp.origin, encoding='utf-8').read(); _ns = {}
exec(compile(_src[_src.index('def recomeco('):_src.index('def atualiza_argus(')], 'recomeco', 'exec'), _ns)
caso('código novo do plantão com trabalho rodando = ESPERA (nunca mata o trabalho)', _ns['recomeco'](True, {'app-1': {}}) == 'espera')
caso('código novo sem ninguém trabalhando = recomeça agora', _ns['recomeco'](True, {}) == 'agora')
caso('código igual = nada', _ns['recomeco'](False, {'x': 1}) is None)
print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
