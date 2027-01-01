"""O QUE CADA RECUSA QUER DIZER, e de que conta sai cada pergunta (custo.creditos · custo.reserva · custo.cem · motores.groq). O minuto do Groq não fecha o dia; sem saldo na conta do mês, fecha só ela; e a
reserva não paga nada. Nada sai para a internet: quem recusa é de mentira."""
from de_mentira import caso, fim
import io, json, os, urllib.error
import cotas
from escada import motores, pergunta as porta, quem_paga

MINUTO = 'Rate limit reached for model `openai/gpt-oss-120b` on tokens per minute (TPM): Limit 8000, Used 7000. Please try again in 2.5s.'
DIA = 'Rate limit reached for model `openai/gpt-oss-120b` on tokens per day (TPD): Limit 200000, Used 199000. Please try again in 7m12s.'
GROQ, HAIKU = (next(d for d in motores.PADRAO['degraus'] if d['nome'] == n) for n in ('Groq', 'Haiku'))
os.environ.update(GROQ_API_KEY='k-groq', ANTHROPIC_API_KEY='k-plano', ANTHROPIC_RESERVA_API_KEY='k-reserva')
FECHOU, DORMIU, CHAVES, FILA = [], [], [], []
cotas.fecha = lambda cota, *a: FECHOU.append(cota); cotas.regua = lambda *a: None; porta.time.sleep = DORMIU.append


def manda(url, corpo, cabecalho, tempo):
    CHAVES.append(cabecalho.get('x-api-key') or cabecalho['authorization'][7:]); r = FILA.pop(0)
    if isinstance(r, tuple): raise urllib.error.HTTPError(url, r[0], 'x', {}, io.BytesIO(r[1].encode()))
    return r, {}


porta._manda = manda
DO_GROQ = {'choices': [{'message': {'content': '{"texto":"oi"}'}}]}; DO_CLAUDE = {'content': [{'text': '{"a":1}'}], 'usage': {'input_tokens': 1, 'output_tokens': 1}}


def pergunta(d, *fila, bolso=None):
    """→ o que o motor escreveu, ou por que ficou de fora"""
    FILA[:] = fila; FECHOU.clear(); DORMIU.clear(); CHAVES.clear()
    try: return porta.pergunta(d, 'oi', bolso=bolso)[0]
    except motores.Pula as e: return 'PULA: %s' % e


# O GROQ: o minuto, e o dia
caso('sabe se o limite é o do minuto ou o do dia', not porta._por_dia(MINUTO) and porta._por_dia(DIA))
caso('quanto esperar: o que ele pede, ou o que está escrito na recusa', (porta._quanto_espera({'retry-after': '3'}, MINUTO), porta._quanto_espera({}, MINUTO), porta._quanto_espera({}, DIA)) == (3, 3, 432))
r = pergunta(GROQ, (429, MINUTO), DO_GROQ); caso('o minuto: espera três segundos, pergunta de novo, e o dia continua aberto', (r, DORMIU, FECHOU) == ('{"texto":"oi"}', [3], []), (r, DORMIU, FECHOU))
r = pergunta(GROQ, (429, MINUTO), (429, MINUTO)); caso('o minuto outra vez: passa a vez ao seguinte, e não fecha o dia', 'pausa' in r and not FECHOU, (r, FECHOU))
r = pergunta(GROQ, (429, DIA)); caso('o dia: fecha até amanhã', 'acabou hoje' in r and FECHOU == ['groq'] and not DORMIU, (r, FECHOU))

# O CLAUDE: os créditos do mês são a conta dele; a reserva fica fechada
pergunta(HAIKU, DO_CLAUDE, bolso='mes'); caso('o Claude usa a chave da conta dele, e nunca a da reserva', CHAVES == ['k-plano'], CHAVES); pergunta(GROQ, DO_GROQ); caso('o Groq tem a dele', CHAVES == ['k-groq'], CHAVES)
r = pergunta(HAIKU, (400, 'Your credit balance is too low'), bolso='mes'); caso('sem saldo: fecha a conta do mês, e só ela', 'sem crédito' in r and FECHOU == ['claude_mes_usd'], (r, FECHOU))
cotas.pode = lambda cota, *a: cota != 'claude_mes_usd'; caso('sem os créditos do mês, a chave da reserva não serve: ele fica de fora', not quem_paga.creditos() and quem_paga.bolso() is None, (quem_paga.creditos(), quem_paga.bolso()))
r = pergunta(HAIKU, (529, 'Overloaded'), bolso='mes'); caso('qualquer outra recusa: passa a vez, diz qual foi, e não fecha nada', '529' in r and not FECHOU, (r, FECHOU))
fim()
