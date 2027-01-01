"""A ESCADA FALA COM CADA MOTOR PELA PORTA DELE (motores.groq · motores.claude · motores.avisa · custo.livro · custo.cem), de ponta a ponta: um Groq e um Claude de mentira atendem numa porta desta máquina, e
recebem o pedido como os de verdade. O que se manda, o que se paga, e o que acontece quando um recusa."""
from de_mentira import caso, fim
import base64, glob, http.server, json, os, re, threading
import casa, cotas, escada, explica, livro_das_cotas
from escada import motores

PEDIDOS, GROQ, CLAUDE, ACABOU = [], [None], [None], [False]


class Servidor(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        corpo = json.loads(self.rfile.read(int(self.headers['content-length']))); groq = self.path == '/chat/completions'; PEDIDOS.append((corpo['model'], corpo, self.headers))
        if not groq and ACABOU[0]: return self._responde(400, {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API.'}})
        if groq: self._responde(200, {'choices': [{'message': {'content': json.dumps(GROQ[0])}}]}, {'x-ratelimit-remaining-requests': '100', 'x-ratelimit-limit-requests': '1000'})
        else: self._responde(200, {'content': [{'type': 'text', 'text': json.dumps(CLAUDE[0])}], 'usage': {'input_tokens': 1_000_000, 'output_tokens': 100_000}})
    def _responde(self, codigo, corpo, mais={}):
        b = json.dumps(corpo).encode(); self.send_response(codigo); [self.send_header(k, v) for k, v in {'content-type': 'application/json', 'content-length': str(len(b)), **mais}.items()]; self.end_headers(); self.wfile.write(b)


porta = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Servidor); threading.Thread(target=porta.serve_forever, daemon=True).start()
C = motores.cfg()
for d in C['degraus']: d['url'] = 'http://127.0.0.1:%d' % porta.server_address[1]
os.makedirs(os.path.dirname(motores.TROCADO)); json.dump(C, open(motores.TROCADO, 'w'))
L = livro_das_cotas.LivroNaMemoria(); cotas.usar(L); cotas.poe_plano('max', 1, 20); os.environ['GROQ_API_KEY'] = 'k-groq'
JPG, PNG = b'\xff\xd8\xff\xe0' + b'0' * 64, b'\x89PNG\r\n\x1a\n' + b'0' * 64
SIM, NAO = {'veredito': 'defeito', 'certeza': 0.9}, {'veredito': 'nao_sei', 'certeza': 0.1}


def olha(groq, claude=NAO, fotos=(), **k): GROQ[0], CLAUDE[0] = groq, claude; PEDIDOS.clear(); return escada.pensa('o botão saiu do lugar?', fotos, aceita=lambda r: r['certeza'] >= 0.7, **k)
def quem(): return [m.replace('claude-', '').split('-')[0] if m.startswith('claude') else 'groq' for m, _, _ in PEDIDOS]


# O QUE SE MANDA
r = olha(SIM); modelo, corpo, cabecalho = PEDIDOS[0]
caso('sem foto, vai ao modelo de texto do Groq, com a chave dele, e a resposta vem num formulário', r['degrau'] == 'Groq' and modelo == 'openai/gpt-oss-120b' and cabecalho['authorization'] == 'Bearer k-groq' and corpo['response_format'] == {'type': 'json_object'}, (r, modelo))
caso('o pedido diz quem é: o Groq barra o nome padrão do Python', cabecalho['user-agent'] == 'LaFouch-Stella/1.0', cabecalho['user-agent'])
caso('e quanto sobra da cota dele é ele quem diz', L.le(cotas.periodo('groq')).get('groq') == 900, L.pag)
olha(SIM, fotos=[JPG, PNG]); modelo, corpo, _ = PEDIDOS[0]; fotos = [x['image_url']['url'] for x in corpo['messages'][0]['content'][1:]]
caso('com foto, vai ao que enxerga, e cada uma com o tipo dela', modelo == 'qwen/qwen3.8-27b' and [f.split(';')[0] for f in fotos] == ['data:image/jpeg', 'data:image/png'] and base64.b64decode(fotos[0].split(',')[1]) == JPG, (modelo, fotos))

# ATÉ ONDE SOBE
olha(NAO); caso('sem dizer até onde, só o de graça: nunca chama um pago', quem() == ['groq'], quem())
r = olha(NAO, SIM, ate=None); caso('sem a chave do Claude neste computador, os pagos ficam de fora, e ele diz por quê', quem() == ['groq'] and re.search('a chave .*neste computador', r['caminho'][1]), r['caminho'])
os.environ['ANTHROPIC_API_KEY'] = 'k-plano'; r = olha(NAO, SIM, ate=None); caso('com ela, sobe ao mais barato primeiro', r['degrau'] == 'Haiku' and quem() == ['groq', 'haiku'] and PEDIDOS[1][2]['x-api-key'] == 'k-plano', (r['caminho'], quem()))
r = olha(NAO, NAO, ate=None); caso('ninguém sabe: chega ao Opus, e nada se inventa', r['resposta'] is None and quem() == ['groq', 'haiku', 'sonnet', 'opus'], r['caminho'])

# O QUE SE PAGA
gasto = lambda: L.le(cotas.periodo('claude_mes_usd')).get('claude_mes_usd', 0); antes = gasto(); r = olha(NAO, SIM, ate=None)
caso('a conta vai ao livro, nos créditos do mês: um milhão de pedaços lidos e cem mil escritos no Haiku são 15 centavos', abs(gasto() - antes - 0.15) < 1e-6 and abs(r['gasto']['usd'] - 0.15) < 1e-6, gasto() - antes)
haiku = next(d for d in C['degraus'] if d['nome'] == 'Haiku'); caso('a memória rápida dele tem preço próprio', abs(motores.custo(haiku, (0, 0, 1_000_000, 1_000_000)) - (0.10 * 1.25 + 0.10 * 0.10)) < 1e-9)

# QUANDO ACABA
ACABOU[0] = True; os.environ['ANTHROPIC_RESERVA_API_KEY'] = 'k-reserva'; L.poe(cotas.periodo('claude_mes_usd'), 'claude_mes_usd', 0.15); r = olha(NAO, ate=None); um = quem(), ' '.join(r['caminho']); usou = {p[2]['x-api-key'] for p in PEDIDOS if p[2]['x-api-key']}; olha(NAO, ate=None)
caso('acabou o crédito: o primeiro pago diz, e dali em diante nenhum é chamado', um[0] == ['groq', 'haiku'] and quem() == ['groq'], (um[0], quem())); caso('ele diz que foi por falta de crédito, e a chave da reserva nunca é usada', 'sem crédito' in um[1] and usou == {'k-plano'}, (um, usou)); caso('e um aviso urgente vai à Central, um só', [(k, v['grave']) for k, v in L.pend.items() if k == 'cota-claude_mes_usd'] == [('cota-claude_mes_usd', True)], L.pend)
ACABOU[0] = False; cotas.usar(L := livro_das_cotas.LivroNaMemoria()); cotas.poe_plano('max', 1, 20); L.fora = True; olha(NAO, SIM, ate=None); caso('sem acesso ao livro, os pagos fecham, e o Groq segue', quem() == ['groq'], quem()); L.fora = False

# ELE EXPLICA UMA FOTO MARCADA, E NÃO DECIDE
import intelecto; VIU = []; intelecto.olha = lambda fotos, pergunta, materia, **k: VIU.append((pergunta, k)) or [{'resposta': 'defeito', 'certeza': 0.9, 'vejo': 'o botão saiu do lugar'}, {'resposta': 'não sei', 'certeza': 0.4, 'vejo': ''}][len(VIU) - 1]
PEDIDOS.clear(); r = explica.olha_foto(JPG, [('Salvar', 'posição', 0, 0, (1, 2, 3, 4), PNG, PNG, 393), ('borda', '1 px', 0, 0, (1, 2, 3, 4), PNG, PNG, 393)])
caso('ele olha cada diferença, com a de hoje e a aprovada, e responde número por número; ninguém de fora é chamado', not PEDIDOS and [v[0] for v in VIU] == ['Salvar: posição', 'borda: 1 px'] and [x['n'] for x in r['itens']] == [1, 2] and r['degrau'] == 'Intelecto', r)
caso('a frase diz o que parece, com que certeza, e quem olhou', explica.frase(r['itens'][0], r['degrau']) == '1: a Stella acha que parece DEFEITO (certeza 0,9 · Intelecto): o botão saiu do lugar', explica.frase(r['itens'][0], r['degrau']))
fala_com_o_selo = [os.path.basename(f) for f in [*glob.glob(casa.cerebro('escada', '*.py')), casa.central('reserva_da_fala.py'), explica.__file__] if re.search(r'\bimport selo\b|\bselo\.', open(f, encoding='utf-8').read())]
caso('e nenhum motor dá nem tira o selo: a escada não fala com ele', not fala_com_o_selo, fala_com_o_selo)
fim()
