# PROVA · O CHAT ÚNICO P4 — a sessão fora da mesa vira pedido ao olho–PC (aprovado 08/12: "Obra, …" com a mesa fechada → o pedido ao
# olho–PC; o resumo volta no chat; o código só entra quando a sessão confere — "esperando a OBRA conferir"). Tudo de mentira.
import os, sys, json, tempfile, types
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); import trabalho as T, ponte_stella as P
sys.path.insert(0, L + '/work/stella/cerebro'); import escada; escada._linhas = lambda: []   # o caderno da escada VAZIO: a prova mede o palpite, não o que o caderno real (a nuvem) já aprendeu
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
# 1 · a mesma regra do nome do app (chat-unico.js chatPara)
for t, e in (('Obra, olha a tela', ['OBRA']), ('Obra e Traço, vejam isso', ['OBRA', 'TRACO']), ('Obra, Traço, vejam', ['OBRA', 'TRACO']),
             ('Argus, bom dia', []), ('Titan e Obra, vendas?', []), ('obra me diz', ['OBRA']), ('olá, tudo bem?', []), ('Traço y Cofre, pensem', ['TRACO', 'COFRE'])):
    caso('as sessões chamadas em "%s" = %s' % (t, e), T.chamadas(t) == e, T.chamadas(t))
