import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# PROVA · AS DUAS CONTAS ANTHROPIC (dono 08/12): o plano (conta pessoal) = ANTHROPIC_API_KEY; a reserva (conta da loja) =
# ANTHROPIC_RESERVA_API_KEY. A chave segue o bolso; sem saldo numa conta fecha só ela. Nada sai para a rede (o _post é trocado).
import os, json, io, urllib.error
sys.path.insert(0, casa.cerebro()); import escada, cotas
OK = []
def caso(n, c, info=''): OK.append(c); print(('ok   ' if c else 'FALHA ') + n + ('' if c else '  ' + str(info)))
FECHADOS = []; cotas.fecha = lambda k, agora=None: FECHADOS.append(k); cotas.abre = lambda k, agora=None: None
VISTO = []
def post(url, corpo, cab, tempo=90, resp=None):
    VISTO.append(cab.get('x-api-key'))
    if cab.get('x-api-key') == 'k-plano-vazio': raise urllib.error.HTTPError(url, 400, 'x', {}, io.BytesIO(b'Your credit balance is too low'))
    return {'content': [{'text': '{"a":1}'}], 'usage': {'input_tokens': 1, 'output_tokens': 1}}
escada._post = post
os.environ['ANTHROPIC_API_KEY'] = 'k-plano'; os.environ['ANTHROPIC_RESERVA_API_KEY'] = 'k-reserva'
H = next(d for d in escada.PADRAO['degraus'] if d['nome'] == 'Haiku'); G = next(d for d in escada.PADRAO['degraus'] if d['nome'] == 'Groq')
caso('o dia a dia (bolso mes) usa a chave do PLANO', escada.chave_do_bolso(H, 'mes') == 'ANTHROPIC_API_KEY')
caso('a emergência (bolso reserva) usa a chave da RESERVA', escada.chave_do_bolso(H, 'reserva') == 'ANTHROPIC_RESERVA_API_KEY')
caso('o Groq não muda de chave', escada.chave_do_bolso(G, 'reserva') == 'GROQ_API_KEY')
escada._pergunta_degrau(H, 'x', [], b='mes'); escada._pergunta_degrau(H, 'x', [], b='reserva')
caso('na chamada: plano → k-plano, reserva → k-reserva', VISTO == ['k-plano', 'k-reserva'], VISTO)
os.environ['ANTHROPIC_API_KEY'] = 'k-plano-vazio'
try: escada._pergunta_degrau(H, 'x', [], b='mes'); caso('sem saldo no plano vira Pula', False)
except escada.Pula as e: caso('sem saldo no plano fecha SÓ o plano (a reserva segue para emergência)', FECHADOS == ['claude_mes_usd'], FECHADOS)
del os.environ['ANTHROPIC_RESERVA_API_KEY']
try: escada._pergunta_degrau(H, 'x', [], b='reserva'); caso('sem a chave da reserva = pula', False)
except escada.Pula as e: caso('sem a chave da reserva neste computador = o degrau pula (não usa a do plano)', 'ANTHROPIC_RESERVA_API_KEY' in str(e), e)
caso('as duas datas de vencimento estão no Titan', escada.PADRAO['vence'] == {'ANTHROPIC_API_KEY': '2027-12-15', 'ANTHROPIC_RESERVA_API_KEY': '2027-12-03'})
print('\nNOTA: %d de %d' % (sum(OK), len(OK))); sys.exit(0 if all(OK) else 1)
