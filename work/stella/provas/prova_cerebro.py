import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# PROVA DO CÉREBRO DA STELLA (a escada, Fase A6; na casa dela desde 05/12 14:33 — um cérebro só) e do Argus pedindo a ela. A escada sobe só quando precisa, pula degrau sem chave ou sem crédito,
# soma o gasto do Claude, avisa chave vencendo e crédito acabando — e nunca mexe no selo. Tudo com servidores DE MENTIRA aqui
# (nenhuma chamada de verdade: nada se gasta).
import os, sys, json, threading, http.server, socketserver, tempfile, datetime
CASA = tempfile.mkdtemp(prefix='argus_escada_'); os.environ['HOME'] = os.environ['USERPROFILE'] = CASA   # no Windows o '~' é o USERPROFILE: só o HOME deixava a prova gravar na escada de verdade (08/12)
sys.path[:0] = [casa.cerebro(), casa.robo('argus', 'motor')]
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
FOTO = {'pc': [], 'groq': []}; PERGUNTAS = []; AGENTES = []
MODO = {'pc': ('nao_sei', 0.2), 'groq': ('defeito', 0.9), 'claude': ('igual', 0.8), 'sem_credito': False}; CHAMADAS = []
class S(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        n = int(self.headers['content-length']); corpo = json.loads(self.rfile.read(n))
        PERGUNTAS.append(json.dumps(corpo, ensure_ascii=False))
        AGENTES.append(self.headers.get('user-agent', ''))
        if 'NÚMERO' in json.dumps(corpo, ensure_ascii=False):   # a pergunta da foto marcada: responde número por número
            q = 'pc' if self.path == '/api/generate' else 'groq'; itens = FOTO[q]
            txt = json.dumps({'itens': itens}); out = {'response': txt} if q == 'pc' else {'choices': [{'message': {'content': txt}}]}
            CHAMADAS.append(q + ':foto'); b = json.dumps(out).encode(); self.send_response(200); self.send_header('content-type', 'application/json'); self.end_headers(); self.wfile.write(b); return
        if self.path == '/api/generate': q = 'pc'; v, c = MODO['pc']; out = {'response': json.dumps({'veredito': v, 'certeza': c, 'motivo': 'pc'})}
        elif self.path == '/chat/completions': q = 'groq'; v, c = MODO['groq']; out = {'choices': [{'message': {'content': json.dumps({'veredito': v, 'certeza': c, 'motivo': 'groq'})}}]}
        else:
            q = 'claude:' + corpo['model']
            if MODO['sem_credito']:
                CHAMADAS.append(q); self.send_response(400); self.end_headers()
                self.wfile.write(b'{"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API."}}'); return
            v, c = MODO['claude']; out = {'content': [{'type': 'text', 'text': json.dumps({'veredito': v, 'certeza': c, 'motivo': 'claude'})}], 'usage': {'input_tokens': 1_000_000, 'output_tokens': 100_000}}
        CHAMADAS.append(q); b = json.dumps(out).encode(); self.send_response(200); self.send_header('content-type', 'application/json'); self.end_headers(); self.wfile.write(b)
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), S); U = 'http://127.0.0.1:%d' % srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
import escada, pede_stella, cotas
escada._saude_arq = lambda: os.path.join(CASA, 'saude.jsonl')   # a saúde dos degraus numa pasta de mentira
escada.SORTE = lambda: 0.99   # a auditoria por amostra fica de fora destas provas (ela tem a prova dela: prova_roteador)
CAD = cotas.CadernoMemoria(); cotas.usar(CAD)   # o caderno único das cotas (na nuvem de verdade; aqui em memória)
cotas.poe_plano('max', 1, 20)   # o plano do mês (08/12): o Max traz os créditos do mês; reserva com teto de US$ 20
c = escada.cfg()
for d in c['degraus']: d['url'] = U
c['vence'] = {'ANTHROPIC_API_KEY': (datetime.date.today() + datetime.timedelta(days=10)).isoformat()}
os.makedirs(os.path.dirname(escada.CFG_ARQ), exist_ok=True); json.dump(c, open(escada.CFG_ARQ, 'w'))
PNG = b'\x89PNG\r\n\x1a\n' + b'0' * 64   # as fotos (o conteúdo não importa para os servidores de mentira)
os.environ['GROQ_API_KEY'] = 'gsk_mentira'; os.environ.pop('ANTHROPIC_API_KEY', None)
MODO['pc'] = ('defeito', 0.9); CHAMADAS.clear(); r = pede_stella.olha('o botão saiu do lugar', PNG, PNG)
ok('o PC resolve sozinho quando tem certeza (não gasta nada)', r['degrau'] == 'PC' and CHAMADAS == ['pc'], str(r['caminho']))
MODO['pc'] = ('nao_sei', 0.3); CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG)
ok('PC não sabe → sobe para o Groq', r['degrau'] == 'Groq' and CHAMADAS == ['pc', 'groq'], str(r['caminho']))
MODO['groq'] = ('defeito', 0.5); CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate=None)
ok('sem a chave do Claude no computador: os degraus pagos são pulados', r['veredito'] == 'nao_sei' and CHAMADAS == ['pc', 'groq'] and 'sem a chave' in r['caminho'][2], ' | '.join(r['caminho']))
os.environ['ANTHROPIC_API_KEY'] = 'sk-ant-mentira'; CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate=None)
ok('com a chave: sobe para o Haiku (o mais barato primeiro)', r['degrau'] == 'Haiku' and CHAMADAS[-1] == 'claude:claude-haiku-5-5', ' | '.join(r['caminho']))
ok('o gasto do Claude é somado NO CADERNO ÚNICO, nos créditos do mês do plano (1 M entrada + 0,1 M saída no Haiku = US$ 0,15)', abs(CAD.le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0) - 0.15) < 1e-6, str(CAD.pag))
h = next(d for d in escada.cfg()['degraus'] if d['nome'] == 'Haiku')
ok('a memória rápida entra na conta (1 M escrita = 1,25 × entrada; 1 M leitura = 0,1 ×)', abs(escada.custo(h, (0, 0, 1_000_000, 1_000_000)) - (0.10 * 1.25 + 0.10 * 0.10)) < 1e-9, str(escada.custo(h, (0, 0, 1_000_000, 1_000_000))))
ok('nada de livro local no PC (um caderno só)', not os.path.exists(os.path.join(os.path.dirname(escada.CFG_ARQ), 'gasto.json')))
MODO['claude'] = ('nao_sei', 0.1); CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate=None)
ok('ninguém sabe: chega ao Opus e fica para o dono (nunca inventa)', r['veredito'] == 'nao_sei' and CHAMADAS[-1] == 'claude:claude-opus-5-5', ' | '.join(r['caminho']))
CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate='Groq')
ok('"até o Groq": não toca nos pagos', all(not x.startswith('claude') for x in CHAMADAS), str(CHAMADAS))
MODO['sem_credito'] = True; CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate=None)
ok('acabou o crédito: a escada segue sem os pagos e marca', 'sem crédito' in ' '.join(r['caminho']), ' | '.join(r['caminho']))
CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate=None)
ok('depois de acabar: nem tenta os pagos (até recarregar)', all(not x.startswith('claude') for x in CHAMADAS), str(CHAMADAS))
av = escada.avisos()
ok('aviso: a chave do Claude vence em 10 dias', any('vence em 10 dia' in a for a in av), str(av))
ok('acabou o crédito: vira PENDÊNCIA urgente na Central (uma só)', any(k.startswith('cota-claude_mes_usd-') and k.endswith('-100') and v['grave'] for k, v in CAD.pend.items()), str(CAD.pend))
cotas.recarregou()   # o dono recarregou e autorizou: o degrau abre de novo
fonte = open(casa.cerebro('escada.py')).read() + open(casa.robo('argus', 'motor', 'pede_stella.py')).read()
ok('a IA nunca dá nem tira o selo (a escada não fala com o selo)', 'import selo' not in fonte and 'selo.grava' not in fonte)
CAD.fora = True; MODO['sem_credito'] = False; MODO['claude'] = ('defeito', 0.9); CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG, ate=None)
ok('sem acesso ao caderno: os pagos FECHAM (na dúvida não gasta) e o Groq segue', all(not x.startswith('claude') for x in CHAMADAS) and 'groq' in CHAMADAS, str(CHAMADAS))
CAD.fora = False
MODO['pc'] = ('nao_sei', 0.2); MODO['groq'] = ('nao_sei', 0.2); MODO['sem_credito'] = False; CHAMADAS.clear(); r = pede_stella.olha('x', PNG, PNG)
ok('o padrão do Argus é só o grátis (regra 23): sem autorização, nunca chama os pagos', all(not x.startswith('claude') for x in CHAMADAS) and CHAMADAS == ['pc', 'groq'], str(CHAMADAS))
JPG = b'\xff\xd8\xff\xe0' + b'0' * 64
FOTO['pc'] = [{'n': 1, 'veredito': 'nao_sei', 'certeza': 0.3, 'motivo': 'pc'}, {'n': 2, 'veredito': 'igual', 'certeza': 0.9, 'motivo': 'pc'}]
FOTO['groq'] = [{'n': 1, 'veredito': 'defeito', 'certeza': 0.9, 'motivo': 'o botão saiu do lugar'}, {'n': 2, 'veredito': 'igual', 'certeza': 0.8, 'motivo': 'um pixel na borda'}]
CHAMADAS.clear(); r = pede_stella.olha_foto(JPG, ['1 · Salvar · posição', '2 · borda · 1 px'])
ok('foto marcada: o PC sem certeza num número → o Groq olha a foto inteira', r['degrau'] == 'Groq' and CHAMADAS == ['pc:foto', 'groq:foto'] and [x['n'] for x in r['itens']] == [1, 2], str(r))
ok('a frase diz o que ela acha, a certeza e quem olhou', pede_stella.frase(r['itens'][0], r['degrau']) == '1: a Stella acha que parece DEFEITO (certeza 0,9 · Groq): o botão saiu do lugar', pede_stella.frase(r['itens'][0], r['degrau']))
FOTO['groq'] = [{'n': 1, 'veredito': 'nao_sei', 'certeza': 0.4, 'motivo': 'não dá para ver'}]
CHAMADAS.clear(); r = pede_stella.olha_foto(JPG, ['1 · Salvar · posição'])
ok('ninguém teve certeza: fica a melhor tentativa, dita "sem certeza", e nunca sobe aos pagos', r['degrau'] == 'Groq, sem certeza' and all(not x.startswith('claude') for x in CHAMADAS), str(r))
ok('a foto JPG vai com o tipo certo (o Groq recusa JPG chamado de PNG)', escada._tipo(JPG) == 'image/jpeg' and escada._tipo(PNG) == 'image/png')
for setor in ('app', 'site'):
    P = open(casa.robo('argus', 'setor_%s' % setor, 'porta.py'), encoding='utf-8').read()
    ok('%s: a rodada pede à Stella cada foto marcada, como enfeite (fora do ar não derruba)' % setor, "RD.enfeite('a Stella olhando %s' % os.path.basename(f), pede_stella.olha_foto" in P
       and P.find('fotos.append((f, Dm))') < P.find('pede_stella.olha_foto'))
    ok('%s: a Stella só explica — a etapa dela é aviso e a do comparador não muda' % setor, "RD.etapa('a Stella olhou as diferenças (explica; não decide)', 'aviso', olhou)" in P and 'pede_stella' not in P[P.find("RD.etapa('comparador"):P.find("RD.etapa('comparador") + 200])
