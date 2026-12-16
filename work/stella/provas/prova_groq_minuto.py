# PROVA: o limite do MINUTO do Groq não fecha o DIA (OFICINA 06/12 23:10: uma recusa de 1 minuto deixou o Argus o dia inteiro só com o PC)
import io, os, sys, urllib.error
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'cerebro')]
import escada as E
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
MIN = 'Rate limit reached for model `openai/gpt-oss-120b` on tokens per minute (TPM): Limit 8000, Used 7000. Please try again in 2.5s.'
DIA = 'Rate limit reached for model `openai/gpt-oss-120b` on tokens per day (TPD): Limit 200000, Used 199000. Please try again in 7m12s.'
v(not E.por_dia(MIN) and E.por_dia(DIA), 'sabe a diferença: minuto (TPM) × dia (TPD)')
v(E.espera_429({'retry-after': '3'}, MIN) == 3, 'espera o que o Groq pede (retry-after)')
v(E.espera_429({}, MIN) == 3 and E.espera_429({}, DIA) == 432, 'sem cabeçalho, lê o "try again in" do corpo')
fechou, dormiu, chamadas = [], [], []
E.cotas.fecha = lambda c, *a: fechou.append(c); E.time.sleep = lambda s: dormiu.append(s)
def erro(corpo): return urllib.error.HTTPError('u', 429, 'x', {}, io.BytesIO(corpo.encode()))
def post_seq(*respostas):
    it = iter(respostas)
    def p(*a, **k):
        chamadas.append(1); r = next(it)
        if isinstance(r, Exception): raise r
        return r
    return p
d = {'nome': 'Groq', 'tipo': 'openai', 'modelo': 'm', 'url': 'u', 'chave': 'PROVA_GROQ'}; os.environ['PROVA_GROQ'] = 'k'
E._post = post_seq(erro(MIN), {'choices': [{'message': {'content': '{"texto":"oi"}'}}]})
try: txt, _ = E._pergunta_degrau(d, 'oi', [], None); r1 = txt
except Exception as e: r1 = 'Pula: %s' % e
v(r1 == '{"texto":"oi"}' and dormiu == [3] and not fechou, 'limite do minuto: espera 3 s, tenta de novo e responde (o dia continua aberto)')
E._post = post_seq(erro(MIN), erro(MIN)); dormiu.clear()
try: E._pergunta_degrau(d, 'oi', [], None); r2 = 'respondeu'
except E.Pula as e: r2 = str(e)
v('pausa' in r2 and not fechou, 'minuto de novo: pula para o próximo degrau, mas NÃO fecha o dia')
E._post = post_seq(erro(DIA))
try: E._pergunta_degrau(d, 'oi', [], None); r3 = 'respondeu'
except E.Pula as e: r3 = str(e)
v('acabou hoje' in r3 and fechou == ['groq'], 'limite do DIA: aí sim fecha até amanhã')
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
