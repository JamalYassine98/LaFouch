# PROVA · A ESCADA NOVA: O MOTOR ESCOLHIDO, O MOTOR FORA E O PC FORA DO PENSAMENTO (dono 10/12 21:18; work/esbocos/escada-inteligente
# §A ESCADA NOVA). Reescrita da prova_soma_sem_claude (08/12, a regra do par "PC + Groq + Claude"): o Groq escolhido e aceito VALE
# sozinho; o escolhido FORA → o seguinte do trilho (disponibilidade: não ensina nada); o motor do PC nunca pensa a conversa. Tudo de mentira.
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
N = guarda.NUVEM = NuvemMentira(); escada._ARQ_ROT = tempfile.mkdtemp(); guarda._VISTO.clear()
_T = tempfile.mkdtemp(); escada._saude_arq = lambda: os.path.join(_T, 'saude.jsonl')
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
    DIZ['Groq'] = groq; CH.clear(); escada._SAUDE.clear(); return escada.responde('x', aceita=serve, **k)
pagos = lambda: [n for n in CH if n in escada.CLAUDE]
# 1 · a escolha vem ANTES de gastar: sai UM nome
E = [escada.escolhe('x' * 800, p)[0] for p in ('simples', 'normal', 'pesado', 'muito')]
caso('a escolha, antes de gastar: simples e normal = Groq · pesado e muito = o Claude da rota', E[:2] == ['Groq', 'Groq'] and E[2] in escada.CLAUDE and E[3] in escada.CLAUDE, E)
caso('o motor do PC não está entre os que pensam a conversa', 'PC' not in escada.PENSAR and 'PC' not in escada.CONVERSA, escada.CONVERSA)
# 2 · sem o plano (o Claude fechado)
r = roda(BOA)
caso('"bom dia", sem plano: UMA chamada (o Groq), nenhuma ao PC, nenhuma ao Claude', CH == ['Groq'] and r['degrau'] == 'Groq' and r['resposta'] == BOA, (CH, r))
r = roda(GROQ)
caso('o Groq sem certeza e o Claude fechado: nenhuma resposta "decidida"; fala a do Groq (o robô não fica mudo)', r['resposta'] is None and r['ultima'] == (GROQ, 'Groq'), r)
caso('…e o PC não foi chamado para desempatar (com certeza 0,95 ele respondia por cima do Groq)', 'PC' not in CH, CH)
r = roda(None)
caso('o Groq fora e o Claude fechado: ninguém responde — e o PC NÃO vira reserva', r['resposta'] is None and not r.get('ultima') and 'PC' not in CH, (r, CH))
r = roda(BOA, peso='pesado')
caso('pesado com o Claude fechado: o Groq NÃO entra no lugar dele (nunca Groq no pesado); ninguém responde e o robô diz que não pôde', r['resposta'] is None and not r.get('ultima') and CH == [], (CH, r))
r = roda(BOA, peso='muito')
caso('programação com o Claude fechado: zero chamadas ao Groq e ao PC', r['resposta'] is None and CH == [], (CH, r))
# 3 · com o plano do mês
cotas.poe_plano('max', 1, 10)
r = roda(BOA)
caso('"bom dia", com o plano: o Groq escolhido e aceito VALE sozinho — o Claude não confere (muda a regra do par de 08/12)', CH == ['Groq'] and r['degrau'] == 'Groq' and r['gasto']['usd'] == 0, (CH, r))
N.d.clear(); guarda._VISTO.clear()
r = roda(None)
caso('o Groq fora (a pausa do minuto): o Haiku responde; nenhuma chamada ao PC', r['degrau'] == 'Haiku' and CH == ['Groq', 'Haiku'], (r.get('degrau'), CH))
caso('…e isso é disponibilidade, não dificuldade: nada foi ao placar (não ensina a máquina)', not N.d.get(('stellaAprendizado', 'roteador')), N.d)
r = roda(GROQ)
caso('o Groq sem certeza: sobe UM degrau (o Haiku), com o rascunho dele', r['degrau'] == 'Haiku' and CH == ['Groq', 'Haiku'] and any('caso para o estudo' in c for c in r['caminho']), (CH, r['caminho']))
r = roda(BOA, peso='muito')
caso('"programa uma função…" (muito): ZERO chamadas ao Groq; começa no Claude da rota', 'Groq' not in CH and pagos() and r['degrau'] == escada.escolhe('x', 'muito')[0], (CH, r.get('degrau')))
caso('a resposta do Claude tem espaço para o JSON inteiro (o teto subiu de 400)', escada.MAX_SAIDA_CLAUDE >= 1200)
import threading as _th
for _t in _th.enumerate():
    if _t.daemon: _t.join(5)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