# C2 · o CADERNO DA STELLA (o livro dos vereditos, dono 14:59): o dono julga, a Stella recebe a lição na próxima olhada e o placar mede
import caderno; caderno.RAIZ = os.path.join(CASA, 'caderno_de_mentira')
FT = os.path.join(CASA, 'f.jpg'); open(FT, 'wb').write(JPG)
L1 = caderno.anota('argus', 'Caixa (escuro): borda do cartão 1 px mais clara', 'falsa', 'um pixel na borda ninguém vê; não é defeito',
                   stella={'veredito': 'defeito', 'certeza': 0.8, 'motivo': 'borda diferente', 'degrau': 'PC'}, foto=FT, assunto='comparador')
L2 = caderno.anota('argus', 'Ajustes: botão Salvar saiu do lugar', 'verdadeira', 'o botão fora do lugar o dono nota',
                   stella={'veredito': 'defeito', 'certeza': 0.9, 'motivo': 'fora do lugar', 'degrau': 'Groq'})
ok('C2 a lição fica no caderno da Stella, com a foto, o que ela disse e o veredito do dono', [x['id'] for x in caderno.licoes('argus')] == ['argus-0001', 'argus-0002']
   and os.path.exists(caderno.pasta(L1['foto'])) and caderno.licoes('argus')[0]['frase'].startswith('um pixel'))
