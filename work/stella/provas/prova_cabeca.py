"""A CABEÇA, do pedido à resposta: a página "cabeca" inteira (conversa · caixa · claudinho · pasta · aberta · entra · travas · muda · olhos · pensa · tempo · parar · dono · ramo · mexeu · passo · confere), e quem paga
(custo.plano · custo.creditos). De mentira: um GitHub numa pasta, e um Claude Code que faz o que a tarefa diz entre « ». O git é o de verdade."""
from de_mentira import caso, fim, pasta, so_no_pc
import json, os, re, shutil, subprocess, time
import bateria, caminho_da_cabeca as cabeca, casa, cotas, escada, livro_das_cotas, pedido_a_cabeca as pedido, registro_da_cabeca as registro, resposta_da_cabeca as resposta, travas, vagas
from escada import quem_paga

if not shutil.which('git'): so_no_pc('não há git nesta máquina')
B = pasta(); ORIGEM, RAIZ, SES, CLAUDE, ESPIA = (os.path.join(B, x) for x in ('origem.git', 'projeto', 'sessoes', 'claude', 'espia')); os.makedirs(SES)
pedido.SESSOES = resposta.SESSOES = cabeca.SESSOES = SES; pedido.CAIXA = os.path.join(SES, 'pedidos'); cotas.usar(livro_das_cotas.LivroNaMemoria()); cotas.poe_plano('max', 12, 10)
g = lambda *a, onde=RAIZ: subprocess.run(['git', '-C', onde, *a], capture_output=True, text=True).stdout.strip()
subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', ORIGEM]); subprocess.run(['git', 'clone', '-q', ORIGEM, RAIZ], capture_output=True)
for k, v in (('user.name', 'prova'), ('user.email', 'p@p')): g('config', k, v)
def envia(nome, texto): f = os.path.join(RAIZ, nome); os.makedirs(os.path.dirname(f) or RAIZ, exist_ok=True); open(f, 'w', encoding='utf-8').write(texto); g('add', '-A'); g('commit', '-qm', nome); g('push', '-q', 'origin', 'HEAD:main')
envia('LEIA.md', 'projeto\n'); BASE = g('rev-parse', 'HEAD')
open(CLAUDE, 'w', encoding='utf-8').write(r'''#!/usr/bin/env python3
"""o Claude Code de mentira: fica aberto enquanto a entrada estiver, e responde a cada pedido o que a tarefa dele manda entre « »"""
import json, os, re, sys, time
diz = lambda x: print(json.dumps(x, ensure_ascii=False), flush=True); pago = 'ANTHROPIC_API_KEY' in os.environ; eu = 'conversa-%d' % os.getpid(); R = 'docs/status/pc/resultados/'
bloco = lambda *b: diz({'type': 'assistant', 'message': {'id': str(time.time()), 'usage': {'input_tokens': 10, 'output_tokens': 5}, 'content': list(b)}})
uso = lambda estado, quanto: diz({'type': 'rate_limit_event', 'rate_limit_info': {'status': estado, 'resetsAt': VOLTA, 'rateLimitType': 'seven_day', 'utilization': quanto, 'unifiedWindows': {'five_hour': {'utilization': 0.45, 'resetsAt': VOLTA, 'status': 'allowed'}, 'seven_day': {'utilization': quanto, 'resetsAt': VOLTA, 'status': estado}}}})
VOLTA = int(time.time()) + 5000
diz({'type': 'system', 'subtype': 'init', 'apiKeySource': 'ANTHROPIC_API_KEY' if pago else 'none', 'session_id': eu})
devendo = False      # um trabalho que demora ainda está no meio: a vez dela não acaba
for linha in sys.stdin:
    tx = json.loads(linha)['message']['content']; respondeu = False
    open(ESPIA, 'a').write(json.dumps({'args': sys.argv[1:], 'texto': tx, 'pago': pago, 'reserva': 'ANTHROPIC_RESERVA_API_KEY' in os.environ, 'git': os.environ.get('LF_GIT'), 'pasta': os.getcwd(), 'eu': eu}) + '\n')
    for p in re.split(r'(?m)^PEDIDO (?=[a-z0-9-]+ —)', tx)[1:]:
        id_, (faz, com) = p.split()[0], (re.findall(r'«(\w+)\s*([^»]*)»', p) or [('', '')])[0]
        if faz == 'DEMORA': devendo = True; bloco({'type': 'tool_use', 'id': 'l1', 'name': 'Read', 'input': {'file_path': '/x/mapa.md'}}); continue
        if faz == 'LIMITE' and not pago: open('meio.txt', 'w').write('metade'); diz({'type': 'result', 'is_error': True, 'result': 'Claude AI usage limit reached|1765300000', 'num_turns': 2, 'total_cost_usd': 0.02}); sys.exit(1)
        if faz == 'REJEITA' and not pago: uso('rejected', 1.0); diz({'type': 'result', 'is_error': True, 'result': 'xyz', 'num_turns': 1}); sys.exit(1)
        if faz == 'QUEBRA' and not pago: sys.exit(7)
        if faz == 'OLHO':
            bloco({'type': 'tool_use', 'id': 'o1', 'name': 'Agent', 'input': {'subagent_type': 'olho', 'description': 'mede a tela', 'prompt': 'Você é o OLHO3. ' + id_}}); time.sleep(0.2)
            if com == 'trabalha': continue
            if com: os.makedirs(R, exist_ok=True); json.dump({'passou': com == 'passou', 'motivo': 'a tela saiu torta' if com != 'passou' else 'igual ao retrato'}, open(R + id_ + '.conferencia.json', 'w'))
        if faz == 'ARQUIVO': open('feito.txt', 'w').write('feito\n')
        if faz == 'ACHOU': com = str(os.path.exists('meio.txt'))
        bloco({'type': 'text', 'text': 'PEDIDO %s: %s' % (id_, 'É DE ' + com if faz == 'MUDA' else 'PARA O DONO: Contei 12 telas. %s — TÉCNICO: nada' % com)}); respondeu = True
    if not pago: uso('allowed_warning', 0.87)
    if respondeu and not devendo: diz({'type': 'result', 'is_error': False, 'result': 'Pronto.', 'num_turns': 3, 'total_cost_usd': 0.01})
'''.replace('ESPIA', repr(ESPIA))); os.chmod(CLAUDE, 0o755); os.environ.update(ANTHROPIC_API_KEY='mentira', ANTHROPIC_RESERVA_API_KEY='mentira', STELLA_CLAUDE=CLAUDE)
DISSE = []; olha = lambda: cabeca.olha(RAIZ, CLAUDE, SES, DISSE.append)
def viu(): return [json.loads(l) for l in open(ESPIA, encoding='utf-8')] if os.path.exists(ESPIA) else []


