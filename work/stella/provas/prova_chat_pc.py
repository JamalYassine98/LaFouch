# PROVA · O CHAT ÚNICO P4 — a sessão fora da mesa vira pedido ao olho–PC (aprovado 08/12: "APP, …" com a mesa fechada → o pedido ao
# olho–PC; o resumo volta no chat; o código só entra quando a sessão confere — "esperando a APP conferir"). Tudo de mentira.
import os, sys, json, tempfile, types
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); import trabalho as T, ponte_stella as P
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
# 1 · a mesma regra do nome do app (chat-unico.js chatPara)
for t, e in (('APP, olha a tela', ['APP']), ('APP e Esboço, vejam isso', ['APP', 'ESBOCO']), ('APP, Esboço, vejam', ['APP', 'ESBOCO']),
             ('Argus, bom dia', []), ('Titan e APP, vendas?', []), ('app me diz', ['APP']), ('olá, tudo bem?', []), ('Ideias y Nuvem, pensem', ['IDEIAS', 'NUVEM'])):
    caso('as sessões chamadas em "%s" = %s' % (t, e), T.chamadas(t) == e, T.chamadas(t))
# 2 · a conversa com sessão vira pedido local e fica pendente (não responde agora)
CX = tempfile.mkdtemp(); PED = []
T.pede_local = lambda s, tarefa, quem='chat', **k: PED.append((s, tarefa)) or '%s-1208-120000-001' % s.lower()
doc = {'_nome': 'projects/x/databases/(default)/documents/stellaPedidos/conv1', '_id': 'conv1', 'dados': {'texto': 'APP e Esboço, conferem a tela de Início?', 'lugar': 'sala'}}
r = P.conversa(CX, doc, 'argus', pensa=lambda m, h: {'resposta': 'não devia pensar'})
caso('a conversa "APP e Esboço, …" não responde na hora (fica "recebido" até os olhos terminarem)', r is None, r)
caso('um pedido ao olho–PC por sessão, com a mensagem do dono e o pedido do resumo curto', [s for s, _ in PED] == ['APP', 'ESBOCO'] and all('conferem a tela de Início' in t and 'resumo final' in t for _, t in PED), PED)
pend = json.load(open(os.path.join(CX, P.PENDENTES)))
caso('a conversa fica guardada na caixa (sobrevive a religar o PC)', len(pend) == 1 and pend[0]['doc']['_id'] == 'conv1' and len(pend[0]['trabalhos']) == 2, pend)
# 3 · ainda trabalhando → não responde; terminou → responde a fala de cada uma
RES = {'app-1208-120000-001': {'estado': 'rodando'}, 'esboco-1208-120000-001': {'estado': 'pronto', 'resumo': 'Conferi: igual ao aprovado.', 'commit': 'a', 'ramo': 'c'}}
T.resultado = lambda raiz, p: RES.get(p['id'])
DIFF = {'out': ''}
P.subprocess = types.SimpleNamespace(run=lambda a, **k: types.SimpleNamespace(stdout=DIFF['out'] if a[-1].endswith('origin/b') else '', returncode=0))   # só o ramo da APP mudou arquivos
RESP = []; P.responde = lambda d, est, res, tok: RESP.append((d['_id'], est, json.loads(res)))
n = P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX)
caso('uma sessão ainda trabalhando: a conversa espera (não responde pela metade)', n == 0 and not RESP, RESP)
RES['app-1208-120000-001'] = {'estado': 'pronto', 'resumo': 'Mudei o título.', 'commit': 'a', 'ramo': 'b'}
DIFF['out'] = 'src/60-vendas.js\ndocs/status/pc/resultados/app-1.json\n'
n = P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX)
F = RESP and {f['sessao']: f['texto'] for f in RESP[-1][2]['falas']}
caso('as duas terminaram: responde "feito" com a fala de cada sessão', n == 1 and RESP[-1][:2] == ('conv1', 'feito') and set(F) == {'APP', 'ESBOCO'}, RESP)
caso('mexeu em código: "esperando a APP conferir" (só os arquivos de verdade, não o resultado)', F and 'mudou 1 arquivo — esperando a APP conferir' in F['APP'], F)
caso('a ESBOCO só conferiu (sem arquivo): o resumo dela, sem o "esperando"', F and 'esperando' not in F['ESBOCO'] and 'igual ao aprovado' in F['ESBOCO'], F)
caso('respondida, sai da caixa (não responde duas vezes)', json.load(open(os.path.join(CX, P.PENDENTES))) == [] and P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX) == 0)
# 4 · o olho não deu: diz por quê (nunca fica mudo)
P._pendente(CX, doc, [{'sessao': 'APP', 'id': 'app-x'}]); RES['app-x'] = {'estado': 'erro', 'motivo': 'o Claude Code não está instalado no Ubuntu do PC'}
P.fecha_pendentes(CX, 'tok', log=lambda t: None, raiz=CX)
caso('o olho falhou: a fala diz o motivo', 'não está instalado' in RESP[-1][2]['falas'][0]['texto'], RESP[-1])
# 5 · conversa sem sessão: o Argus responde como sempre
PED.clear()
P.vigia = None
import vigia; vigia.atende = lambda texto, em, h, fala, CX, log, lugar=None, pensa=None: (fala('Bom dia, senhor.'), {'degrau': 'Groq'})[1]
r = P.conversa(CX, dict(doc, dados={'texto': 'Argus, bom dia', 'lugar': 'sala'}), 'argus')
caso('"Argus, bom dia": responde na hora, sem pedido ao PC', r and json.loads(r)['texto'] == 'Bom dia, senhor.' and not PED, r)
# 5b · O RECADO NO CHAT (dono 09/12 01:58: "ligue o esboço" — o recado ficava dentro da resposta e ninguém o recebia): vira pedido ao olho–PC
PED.clear(); CX2 = tempfile.mkdtemp()
vigia.atende = lambda texto, em, h, fala, CX, log, lugar=None, pensa=None: (fala('Avisei a ESBOCO, senhor.'), {'degrau': 'Groq', 'recado': {'sessao': 'ESBOCO', 'texto': 'ligue o esboço'}})[1]
r = P.conversa(CX2, dict(doc, dados={'texto': 'Argus, liga o Esboço para mim', 'lugar': 'sala'}), 'argus')
pend = json.load(open(os.path.join(CX2, P.PENDENTES)))
caso('o recado vira pedido ao olho–PC da sessão (com o recado e a mensagem do dono) e espera a resposta dela no chat', PED and PED[0][0] == 'ESBOCO' and 'ligue o esboço' in PED[0][1] and 'liga o Esboço' in PED[0][1] and pend and pend[0]['trabalhos'][0]['sessao'] == 'ESBOCO', (PED, pend))
caso('a resposta do Argus é só a dele (o recado não vai colado dentro dela)', json.loads(r)['texto'] == 'Avisei a ESBOCO, senhor.', r)
# 6 · os olhos vêm sozinhos à mesa (dono 08/12): a mesa chamou sessões → um pedido ao olho–PC de cada uma (sem o Argus, sem robôs)
PED2 = []
ids = P.olhos_na_mesa('509640', ['ARGUS', 'APP', 'ESBOCO', 'TITAN'], pede=lambda s, t, q, modelo=None: PED2.append((s, t, q, modelo)) or s.lower() + '-x')
caso('a mesa é conversa: os olhos da mesa nascem no Haiku, não no Opus (dono 09/12: 10 dólares em frases simples)', all(x[3] == 'haiku' for x in PED2), PED2)
# 6b · a memória compartilhada, só o pedaço (dono 09/12 08:29): o cartão da FENIX + os trechos do índice vão DENTRO da ordem; nada de reler
import tempfile; _r = tempfile.mkdtemp(); os.makedirs(os.path.join(_r, 'work/esbocos'))
open(os.path.join(_r, 'work/esbocos/FENIX-APP.md'), 'w', encoding='utf-8').write('# F\n## Quem você é\nAPP implementa.\n## O feito\n' + 'x' * 9000 + '\n## ABERTO\n1. item 141\n')
_p = {'id': 'app-1', 'papel': 'APP', 'tarefa': 'conserte o botão do carrinho', 'quem': 'chat'}
_m = T.memoria_do_pedido(_p, _r, busca=lambda t, n: [{'arq': 'docs/APP-MAPA.md', 'linha': 9, 'texto': 'Carrinho: botão aprovado'}])
_mm = T.memoria_do_pedido(dict(_p, quem='mesa 1'), _r, busca=lambda t, n: [{'arq': 'X', 'linha': 1, 'texto': 'NAO'}])
_o = T.instrucao(_p, _m)
caso('a memória: o cartão (quem + aberto, sem o feito longo) e o trecho do mapa vão na ordem; a mesa leva só o cartão; a ordem não manda reler o CLAUDE.md',
     'APP implementa' in _m and 'item 141' in _m and 'xxx' not in _m and 'APP-MAPA.md:9' in _m and 'NAO' not in _mm and 'APP implementa' in _mm
     and _m in _o and 'conserte o botão' in _o and 'NÃO releia' in _o, _o[:600])