try: caderno.anota('argus', 'x', 'talvez', 'y'); v = False
except ValueError: v = True
try: caderno.anota('mochi', 'x', 'falsa', 'y'); v2 = False
except ValueError: v2 = True
ok('C2 veredito só verdadeira/falsa/nao_sei e só os seis robôs', v and v2)
ex = caderno.exemplos('argus', 'Início (escuro): borda do botão 1 px mais clara')
ok('C2 acha a lição parecida (palavras em comum) e não a que não tem nada a ver', ex and ex[0]['id'] == 'argus-0001', str([x['id'] for x in ex]))
FOTO['pc'] = [{'n': 1, 'veredito': 'igual', 'certeza': 0.9, 'motivo': 'pc'}]; PERGUNTAS.clear()
r = pede_stella.olha_foto(JPG, ['1 · Início · borda 1 px mais clara'])
ok('C2 na próxima olhada a Stella recebe a lição do dono ANTES da pergunta', r['licoes'] == 1 and 'NÃO É DEFEITO: um pixel na borda' in PERGUNTAS[-1], PERGUNTAS[-1][:200])
pl = caderno.placar('argus')
ok('C2 o placar mede quantas vezes ela concordou com o dono', pl == {'julgadas': 2, 'concordou': 1, 'pct': 50, 'erros': ['argus-0001']}, str(pl))
ok('C2 a prova nunca escreve no caderno de verdade', caderno.pagina('argus').startswith(CASA) and not caderno.pagina('argus').startswith(casa.cerebro()))
# CONVERSAR com o Argus (dono 15:10): a Stella responde no jeito dele, com a ficha, a tela e a conversa; prazo curto por degrau
_srv_ant = S.do_POST
def _conv(self):
    n = int(self.headers['content-length']); corpo = json.loads(self.rfile.read(n)); PERGUNTAS.append(json.dumps(corpo, ensure_ascii=False))
    txt = json.dumps({'resposta': 'Boa tarde, senhor. Vejo a tela Ajustes.'}); q = 'pc' if self.path == '/api/generate' else 'groq'
    out = {'response': txt} if q == 'pc' else {'choices': [{'message': {'content': txt}}]}
    CHAMADAS.append(q + ':conversa'); b = json.dumps(out).encode(); self.send_response(200); self.send_header('content-type', 'application/json'); self.end_headers(); self.wfile.write(b)
