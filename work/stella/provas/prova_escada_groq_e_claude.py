"""O GROQ RESPONDE, E O CLAUDE DECIDE (motores.groq · motores.certeza · motores.tipo · motores.amostra · motores.claude · motores.todosfora): a conversa pela escada, na nuvem, com o PC desligado. O Groq
com certeza basta, e o Claude não é pago por isso; sem certeza, ou num tipo em que ele costuma errar, o Claude decide; sem o Claude, vale o que o Groq disse, e ninguém fica mudo."""
from de_mentira import caso, fim
import json, os, threading
import cotas, escada, livro_das_cotas
from escada import groq_e_claude, motores, o_que_deu_certo as placar_dela, saude_dos_motores, uma_pergunta

cotas.usar(livro_das_cotas.LivroNaMemoria()); os.environ.update(GROQ_API_KEY='mentira', ANTHROPIC_API_KEY='mentira')
groq_e_claude.SORTE = lambda: 0.99          # fora da amostra
CERTO = {'resposta': 'Faltam 8 telas, senhor.', 'certeza': 0.9, 'tipo': 'conta'}; EM_DUVIDA = {'resposta': 'Acho que essa tela não existe, senhor.', 'certeza': 0.6}; DO_CLAUDE = {'resposta': 'Faltam 9 telas, senhor.', 'certeza': 0.95, 'tipo': 'conta'}
CHAMOU, GROQ = [], [None]


def motor(d, texto, imagens=(), prazo=None, bolso=None, de_novo=False):
    CHAMOU.append(d['nome'])
    if d['tipo'] == 'anthropic': return json.dumps(DO_CLAUDE), (100, 10)
    if GROQ[0] is None: raise motores.Pula('o Groq pediu 12 s de pausa')
    return json.dumps(GROQ[0]), None


uma_pergunta.pergunta = motor
os_numeros = lambda a, b: a['resposta'].split()[1] == b['resposta'].split()[1]


def conversa(groq):
    GROQ[0] = groq; CHAMOU.clear(); saude_dos_motores.AQUI.clear()
    r = escada.conversa('x', aceita=lambda j: float(j.get('certeza', 1)) >= 0.7, compara=os_numeros); [t.join(5) for t in threading.enumerate() if t is not threading.current_thread() and t.daemon]; return r


# SEM O PLANO DO MÊS: o Claude está fora
r = conversa(CERTO); caso('o Groq com certeza: uma chamada só', CHAMOU == ['Groq'] and r['degrau'] == 'Groq' and r['resposta'] == CERTO, (CHAMOU, r))
r = conversa(EM_DUVIDA)
caso('sem certeza, e o Claude fora: nada fica decidido, e o que o Groq disse vai junto (ele não fica mudo)', r['resposta'] is None and r['ultima'] == (EM_DUVIDA, 'Groq') and CHAMOU == ['Groq'], (r, CHAMOU))
r = conversa(None); caso('os dois fora: ninguém responde', r['resposta'] is None and not r.get('ultima') and CHAMOU == ['Groq'], (r, CHAMOU))

# COM O PLANO
cotas.poe_plano('max', 1, 10)
r = conversa(CERTO); caso('o Groq com certeza: vale sozinho, e o Claude não é pago para conferir cada conversa', CHAMOU == ['Groq'] and r['gasto']['usd'] == 0, (CHAMOU, r))
r = conversa(EM_DUVIDA); caso('sem certeza: o Claude decide', CHAMOU == ['Groq', 'Haiku'] and r['resposta'] == DO_CLAUDE, (r.get('degrau'), CHAMOU))
r = conversa(None); caso('o Groq fora: o Claude responde', CHAMOU == ['Groq', 'Haiku'] and r['degrau'] == 'Haiku', (r.get('degrau'), CHAMOU))

# 1 EM 10 É CONFERIDA, ao lado, e o placar aprende
groq_e_claude.SORTE = lambda: 0.0
r = conversa(CERTO); caso('na amostra: a resposta do Groq sai na hora, e o Claude confere depois', r['degrau'] == 'Groq' and r['resposta'] == CERTO and CHAMOU == ['Groq', 'Haiku'], (r.get('degrau'), CHAMOU))
L = placar_dela._linhas('conta'); caso('o Claude contou outro número: o placar anota que o Groq errou, com certeza, neste tipo', [(x.get('ok'), x.get('subiu')) for x in L] == [(False, None)], L)
for _ in range(8): conversa(CERTO)
caso('nove conferências ainda não provam nada', not placar_dela.costuma_errar('conta'), len(placar_dela._linhas('conta')))
conversa(CERTO); caso('dez, sim: o Groq costuma errar nisto, e só nisto', placar_dela.costuma_errar('conta') and not placar_dela.costuma_errar('pessoas'))

# COSTUMA ERRAR NISTO?
groq_e_claude.SORTE = lambda: 0.99
r = conversa(CERTO); caso('o tipo em que ele costuma errar sobe sempre, mesmo com ele seguro', r['resposta'] == DO_CLAUDE and any('arriscado' in c for c in r['caminho']), r['caminho'])
cotas.poe_plano('sem', 1, 10); r = conversa(CERTO); caso('sem créditos, vale o Groq: não fica mudo, e a reserva não é tocada', r['degrau'] == 'Groq' and CHAMOU == ['Groq'], r['caminho'])
caso('com o dedo do dono também: um “errado” dele conta como conferência', [escada.anota_dono('Groq', 'pessoas', False) for _ in range(10)] and placar_dela.costuma_errar('pessoas'))
fim()
