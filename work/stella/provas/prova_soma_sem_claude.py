# PROVA · A ESCADA QUE SOMA SEM O CLAUDE (08/12): o Groq e o PC discordam e o Claude não pode decidir (sem plano/créditos) → vale o
# MAIS FORTE, na ordem da escada (o Groq), nunca a "certeza" que cada um diz de si. A causa da queda da prova de raciocínio no PC
# (12/12 → 7–10 de 14, sem o plano gravado): o PC pequeno se dava certeza 0,95 e respondia por cima do Groq. Tudo de mentira.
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
guarda.NUVEM = NuvemMentira(); escada._ARQ_ROT = tempfile.mkdtemp(); guarda._VISTO.clear()
_T = tempfile.mkdtemp(); escada._saude_arq = lambda: os.path.join(_T, 'saude.jsonl')
C = cotas.CadernoMemoria(); cotas.usar(C)            # SEM plano: os degraus do Claude ficam fechados
GROQ = {'resposta': 'A tela de Câmbio não existe aqui, senhor.', 'certeza': 0.6}
PC = {'resposta': 'Abrindo Câmbio, senhor.', 'certeza': 0.95}
CH = []
def falso(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome']); return json.dumps(GROQ if d['tipo'] == 'openai' else PC if d['tipo'] == 'ollama' else {'resposta': 'claude'}), None
escada._pergunta_degrau = falso
os.environ['GROQ_API_KEY'] = 'mentira'; os.environ.pop('ANTHROPIC_API_KEY', None)
difere = lambda a, b: a.get('resposta') == b.get('resposta')
r = escada.soma('x', compara=difere)
caso('discordaram e o Claude está fechado: nenhuma resposta "decidida"', r['resposta'] is None, r)
caso('vale o Groq (o mais forte), não o PC com certeza 0,95', r['ultima'] and r['ultima'][1] == 'Groq' and r['ultima'][0] == GROQ, r.get('ultima'))
caso('o Claude nem foi chamado (sem plano)', not any(n in CH for n in ('Haiku', 'Sonnet', 'Opus')), CH)
serve_so_pc = lambda j: j is PC or j.get('resposta') == PC['resposta']
r = escada.soma('x', aceita=serve_so_pc, compara=difere)
caso('o que SERVE vem antes: o Groq não serve e o PC serve → vale o PC', r['ultima'] and r['ultima'][1] == 'PC', r.get('ultima'))
# A REGRA DO DONO (08/12): caiu um dos dois de baixo → o que sobrou + o Claude; sem o Claude, o que sobrou sozinho
def so_pc(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome'])
    if d['tipo'] == 'openai': raise escada.Pula('o Groq pediu 12 s de pausa (limite por minuto)')
    if d['tipo'] == 'ollama': return json.dumps(PC), None
    return json.dumps({'resposta': 'A tela de Câmbio não existe aqui, senhor.', 'certeza': 0.9}), (10, 10)
escada._pergunta_degrau = so_pc; escada._SAUDE.clear(); CH.clear()
r = escada.soma('x', compara=difere)
caso('o PC sozinho, SEM o Claude: vale o PC (como antes)', r['degrau'] == 'PC', r)
cotas.poe_plano('max', 1, 10); CH.clear(); escada._SAUDE.clear()
r = escada.soma('x', compara=difere)
caso('o PC sozinho, COM o Claude: o Claude confere com o rascunho (não vale o mais fraco sozinho)', r['degrau'] == 'Haiku' and 'Haiku' in CH, (r.get('degrau'), CH))
caso('a resposta do Claude tem espaço para o JSON inteiro (o teto subiu de 400)', escada.MAX_SAIDA_CLAUDE >= 1200)
def so_groq(d, texto, imagens, prazo=None, _de_novo=False, **k):
    CH.append(d['nome'])
    if d['tipo'] == 'ollama': raise escada.Pula('o PC não respondeu (desligado)')
    if d['tipo'] == 'openai': return json.dumps(GROQ), None
    return json.dumps({'resposta': 'claude decidiu', 'certeza': 0.9}), (10, 10)
escada._pergunta_degrau = so_groq; CH.clear(); escada._SAUDE.clear()
r = escada.soma('x', compara=difere)
caso('e vice-versa: o PC caiu → o Groq + o Claude (o Claude confere o rascunho do Groq)', r['degrau'] == 'Haiku' and 'Groq' in CH and 'Haiku' in CH, (r.get('degrau'), CH))
import threading as _th
for _t in _th.enumerate():
    if _t.daemon: _t.join(5)
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