# 2 · a conversa com sessão vira pedido local e fica pendente (não responde agora)
CX = tempfile.mkdtemp(); PED = []
T.pede_local = lambda s, tarefa, quem='chat', **k: PED.append((s, tarefa)) or '%s-1208-120000-001' % s.lower()
doc = {'_nome': 'projects/x/databases/(default)/documents/stellaPedidos/conv1', '_id': 'conv1', 'dados': {'texto': 'Obra e Traço, conferem a tela de Início?', 'lugar': 'sala'}}
r = P.conversa(CX, doc, 'argus', pensa=lambda m, h: {'resposta': 'não devia pensar'})
caso('a conversa "Obra e Traço, …" não responde na hora (fica "recebido" até os olhos terminarem)', r is None, r)
caso('um pedido ao olho–PC por sessão, com a mensagem do dono e o pedido do resumo curto', [s for s, _ in PED] == ['OBRA', 'TRACO'] and all('conferem a tela de Início' in t and 'resumo final' in t for _, t in PED), PED)
pend = json.load(open(os.path.join(CX, P.PENDENTES)))
caso('a conversa fica guardada na caixa (sobrevive a religar o PC)', len(pend) == 1 and pend[0]['doc']['_id'] == 'conv1' and len(pend[0]['trabalhos']) == 2, pend)
# 3 · ainda trabalhando → não responde; terminou → responde a fala de cada uma
RES = {'obra-1208-120000-001': {'estado': 'rodando'}, 'traco-1208-120000-001': {'estado': 'pronto', 'resumo': 'Conferi: igual ao aprovado.', 'commit': 'a', 'ramo': 'c'}}
T.resultado = lambda raiz, p: RES.get(p['id'])
DIFF = {'out': ''}
P.subprocess = types.SimpleNamespace(run=lambda a, **k: types.SimpleNamespace(stdout=DIFF['out'] if a[-1].endswith('origin/b') else '', returncode=0))   # só o ramo da OBRA mudou arquivos
RESP = []; P.responde = lambda d, est, res, tok: RESP.append((d['_id'], est, json.loads(res)))
n = P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX)
caso('uma sessão ainda trabalhando: a conversa espera (não responde pela metade)', n == 0 and not RESP, RESP)
RES['obra-1208-120000-001'] = {'estado': 'pronto', 'resumo': 'Mudei o título.', 'commit': 'a', 'ramo': 'b'}
DIFF['out'] = 'src/60-vendas.js\ndocs/status/pc/resultados/app-1.json\n'
n = P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX)
F = RESP and {f['sessao']: f['texto'] for f in RESP[-1][2]['falas']}
caso('as duas terminaram: responde "feito" com a fala de cada sessão', n == 1 and RESP[-1][:2] == ('conv1', 'feito') and set(F) == {'OBRA', 'TRACO'}, RESP)
caso('mexeu em código: "esperando a OBRA conferir" (só os arquivos de verdade, não o resultado)', F and 'mudou 1 arquivo — esperando a OBRA conferir' in F['OBRA'], F)
caso('a TRACO só conferiu (sem arquivo): o resumo dela, sem o "esperando"', F and 'esperando' not in F['TRACO'] and 'igual ao aprovado' in F['TRACO'], F)
caso('respondida, sai da caixa (não responde duas vezes)', json.load(open(os.path.join(CX, P.PENDENTES))) == [] and P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX) == 0)
# 4 · o olho não deu: diz por quê (nunca fica mudo)
P._pendente(CX, doc, [{'sessao': 'OBRA', 'id': 'app-x'}]); RES['app-x'] = {'estado': 'erro', 'motivo': 'o Claude Code não está instalado no Ubuntu do PC'}
P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX)
caso('o olho falhou: a fala diz o motivo', 'não está instalado' in RESP[-1][2]['falas'][0]['texto'], RESP[-1])
# 5 · conversa sem sessão: o Argus responde como sempre
PED.clear()
P.vigia = None
import vigia; vigia.atende = lambda texto, em, h, fala, CX, log, lugar=None, pensa=None, **k: (fala('Bom dia, senhor.'), {'degrau': 'Groq'})[1]
r = P.conversa(CX, dict(doc, dados={'texto': 'Argus, bom dia', 'lugar': 'sala'}), 'argus')
caso('"Argus, bom dia": responde na hora, sem pedido ao PC', r and json.loads(r)['texto'] == 'Bom dia, senhor.' and not PED, r)
# 5b · O RECADO NO CHAT (dono 09/12 01:58: "ligue o traço" — o recado ficava dentro da resposta e ninguém o recebia): vira pedido ao olho–PC
PED.clear(); CX2 = tempfile.mkdtemp()
vigia.atende = lambda texto, em, h, fala, CX, log, lugar=None, pensa=None, **k: (fala('Avisei a TRACO, senhor.'), {'degrau': 'Groq', 'recado': {'sessao': 'TRACO', 'texto': 'ligue o traço'}})[1]
r = P.conversa(CX2, dict(doc, dados={'texto': 'Argus, liga o Traço para mim', 'lugar': 'sala'}), 'argus')
pend = json.load(open(os.path.join(CX2, P.PENDENTES)))
caso('o recado vira pedido ao olho–PC da sessão (com o recado e a mensagem do dono) e espera a resposta dela no chat', PED and PED[0][0] == 'TRACO' and 'ligue o traço' in PED[0][1] and 'liga o Traço' in PED[0][1] and pend and pend[0]['trabalhos'][0]['sessao'] == 'TRACO', (PED, pend))
caso('a conversa fica "recebido" até a sessão responder (11/12 22:18: o "Avisei" na hora fazia a resposta da sessão bater em feito → feito)', r is None, r)
# 6 · os olhos vêm sozinhos à mesa (dono 08/12): a mesa chamou sessões → um pedido ao olho–PC de cada uma (sem o Argus, sem robôs)
import threading as TH
class _Fio:
    def __init__(s, c, x): s.x = x; s.vivo = False
    def start(s): s.vivo = True; OUV.append(s.x)
    def is_alive(s): return s.vivo
OUV = []; P._OUVIDOS.clear()
ids = P.olhos_na_mesa('509640', ['ARGUS', 'OBRA', 'TRACO', 'TITAN'], ouvir=_Fio)
ids2 = P.olhos_na_mesa('509640', ['OBRA'], ouvir=_Fio)
caso('a mesa chamou ARGUS, OBRA, TRACO e TITAN: o PC põe um OUVIDO só para OBRA e TRACO (e não um segundo para quem já escuta)',
     OUV == ['OBRA', 'TRACO'] and ids == ['OBRA', 'TRACO'] and ids2 == [], (OUV, ids, ids2))