def do_claudinho(id_, tarefa, papel='ARGUS', **k): envia(os.path.join(pedido.PASTA, id_ + '.json'), json.dumps(dict({'id': id_, 'papel': papel, 'tarefa': tarefa, 'commit': BASE, 'quem': 'CLAUDINHO'}, **k))); return pedido.valida(dict({'id': id_, 'papel': papel, 'tarefa': tarefa, 'commit': BASE, 'quem': 'CLAUDINHO'}, **k))
def da_fala(papel, fala, **k): time.sleep(0.002); id_ = pedido.pede(papel, fala, raiz=RAIZ, robo=papel.lower(), fala=fala, **k); return pedido.valida(next(p for p in pedido.da_caixa_do_pc() if p['id'] == id_))
def ate_que(o_que, prazo=15):
    """uma volta, que começa o que chegou; e depois só se olha de perto, sem falar com o GitHub, até acontecer"""
    olha(); ate = time.time() + prazo
    while not o_que() and time.time() < ate: time.sleep(0.03); cabeca.o_que_roda()
casa.raiz = lambda: RAIZ
def termina(p): ate_que(lambda: not vagas.do_pedido(p['id']) and (resposta.le(RAIZ, p) or {}).get('estado') in (*resposta.ACABOU, resposta.ADIADO)); return resposta.le(RAIZ, p) or {}
def comeca(p): ate_que(lambda: '"Read"' in (lambda v: v.escrito() if v else '')(vagas.do_pedido(p['id']))); return vagas.do_pedido(p['id'])
onde = lambda p: (lambda v: v and vagas.lugar(v.p))(vagas.do_pedido(p['id']))


