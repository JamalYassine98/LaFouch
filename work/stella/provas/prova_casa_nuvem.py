# PROVA · OS O ARGUS NA NUVEM (dono 09/12, work/esbocos/olhos-nuvem): o pedido que o PC não pegou em 6 min roda na nuvem pelos créditos;
# o PC, quando volta, não toca nele; o teto do dia vale. Tudo de mentira (nada roda o Claude Code).
import os, sys, time, json
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); import trabalho as T, casa_nuvem as O
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
agora = time.time(); quando = lambda s: time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(agora - s))
P = [{'id': 'app-1209-010000', 'papel': 'APP', 'tarefa': 'x', 'commit': 'a' * 40, 'em': quando(900)},
     {'id': 'esboco-1209-010100', 'papel': 'ESBOCO', 'tarefa': 'y', 'commit': 'a' * 40, 'em': quando(60)},
     {'id': 'nuvem-1209-010200', 'papel': 'NUVEM', 'tarefa': 'z', 'commit': 'a' * 40, 'em': quando(1200), 'quem': 'mesa'},
     {'id': 'site-1209-010300', 'papel': 'SITE', 'tarefa': 'w', 'commit': 'a' * 40, 'em': quando(1200)},
     {'id': 'pc-1209-010400', 'papel': 'PC', 'tarefa': 'v', 'commit': 'a' * 40, 'em': quando(1200), 'para': True}]
RES = {'site-1209-010300': {'estado': 'pronto'}}
T.pedidos = lambda raiz, *a: [dict(p) for p in P]; T.valida = lambda b: b; T.resultado = lambda raiz, p: RES.get(p['id'])
v = [p['id'] for p in O.pendentes('/x', agora)]
caso('o PC não pegou em 6 min → vai para a nuvem', 'app-1209-010000' in v, v)
caso('pedido de 1 min atrás: espera o PC (ele pega em até 1 min se ligado)', 'esboco-1209-010100' not in v, v)
caso('o olho da MESA não vai para a nuvem (precisa da chave do PC)', 'nuvem-1209-010200' not in v, v)
caso('o que já tem resultado (o PC ou a nuvem pegou) e o "para" ficam de fora', 'site-1209-010300' not in v and 'pc-1209-010400' not in v, v)
# o PC caiu no meio (a luz, 09/12): o "rodando" dele sem notícia há mais de ORFAO volta para a nuvem; o recente, não
RES.update({'pc-x': {'estado': 'rodando', 'onde': 'pc'}, 'pc-y': {'estado': 'rodando', 'onde': 'pc'}})
P2 = [{'id': 'pc-x', 'papel': 'PC', 'tarefa': 'a', 'commit': 'a' * 40, 'em': quando(9000)}, {'id': 'pc-y', 'papel': 'PC', 'tarefa': 'b', 'commit': 'a' * 40, 'em': quando(9000)}]
T.pedidos = lambda raiz, *a: [dict(p) for p in P2]; O._ultimo = lambda raiz, p: agora - (O.ORFAO + 60 if p['id'] == 'pc-x' else 600)
v = [p['id'] for p in O.pendentes('/x', agora)]
caso('o "rodando" do PC parado há mais de %d min (ele caiu) volta para a nuvem; o de 10 min, não' % (O.ORFAO // 60), v == ['pc-x'], v)
# o PC, quando volta, não toca no pedido da nuvem (nem o marca órfão)
ORF = []; T._orfao = lambda *a, **k: ORF.append(a[1]['id']); COM = []; T.comeca = lambda raiz, p, *a, **k: COM.append(p['id']) or 'rodando'
RES2 = {'app-1209-010000': {'estado': 'rodando', 'onde': 'nuvem'}}
T.pedidos = lambda raiz, *a: [dict(P[0])]; T.resultado = lambda raiz, p: RES2.get(p['id'])
T.olha(raiz='/x', pasta_sessoes='/tmp/x', avisa=lambda t: None)
caso('o PC volta: o pedido "rodando" da NUVEM não é órfão nem recomeça', ORF == [] and COM == [], (ORF, COM))
RES2['app-1209-010000'] = {'estado': 'rodando'}   # o "rodando" do próprio PC (de antes de religar) continua sendo órfão
T.olha(raiz='/x', pasta_sessoes='/tmp/x', avisa=lambda t: None)
caso('o "rodando" do PC (sem onde=nuvem) continua sendo órfão, como antes', ORF == ['app-1209-010000'], ORF)
# o teto do dia e a chave
dia = time.strftime('%m%d', time.gmtime()); REFS = {'origin/pc/app/app-%s-010000' % dia: {'onde': 'nuvem', 'custo_usd': 6.5},
                                                     'origin/pc/esboco/esboco-%s-020000' % dia: {'onde': 'pc', 'custo_usd': 9},
                                                     'origin/pc/site/site-0101-030000': {'onde': 'nuvem', 'custo_usd': 50}}
class R:
    def __init__(s, out): s.stdout = out; s.returncode = 0
def g(raiz, *a):
    if a[0] == 'for-each-ref': return R('\n'.join(REFS))
    ref, cam = a[1].split(':', 1); return R(json.dumps(REFS[ref]))
T._g = g
caso('o gasto de hoje soma só os olhos na NUVEM de HOJE (não o PC, não outro dia)', O.gasto_hoje('/x') == 6.5, O.gasto_hoje('/x'))
os.environ.pop('ANTHROPIC_API_KEY', None); os.environ.pop('STELLA_ANTHROPIC_API_KEY', None)
caso('sem o segredo da chave: não faz nada', O.main('/x', '/tmp/x') == [])
os.environ['ANTHROPIC_API_KEY'] = 'k'; O.TETO_USD = 5; O.pendentes = lambda raiz: [P[0]]
caso('o teto do dia atingido: nenhum pedido começa', O.main('/x', '/tmp/x') == [])
O.TETO_USD = 10; FEZ = []; O.roda = lambda raiz, p, pasta: FEZ.append(p['id']) or 'pronto'; T.resultado = lambda raiz, p: None
caso('abaixo do teto: roda o pedido (um por vez)', O.main('/x', '/tmp/x') == [('app-1209-010000', 'pronto')] and FEZ == ['app-1209-010000'])
y = open(os.path.join(L, '.github/workflows/olho-nuvem.yml'), encoding='utf-8').read()
caso('o robô: a chave LIDA do cofre da casa pela ponte (nunca guardada no GitHub, mascarada), espera do PC no push, rede de 15 min, um de cada vez', 'secrets.ANTHROPIC_API_KEY' not in y and 'google-github-actions/auth' in y and 'add-mask' in y and 'id-token: write' in y and 'sleep 390' in y and 'cron' in y and 'cancel-in-progress: false' in y and 'playwright install' in y and 'ARGUS_CHROMIUM' in y)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