S.do_POST = _conv; PERGUNTAS.clear(); CHAMADAS.clear()
r = pede_stella.conversa('Argus, o que você vê?', 'ajustes', ['Ajustes', 'Contas ligadas'], [{'de': 'dono', 'texto': 'Oi'}])
S.do_POST = _srv_ant
ok('conversa: A ESCADA NOVA (10/12) — a máquina escolhe o Groq e ele responde sozinho, sem gastar; o motor do PC não é chamado', r['texto'] == 'Boa tarde, senhor. Vejo a tela Ajustes.' and r['degrau'] == 'Groq' and CHAMADAS == ['groq:conversa'], str(r) + str(CHAMADAS))
ok('conversa: a pergunta leva a ficha do Argus, a tela, o que aparece nela e a mensagem', all(x in PERGUNTAS[-1] for x in ('Ficha de personalidade do Argus', 'ajustes', 'Contas ligadas', 'Argus, o que você vê?', 'dono: Oi')), PERGUNTAS[-1][:160])
ok('conversa: cada degrau tem prazo curto (o dono não espera minutos)', 0 < pede_stella.PRAZO_CONVERSA <= 30)
# os dois defeitos achados no PC de verdade (15:09–15:10): a Stella não disse nada em 8 tentativas
ok('o pedido leva o nome LaFouch-Stella (o Cloudflare do Groq barrava o nome do Python: 403 1010)', AGENTES and all(a == 'LaFouch-Stella/1.0' for a in AGENTES), str(set(AGENTES)))
# a conversa de verdade no PC (15:23): o PC demorou a carregar e o Groq de visão recusou a pergunta sem imagem no plano grátis
PERGUNTAS.clear(); _srv_ant2 = S.do_POST; S.do_POST = _conv; MODO_PC_LENTO = None
os.environ['GROQ_API_KEY'] = 'gsk_mentira'
cotas.poe_plano('sem', 1, 10)   # estes casos provam o canal do Groq e do PC SEM o Claude (o plano volta abaixo)
cotas.fecha('groq'); CHAMADAS.clear()   # a cota do Groq acabou e não há Claude: o PC NÃO é reserva da conversa (dono 10/12 21:08 "Tira o PC")
r1 = pede_stella.conversa('oi', 'ajustes', [], [])
cotas.abre('groq')
ok('sem a cota do Groq e sem o Claude, o motor do PC NÃO responde a conversa: ninguém é chamado e o robô não inventa', r1['degrau'] is None and r1['texto'] is None and CHAMADAS == [], str(r1) + str(CHAMADAS))
# o CANAL do PC (o Ollama) continua o mesmo para quem o chama (olhar imagem; a escada de sempre): provado direto no degrau
rp = escada.pensa('oi', (), ordem=('PC',), prazo=20)
S.do_POST = _srv_ant2
ok('o canal do PC responde quando é chamado direto', rp['degrau'] == 'PC', str(rp))
ok('o Ollama recebe contexto de 8 mil (o padrão de 4096 não cabia a foto) e um teto do que escreve (sem teto passava dos 3 min)', any('"num_ctx": 8192' in p and '"num_predict": 500' in p for p in PERGUNTAS if '"model": "qwen3-vl:8b"' in p))
ok('o canal do PC: a pergunta de texto vai montada com o pensamento JÁ FECHADO (o molde do modelo do PC é cru: o think falso não valia e a resposta vinha vazia) — e mantém o modelo na placa',
   any(json.loads(p).get('prompt', '').endswith('</think>' + chr(10) * 2) and json.loads(p).get('keep_alive') == '30m' for p in PERGUNTAS), PERGUNTAS[-1][:120])