# DO CLAUDINHO: o pedido vem pelo main, e o trabalho volta num ramo dele
p = do_claudinho('argus-0101-100000', 'conta quantas telas tem o mapa «ARQUIVO»'); r = termina(p); E = viu()[-1]; g('fetch', '-q', 'origin')
caso('o pedido do Claudinho anda, e a resposta volta no ramo dele', r.get('estado') == 'pronto' and 'Contei 12 telas' in r['resumo'] and g('show', 'origin/%s:feito.txt' % resposta.ramo(p)) == 'feito', r)
caso('o main não é tocado', 'feito.txt' not in g('ls-tree', '--name-only', 'origin/main'))
caso('a cabeça trabalha na pasta da vaga, sem chave nenhuma e sem poder mexer no status', E['pasta'] == os.path.join(SES, 'argus') and (E['pago'], E['reserva'], E['git']) == (False, False, '0'), {k: E[k] for k in ('pasta', 'pago', 'reserva', 'git')})
modelo = lambda E: E['args'][E['args'].index('--model') + 1]; caso('o motor é o do peso do trabalho: contar não gasta o mais caro', modelo(E) == 'haiku', modelo(E))
n = len(viu()); olha(); time.sleep(0.2); olha(); caso('o mesmo pedido não roda duas vezes', len(viu()) == n)
termina(do_claudinho('argus-0101-100100', 'implementa o botão', modelo='sonnet')); caso('o motor que quem pede escolheu é o que vale', modelo(viu()[-1]) == 'sonnet')

# AS TRAVAS
pode, nunca = (E['args'][E['args'].index(k) + 1] for k in ('--allowedTools', '--disallowedTools'))
caso('o Teste, pode; o oficial, a loja e o que apaga, nunca', all(x in pode for x in ('Bash(git push:*)', 'publicar-app.yml/dispatches', 'Edit')) and all(x in nunca for x in ('git push --force', 'git push -f', 'promover-app.yml', 'build-windows.yml', 'Bash(firebase:*)', 'Bash(gcloud:*)', 'Bash(curl:*)', 'Bash(rm -rf:*)')))
exatos = (travas.PUBLICA_REGRAS_TESTE, travas.PUBLICA_FUNCOES_TESTE, travas.APK_TESTE); resto = pode
for x in exatos: resto = resto.replace('Bash(%s)' % x, '')
fora = [x for x in ('promover-app', 'publicar-nuvem.yml/dispatches', 'build-apk.yml', 'firebase', 'gcloud', 'Bash(rm', 'Bash(find', 'onde]=loja', 'o_que]=tudo') if x in resto]; caso('a nuvem e o APK do Teste, só pelo comando exato: nada deles com curinga', not fora and all('Bash(%s)' % x in pode for x in exatos) and all('inputs[onde]=teste' in x for x in exatos[:2]), fora)

# A CAIXA: o pedido torto é recusado
tortos = [({'id': 'x-1'}, 'id'), ({'papel': 'ROOT'}, 'papel'), ({'papel': 'OLHO3'}, 'papel'), ({'commit': 'main; rm -rf /'}, 'commit'), ({'modelo': 'gpt'}, 'modelo'), ({'tarefa': ' '}, 'tarefa'), ({'tarefa': 'x' * 8001}, 'tarefa')]; passou = []
for torto, o_que in tortos:
    try: pedido.valida(dict(p, **torto)); passou.append(o_que)
    except ValueError as e: o_que in str(e) or passou.append(str(e))
caso('o pedido torto é recusado, com o motivo; e nenhum vai direto a um olho', not passou, passou)
os.makedirs(pedido.CAIXA, exist_ok=True); json.dump({'id': 'torto-0101-1', 'papel': 'ROOT', 'tarefa': 't', 'commit': BASE}, open(os.path.join(pedido.CAIXA, 'torto-0101-1.json'), 'w')); DISSE.clear(); olha(); olha(); caso('o da conversa sai da caixa, e isso é dito uma vez só', len([x for x in DISSE if 'torto-0101-1' in x]) == 1 and not pedido.da_caixa_do_pc(), DISSE)

