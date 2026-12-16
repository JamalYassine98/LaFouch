# PROVA · A CONVERSA SEM O MODELO DE PENSAR DO PC, COM E SEM O CLAUDE (reescrita em 11/12 — dono: "em vez de economizar o esforço, ele
# aumenta, e ainda por cima é 'burro', realmente não compensa manter, pode remover"; 10/12, fala 670: "Tira o Pc"). Antes (08/12) esta
# prova conferia o par Groq+PC e a regra "caiu um dos dois → o que sobrou + o Claude". Agora: o Groq responde sozinho; com certeza = vale
# (o dono confirmou em 10/12 21:18 e em 11/12); sem certeza ou fora = o Claude; sem o Claude, fala a resposta do Groq; o PC NUNCA é
# chamado — nem como voto, nem como reserva. O PC de mentira responde com certeza 0,95 de propósito. Tudo de mentira.
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, tempfile, json
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas, escada, guarda
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); import casa; sys.path.insert(0, casa.escola()); import placar; placar.ARQ = os.path.join(tempfile.mkdtemp(), 'placar.jsonl'); guarda._VISTO.clear()
_T = tempfile.mkdtemp(); escada.saude_arq = lambda: os.path.join(_T, 'saude.jsonl')
C = cotas.CadernoMemoria(); cotas.usar(C)            # SEM plano: os degraus do Claude ficam fechados
escada.SORTE = lambda: 0.99                          # fora da amostra (ela tem a prova dela: prova_roteador)
GROQ = {'resposta': 'A tela de Câmbio não existe aqui, senhor.', 'certeza': 0.6}
BOA = {'resposta': 'Bom dia, senhor.', 'certeza': 0.9}
PC = {'resposta': 'Abrindo Câmbio, senhor.', 'certeza': 0.95}
CLAUDE = {'resposta': 'claude decidiu', 'certeza': 0.9}
CH = []; DIZ = {'Groq': GROQ}
def falso(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome'])
    if d['tipo'] == 'ollama': return json.dumps(PC), None
    if d['tipo'] == 'openai':
        if DIZ['Groq'] is None: raise escada.Pula('o Groq pediu 12 s de pausa (limite por minuto)')
        return json.dumps(DIZ['Groq']), None
    return json.dumps(CLAUDE), (10, 10)
escada._pergunta_degrau = falso
os.environ['GROQ_API_KEY'] = 'mentira'; os.environ['ANTHROPIC_API_KEY'] = 'mentira'
serve = lambda j: float(j.get('certeza', 1)) >= 0.7
def roda(groq, **k):
    DIZ['Groq'] = groq; CH.clear(); escada.SAUDE.clear(); return escada.soma('x', aceita=serve, **k)
caso('o modelo do PC não está entre os que pensam a conversa', escada.PENSAR == ('Groq',) and all('OFICINA' not in m for m in escada.USO.values()), escada.USO)
# 1 · sem o plano (o Claude fechado)
r = roda(BOA)
caso('"bom dia", sem plano: UMA chamada (o Groq), nenhuma ao PC, nenhuma ao Claude', CH == ['Groq'] and r['degrau'] == 'Groq' and r['resposta'] == BOA, (CH, r))
r = roda(GROQ)
caso('o Groq sem certeza e o Claude fechado: nenhuma resposta "decidida"', r['resposta'] is None, r)
caso('…fala a resposta do Groq (o robô não fica mudo), e não a do PC com certeza 0,95', r['ultima'] == (GROQ, 'Groq') and 'OFICINA' not in CH, (r.get('ultima'), CH))
caso('o Claude nem foi chamado (sem plano)', not any(n in CH for n in ('Haiku', 'Sonnet', 'Opus')), CH)
r = roda(None)
caso('o Groq fora e o Claude fechado: ninguém responde — o PC NÃO vira reserva', r['resposta'] is None and not r.get('ultima') and 'OFICINA' not in CH, (r, CH))
# 2 · com o plano do mês
cotas.poe_plano('max', 1, 10)
r = roda(BOA)
caso('o Groq com certeza, com o Claude disponível: VALE sozinho — o Claude não é pago para conferir cada conversa', CH == ['Groq'] and r['degrau'] == 'Groq' and r['gasto']['usd'] == 0, (CH, r))
r = roda(None)
caso('o Groq fora (a pausa do minuto): o Claude responde; nenhuma chamada ao PC', r['degrau'] == 'Haiku' and CH == ['Groq', 'Haiku'], (r.get('degrau'), CH))
r = roda(GROQ)
caso('o Groq sem certeza: o Claude decide, com o rascunho dele; nenhuma chamada ao PC', r['degrau'] == 'Haiku' and CH == ['Groq', 'Haiku'] and r['resposta'] == CLAUDE, (r.get('degrau'), CH))
caso('a resposta do Claude tem espaço para o JSON inteiro (o teto subiu de 400)', escada.MAX_SAIDA_CLAUDE >= 1200)
import threading as _th
for _t in _th.enumerate():
    if _t.daemon: _t.join(5)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