ok('conversa sem foto vai crua (o Ollama não monta nada por cima: para no fim do JSON)', any(json.loads(p).get('raw') is True and not json.loads(p).get('images') for p in PERGUNTAS))
ok('conversa_qwen: a mensagem do dono vai inteira, entre o começo do usuário e o assistente com o pensamento vazio',
   escada.conversa_qwen('oi') == '<|im_start|>user' + chr(10) + 'oi<|im_end|>' + chr(10) + '<|im_start|>assistant' + chr(10) + '<think>' + chr(10) * 2 + '</think>' + chr(10) * 2)
PERGUNTAS.clear(); S.do_POST = _conv
r2 = pede_stella.conversa('oi', 'ajustes', [], [])
S.do_POST = _srv_ant2
ok('conversa: no Groq vai o modelo de texto (gpt-oss), nunca o de visão — e nada vai ao modelo do PC', r2['degrau'] == 'Groq' and any('"model": "openai/gpt-oss-120b"' in p for p in PERGUNTAS) and not any('qwen3.8' in p or 'qwen3-vl' in p for p in PERGUNTAS), str(r2))
# OS DEGRAUS POR PERGUNTA (08/12): o grátis responde; sem certeza, sobe para os pagos do plano; sem créditos, fala o melhor que tem
def _conv_duvida(self):
    n = int(self.headers['content-length']); corpo = json.loads(self.rfile.read(n)); PERGUNTAS.append(json.dumps(corpo, ensure_ascii=False))
    if self.path == '/v1/messages':
        q = 'claude:' + corpo['model']; out = {'content': [{'type': 'text', 'text': json.dumps({'resposta': 'Etapa 67 de 274, senhor.', 'certeza': 0.95})}], 'usage': {'input_tokens': 1000, 'output_tokens': 50}}
    else:
        q = 'pc' if self.path == '/api/generate' else 'groq'; txt = json.dumps({'resposta': 'Acho que falta pouco.', 'certeza': 0.3})
        out = {'response': txt} if q == 'pc' else {'choices': [{'message': {'content': txt}}]}
    CHAMADAS.append(q); b = json.dumps(out).encode(); self.send_response(200); self.send_header('content-type', 'application/json'); self.end_headers(); self.wfile.write(b)