# MANDOU PARAR · 1 HORA SEM NOTÍCIA · RELIGOU
p = do_claudinho('argus-0101-100200', 'implementa a faixa «DEMORA»'); comeca(p); caso('enquanto ela trabalha, o balão diz o passo', registro.passo(p['id'], 'ARGUS') == 'lendo mapa.md…', registro.passo(p['id'], 'ARGUS'))
envia(os.path.join(pedido.PASTA, p['id'] + '.json'), json.dumps(dict(p, para=True))); olha(); r = resposta.le(RAIZ, p); caso('o Claudinho mandou parar: para na hora, e a resposta diz isso', r['estado'] == 'parado' and not vagas.RODANDO, r)
p = do_claudinho('argus-0101-100300', 'fotografa «DEMORA»'); v = comeca(p); v.ultima -= cabeca.TEMPO_MAX + 1; olha(); r = resposta.le(RAIZ, p); caso('uma hora sem notícia: para, e diz por quê', r['estado'] == 'parado' and 'sem notícia' in r['motivo'], r)
p = do_claudinho('argus-0101-100400', 'fotografa «DEMORA»'); v = comeca(p); vagas.RODANDO.clear(); v.proc.kill(); v.proc.wait(); r = termina(p); caso('o PC religou no meio: volta o motivo, nunca o silêncio, e não roda de novo', r.get('estado') == 'erro' and 'religou' in r['motivo'], r)
guardado = quem_paga.claude_bin; quem_paga.claude_bin = escada.claude_bin = lambda: None; p = do_claudinho('argus-0101-100500', 'pesquisa'); cabeca.olha(RAIZ, None, SES, DISSE.append); r = resposta.le(RAIZ, p); quem_paga.claude_bin = escada.claude_bin = guardado; caso('sem o Claude Code nesta máquina: ela diz o que falta', r['estado'] == 'erro' and 'não está instalado' in r['motivo'], r)

# PRIMEIRO O PLANO, E OS CRÉDITOS SÓ SE ELE FALHAR
r = termina(do_claudinho('argus-0101-110000', 'conta os botões')); retrato = json.load(open(quem_paga.RETRATO)); caso('começa pelo login do plano, e guarda o que o Claude Code disse da semana', r['conta'] == 'plano' and not viu()[-1]['pago'] and (retrato['semana'], retrato['cinco_horas']) == (0.87, 0.45) and not escada.plano_cheio(), (r, retrato))
p = do_claudinho('argus-0101-110100', 'conta as regras «LIMITE»'); r = termina(p); E = viu()[-1]; caso('o plano bateu no limite no meio: o mesmo trabalho segue pelos créditos, na mesma pasta, sabendo que é continuação', r['estado'] == 'pronto' and r['conta'] != 'plano' and r['do_plano']['limite'] and E['pago'] and 'CONTINUAÇÃO' in E['texto'] and os.path.exists(os.path.join(SES, 'argus', 'meio.txt')), r)
caso('enquanto ele está cheio, o próximo já começa pelos créditos', escada.plano_cheio() and termina(do_claudinho('argus-0101-110200', 'conta as telas'))['conta'] != 'plano')
os.remove(quem_paga.RETRATO); cotas.sem_credito('mes'); r = termina(do_claudinho('argus-0101-110300', 'pesquisa «LIMITE»')); caso('o plano no limite, e os créditos do mês acabados: espera o plano voltar, e diz; não gasta o que não há', r['estado'] == 'adiado' and 'acabaram o plano' in r['motivo'] and not viu()[-1]['pago'] and list(vagas.ADIADOS) == ['argus-0101-110300'], r); cabeca.para_tudo(); caso('mandou parar: o que estava adiado também sai', not vagas.ADIADOS); cotas.usar(livro_das_cotas.LivroNaMemoria()); cotas.poe_plano('max', 12, 10); os.remove(quem_paga.RETRATO)
r = termina(do_claudinho('argus-0101-110400', 'confere o mapa «REJEITA»')); caso('o limite dito só pelo aviso do Claude Code, sem frase nenhuma, também vale; e fica até a hora que ele disse', r['conta'] != 'plano' and r['do_plano']['limite'] and 4000 < json.load(open(quem_paga.RETRATO))['cheio_ate'] - time.time() < 5100, r); os.remove(quem_paga.RETRATO)
r = termina(do_claudinho('argus-0101-110500', 'fotografa «QUEBRA»')); caso('o plano caiu por outro motivo: segue uma vez pelos créditos, e o plano não fica marcado como cheio', r['estado'] == 'pronto' and r['conta'] != 'plano' and not escada.plano_cheio(), r)