caso('a mesa chamou ARGUS, APP, ESBOCO e TITAN: o PC abre só os olhos APP e ESBOCO', [x[0] for x in PED2] == ['APP', 'ESBOCO'] and ids == ['app-x', 'esboco-x'], PED2)
caso('a instrução: entrar SEM variável no comando (o mesa.py lê a chave sozinho; o Claude sem janela bloqueia "$…" — PC 09/12 07:55), escutar e responder com mesa.py diz, até a mesa fechar',
     all('$' not in t and ('entra %s -' % s) in t and 'mesa.py diz' in t and 'escuta' in t and 'fechou' in t for s, t, _, _m in PED2), PED2)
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
# 7b · cada sessão, a sua chave (PC 09/12 08:35: APP/ESBOCO/NUVEM/SITE recusados com a chave do PC — e cada recusa tranca a mesa)
_pedidas = []
M.subprocess.run = lambda a, **k: _pedidas.append(a[-1]) or SP.CompletedProcess(a, 0, stdout='')
_e2 = {n: os.environ.pop(n) for n in list(os.environ) if n.startswith('ARGUS_MESA_CHAVE')}
os.environ['ARGUS_MESA_CHAVE'] = 'p' * 30; k4 = M.chave_do_ambiente('APP'); k5 = M.chave_do_ambiente('PC')
os.environ['ARGUS_MESA_CHAVE_APP'] = 'q' * 30; k6 = M.chave_do_ambiente('APP')
for n in [n for n in os.environ if n.startswith('ARGUS_MESA_CHAVE')]: os.environ.pop(n)
os.environ.update(_e2); M.subprocess.run = _run
_tentou = []; M.pede_codigo = lambda s, k: _tentou.append(s) or sys.exit('x')
M.chave_do_ambiente = lambda s='PC': ''
try: M.entra('APP', '-')
except SystemExit as e: _msg = str(e)
caso('a chave de cada sessão: a APP não usa a do PC (procura ARGUS_MESA_CHAVE_APP); o PC usa a sua; sem chave, nem tenta (não tranca a mesa)',
     k4 == '' and k5 == 'p' * 30 and k6 == 'q' * 30 and any('ARGUS_MESA_CHAVE_APP' in x for x in _pedidas) and not _tentou and 'ARGUS_MESA_CHAVE_APP' in _msg, (k4, _pedidas, _tentou))
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