escada._SAUDE.clear(); S.do_POST = _conv_duvida; cotas.recarregou(); cotas.poe_plano('max', 1, 10); CHAMADAS.clear(); PERGUNTAS.clear()
r3 = pede_stella.conversa('falta muito?', 'ajustes', [], [])
ok('a escada nova: o Groq escolhido sem certeza (0,3) → sobe UM degrau: o Haiku, pago pelos créditos do mês, recebe os fatos + o rascunho e decide (o PC não entra)', r3['degrau'] == 'Haiku' and r3['texto'] == 'Etapa 67 de 274, senhor.' and CHAMADAS == ['groq', 'claude:claude-haiku-5-5'] and 'RASCUNHOS DOS COLEGAS' in PERGUNTAS[-1], str(r3) + str(CHAMADAS))
ok('a pergunta leva o ANDAMENTO anotado (o que cada sessão está fazendo) e pede a certeza', 'O ANDAMENTO do trabalho' in PERGUNTAS[0] and 'ESBOCO' in PERGUNTAS[0] and 'SEMPRE com' in PERGUNTAS[0], PERGUNTAS[0][:200])
cotas.poe_plano('sem', 1, 10); CHAMADAS.clear()
r4 = pede_stella.conversa('falta muito?', 'ajustes', [], [])
ok('sem plano: os pagos ficam de fora e o robô NÃO fica mudo — fala a resposta do Groq, sem chamar o PC', r4['texto'] == 'Acho que falta pouco.' and CHAMADAS == ['groq'], str(r4) + str(CHAMADAS))
ok('a reserva nunca é tocada na conversa', not any(k.endswith('-tocada') for k in CAD.pend), str(list(CAD.pend)))
S.do_POST = _srv_ant2; cotas.poe_plano('max', 1, 10)
GER = []
class SG(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        n = int(self.headers['content-length']); GER.append((self.path, json.loads(self.rfile.read(n)))); b = b'{}'
        self.send_response(200); self.send_header('content-type', 'application/json'); self.end_headers(); self.wfile.write(b)
sg = socketserver.ThreadingTCPServer(('127.0.0.1', 0), SG); threading.Thread(target=sg.serve_forever, daemon=True).start()
c['degraus'][0]['url'] = 'http://127.0.0.1:%d' % sg.server_address[1]; json.dump(c, open(escada.CFG_ARQ, 'w'))
ok('o vigia aquece o modelo do PC ao entrar (a 1ª resposta não espera a carga)', escada.aquece_pc() and GER[0][0] == '/api/generate' and GER[0][1].get('keep_alive') == '30m', str(GER))
sg.shutdown(); c['degraus'][0]['url'] = U; json.dump(c, open(escada.CFG_ARQ, 'w'))
ok('um cérebro só: a escada mora na casa da Stella, e não no Argus', os.path.isfile(casa.cerebro('escada.py')) and not os.path.exists(casa.robo('argus', 'motor', 'escada.py')))
srv.shutdown()
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