# ◇ UM OLHO FEZ UMA PARTE? ela é conferida
for com, certo, diz in (('', 'erro', 'não conferiu'), ('passou', 'pronto', ''), ('reprovou', 'erro', 'a tela saiu torta')): r = termina(do_claudinho('argus-0101-1200%02d' % len(com), 'mede a tela «OLHO %s»' % com)); caso('um olho fez a parte, e a conferência %s: %s' % ({'': 'não veio', 'passou': 'passou', 'reprovou': 'não passou'}[com], certo), r.get('estado') == certo and diz in str(r.get('motivo')), r)
p = do_claudinho('argus-0101-120100', 'mede tudo «OLHO trabalha»'); ate_que(registro.olhos_agora)
caso('as câmeras do app mostram só o olho que trabalha agora, na cadeira que ele ganhou', registro.olhos_agora() == {'OLHO3': {'faz': 'mede a tela'}}, registro.olhos_agora()); cabeca.para(p['id']); caso('e ele se levanta quando acaba', not registro.olhos_agora())

# DA CONVERSA: cada um tem a sua vaga, e ninguém espera ninguém
obra = da_fala('ARGUS', 'conserta as câmeras «DEMORA»', trabalho=True); comeca(obra); s = da_fala('STELLA', 'uma pergunta', trabalho=False); r = termina(s); E = viu()[-1]
caso('a Stella responde na hora, na vaga dela, com o Argus trabalhando', r.get('estado') == 'pronto' and r['lugar'] == 'stella' and E['pasta'].endswith('stella') and onde(obra) == 'argus', r)
caso('e sabe o que ele está fazendo, e que dela só se quer a conversa', 'conserta as câmeras' in E['texto'] and 'SÓ CONVERSA OU PERGUNTA' in E['texto'])
g('fetch', '-q', 'origin'); caso('o que se diz na conversa fica neste PC: nada dela vai ao GitHub', s['id'] not in g('branch', '-r') and s['id'] in g('branch') and not [x for x in g('log', '--all', '--name-only', '--format=').split() if s['id'] in x] and os.path.exists(resposta._da_conversa(s['id'])), g('branch', '-r'))
r = termina(da_fala('ARGUS', 'outra pergunta', trabalho=False)); caso('o próprio Argus responde enquanto trabalha, noutra vaga', r.get('estado') == 'pronto' and r['lugar'] == 'argus-2', r)
outra = da_fala('ARGUS', 'a proposta das telas «DEMORA»', trabalho=True); comeca(outra); caso('outro trabalho anda ao mesmo tempo, sem atropelar o primeiro', (onde(obra), onde(outra)) == ('argus', 'argus-2'), (onde(obra), onde(outra)))
muda = da_fala('ARGUS', 'usa o azul «MUDA %s»' % obra['id'], trabalho=True); ate_que(lambda: vagas.do_pedido(muda['id']) is vagas.RODANDO.get(obra['id']) and any('CHEGOU AGORA' in x['texto'] for x in viu()))
caso('o que muda o trabalho de outro passa, na hora, à conversa de quem o faz', vagas.do_pedido(muda['id']) is vagas.RODANDO[obra['id']] and any('CHEGOU AGORA' in x['texto'] and 'usa o azul' in x['texto'] and x['pasta'].endswith('argus') for x in viu()), onde(muda))
e = da_fala('ELIA', 'conversa comigo «DEMORA»'); comeca(e); termina(da_fala('STELLA', 'mais uma', trabalho=False)); caso('o que ele diz à Elia não se conta a mais ninguém', onde(e) == 'elia' and 'conversa comigo' not in viu()[-1]['texto'] and 'a conversa com o senhor' in viu()[-1]['texto'])
quer = [dict({k: v for k, v in obra.items() if k != 'lugar'}, id='argus-0101-9%05d' % n, trabalho=n > 0) for n in range(8)]; vagas_ = [P[0]['lugar'] for v, P in vagas.reparte(quer[1:])]; caso('a última vaga é só para ele responder: trabalho nenhum a ocupa', 'argus-%d' % vagas.QUANTAS not in vagas_ and vagas.reparte([quer[0]])[0][1][0]['lugar'] != 'argus', vagas_)
parou, segue = cabeca.para_tudo(['argus']); caso('“Argus, para”: para o que é dele, e diz o que era; os outros seguem', {x[0] for x in parou} == {'argus'} and len(parou) == 3 and [x[0] for x in segue] == ['elia'] and onde(e) == 'elia', (parou, segue)); cabeca.para_tudo(); caso('“parem”: todos param', not vagas.RODANDO)