P._OUVIDOS.clear()
# 6b · O OUVIDO (dono 09/12 09:12: "a sessão FÊNIX é justamente isso" + "a escada INTELIGENTE"): a escuta é do plantão; cada mensagem
# do dono acorda um olho NOVO, no modelo que a escada escolhe pela MENSAGEM (não pela instrução — antes era sempre Opus)
def ouve(msgs, rodando=lambda pid: False):
    PED3, VOLTAS, fila = [], [], list(msgs)
    def novas(s):
        if not fila: raise SystemExit('a mesa fechou')
        return fila.pop(0)
    P.ouvido('509640', 'OFICINA', log=lambda t: None, entra=lambda s: True, novas=novas,
             ultimas=lambda s: [{'de': 'dono', 'texto': 'oi PC'}, {'de': 'sessao', 'sessao': 'OFICINA', 'texto': 'Estou aqui.'}],
             pede=lambda s, t, q, modelo=None: PED3.append((s, t, q, modelo)) or 'pc-%d' % len(PED3), volta=lambda: VOLTAS.append(1),
             rodando=rodando, espera=0)
    return PED3, VOLTAS
dono = lambda t: [{'de': 'dono', 'texto': t, 'em': '2026-12-09T09:00:00Z'}]
PED3, VOLTAS = ouve([dono('Oficina, lista as sessões que estão na mesa'), [], dono('Oficina, conserta o laço do plantão e publica')])
caso('cada mensagem do dono → um olho novo (e o plantão o começa na hora); o tempo vazio não acorda ninguém', len(PED3) == 2 and len(VOLTAS) == 2, PED3)
caso('a escada escolhe pela MENSAGEM: listar = haiku; consertar = opus', [x[3] for x in PED3] == ['haiku', 'opus'], [x[3] for x in PED3])
caso('o olho novo recebe o fio da mesa, responde com mesa.py diz e NÃO entra nem escuta (o ouvido faz isso, sem tokens)',
     all('Estou aqui.' in t and 'mesa.py diz OFICINA' in t and 'NÃO rode' in t and '$' not in t and q == 'mesa 509640' for _, t, q, _ in PED3), PED3[0][1][:400])
caso('a instrução de sempre (sem a mensagem) não puxa o Opus: a conversa simples fica no barato', P.modelo_da_mesa(dono('Oficina, bom dia')) != 'opus', P.modelo_da_mesa(dono('Oficina, bom dia')))
R = {'n': 0}
def ocupado(pid): R['n'] += 1; return R['n'] < 3   # o 1º olho trabalha por 2 voltas
PED4, _ = ouve([dono('Oficina, conta as telas'), dono('Oficina, e agora?')], rodando=ocupado)
caso('um olho por vez: enquanto o da mensagem anterior trabalha, a próxima espera e vai junto ao seguinte', len(PED4) == 2 and R['n'] >= 3, (len(PED4), R))
caso('a mesa fechou: o ouvido sai sozinho (sem erro)', True)
# 7 · a chave vem do ambiente ou, sem ele, da variável de usuário do Windows (o olho–PC nasce sem ARGUS_MESA_CHAVE no ambiente)
import importlib.util, subprocess as SP
_sp = importlib.util.spec_from_file_location('mesa_t', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'mesa.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
_env, _run = os.environ.get('ARGUS_MESA_CHAVE'), M.subprocess.run
os.environ['ARGUS_MESA_CHAVE'] = 'a' * 30; k1 = M.chave_do_ambiente()
os.environ.pop('ARGUS_MESA_CHAVE')
M.subprocess.run = lambda *a, **k: SP.CompletedProcess(a, 0, stdout='b' * 30 + '\r\n'); k2 = M.chave_do_ambiente()
def _sem(*a, **k): raise FileNotFoundError('powershell.exe')
M.subprocess.run = _sem; k3 = M.chave_do_ambiente()
M.subprocess.run = _run
if _env is not None: os.environ['ARGUS_MESA_CHAVE'] = _env
caso('a chave: do ambiente; sem ele, do Windows (sem o \\r\\n); sem os dois, vazia (entra diz "falta a chave")', (k1, k2, k3) == ('a' * 30, 'b' * 30, ''), (len(k1), len(k2), k3))
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