# A MESMA CONVERSA, DE VEZ EM VEZ
sid = json.load(open(os.path.join(SES, 'stella-sessao.json')))['id']; termina(da_fala('STELLA', 'e agora?', trabalho=False)); caso('a conversa de antes não está nesta máquina: nasce outra', '--resume' not in viu()[-1]['args'])
sid = json.load(open(os.path.join(SES, 'stella-sessao.json')))['id']; d = os.path.expanduser('~/.claude/projects/p'); os.makedirs(d, exist_ok=True); open(os.path.join(d, sid + '.jsonl'), 'w').write('{}\n'); termina(da_fala('STELLA', 'e agora?', trabalho=False)); A = viu()[-1]['args']; caso('está, e a bateria não mandou recarregar: segue nela', A[A.index('--resume') + 1] == sid if '--resume' in A else False, A[:8])
bateria.da_cabeca = lambda arq: {'motivo': 'parada há 2 h'}; open(os.path.join(d, json.load(open(os.path.join(SES, 'stella-sessao.json')))['id'] + '.jsonl'), 'w').write('{}\n'); termina(da_fala('STELLA', 'e agora?', trabalho=False)); caso('a bateria mandou recarregar: nasce outra, leve', '--resume' not in viu()[-1]['args'])

# O QUE É PARA O SENHOR
diz = lambda fala, **k: resposta.como_acabou(dict({'estado': 'pronto', 'resumo': 'PARA O DONO: %s — TÉCNICO: git' % fala}, **k))
caso('o técnico fica no registro; e “senhor” uma vez por fala', [diz('Montei uma proposta, senhor. É uma estrela.'), diz('Estou aqui. Pode falar.')] == ['Montei uma proposta, senhor. É uma estrela.', 'Senhor, estou aqui. Pode falar.'] and resposta.ao_dono('A senhorita chegou.') == 'Senhor, a senhorita chegou.', diz('Estou aqui. Pode falar.'))
caso('não terminou: diz por quê; mandado parar, só diz que parou', (diz('', estado='erro', motivo='o PC caiu'), diz('', estado='parado', motivo='')) == ('Senhor, não consegui terminar: o PC caiu', 'Parei, senhor.'))
lista = registro.respostas(json.dumps({'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'PEDIDO argus-1: PARA O DONO: Dois:\n- um\n- dois\n**PEDIDO argus-2:** PARA O DONO: Nada.'}]}})); caso('cada pedido tem a resposta dele, inteira, com a lista que vem embaixo', lista == {'argus-1': {'resumo': 'PARA O DONO: Dois:\n- um\n- dois'}, 'argus-2': {'resumo': 'PARA O DONO: Nada.'}}, lista)
open(os.path.join(SES, 'stella', 'x.txt'), 'w').write('x'); caso('o arquivo que ela fez é achado na vaga dela, e nada de fora', (resposta.no_lugar(s['id'], 'x.txt') or '').endswith('stella/x.txt') and resposta.no_lugar(s['id'], '../stella-sessao.json') is None)
casa.fuso('America/Asuncion'); T = {q: pedido.da_conversa({'sessao': q, **k}, 'abre a loja', ' Ele mandou uma FOTO junto.') for q, k in (('ARGUS', {'ferramenta': 'confere_app'}), ('STELLA', {}), ('ELIA', {}))}
caso('o pedido que sobe leva a fala, o que veio junto, a hora dele, e a ferramenta que quem respondeu escolheu', all('abre a loja' in t and 'FOTO' in t and 'Agora, para ele' in t for t in T.values()) and 'ORDEM DE FAZER' in T['ARGUS'] and '"confere_app"' in T['ARGUS'] and 'ORDEM' not in T['STELLA'] + T['ELIA'] and 'America/Asuncion' in T['STELLA'], T); fim()
