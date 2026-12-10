# PROVA · O CICLO DO CÉREBRO (08/12): a lista nasce dos casos, o Titan confere e pergunta a sobra, o estudo só na hora dele e nunca com o
# dono ou a placa ocupados; o período não deixa repetir. Sem rede: tudo de mentira.
import os, sys, time, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/cerebro'); import cotas, estudo, guarda, aprende, ciclo
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); estudo.PASTA = tempfile.mkdtemp(); aprende.PASTA = tempfile.mkdtemp()
sys.path.insert(0, L + '/work/stella/memoria'); import camadas; camadas.PASTA = tempfile.mkdtemp()   # a camada do dia vai para uma pasta de mentira
C = cotas.CadernoMemoria(); cotas.usar(C); cotas.poe_plano('max', 12, 10)
aprende._grava('casos.jsonl', [{'id': 'argus-2', 'robo': 'argus', 'pedido': 'Quero lhe apresentar a minha mãe', 'resposta': 'Não possuo dados sobre sua mãe.', 'veredito': 'ruim', 'porque': 'Você não entendeu'}])
NOITE = time.mktime((2026, 12, 9, 2, 0, 0, 0, 0, -1)); DIA = time.mktime((2026, 12, 9, 15, 0, 0, 0, 0, -1))
FEZ = []
fazer = lambda it, fx, d: FEZ.append((it['area'], fx)) or {'estado': 'feito'}
# POR MOTIVO, NÃO POR TEMPO (dono 10/12 12:20): a lista nasce quando há caso novo; os livros, quando um livro muda
LV = tempfile.mkdtemp(); ciclo.LIVROS = LV
m1 = ciclo.motivos()
caso('há caso novo: a lista do que ela não sabe nasce NA HORA (sem esperar o período)', (m1.get('casos') or {}).get('novos', 0) >= 1 and len(estudo.le()) >= 1, m1)
caso('nada mudou: a batida seguinte não faz nada (nem lê a nuvem)', ciclo.motivos() == {})
open(os.path.join(LV, '11-gente.md'), 'w', encoding='utf-8').write('# CONVERSAR COM GENTE\n_Ofício: todos — livro._\n\n- Quem reclama quer ser ouvido antes de ser corrigido.  _(fonte: professor)_\n')
m2 = ciclo.motivos()
caso('um livro novo chegou: é lido NA HORA e a linha vira lição', (m2.get('livros') or {}).get('novas') == 1 and any(l.get('de') == 'livro' for l in aprende._le('licoes.jsonl')), m2)
caso('o livro não mudou: não lê de novo', 'livros' not in ciclo.motivos())
def _quebra(): raise IOError('sem internet')
T0 = time.time(); r_e = ciclo.motivos(T0, quais=(('x', lambda: 1, _quebra),)); r_e2 = ciclo.motivos(T0 + 5, quais=(('x', lambda: 1, _quebra),)); OKs = []
r_e3 = ciclo.motivos(T0 + 61, quais=(('x', lambda: 1, lambda: OKs.append(1) or {'ok': 1}),))
caso('a reação falhou (sem internet): avisa, não martela a cada batida e tenta de novo depois', 'erro' in str(r_e.get('x')) and r_e2 == {} and r_e3 == {'x': {'ok': 1}}, (r_e, r_e2, r_e3))
r = ciclo.passo(NOITE, fazer=fazer, pc=True, forca=True)
caso('de noite: ela estuda o item que nasceu do caso da mãe', 'novos' not in r and FEZ and FEZ[0][0] == 'argus', (r, FEZ))
caso('o Titan deixou a conferência da semana', any(k.startswith('titan-confere-') for k in C.pend), list(C.pend))
FEZ.clear(); r = ciclo.passo(NOITE + 60, fazer=fazer, pc=True)
caso('o período (30 min) não deixa o ciclo repetir a cada batida do plantão', not r['agiu'] and not FEZ)
estudo.grava([]); F = []; estudo.poe(F, 'argus', 'outra pergunta', 'medio'); estudo.grava(F); FEZ.clear()
r = ciclo.passo(DIA, fazer=fazer, pc=True, forca=True)
caso('de dia, sem a sobra liberada: não estuda', not FEZ and 'fora da hora' in r['estudo'], r)
r = ciclo.passo(NOITE, fazer=fazer, pc=True, forca=True, dono_ocupado=lambda: True)
caso('o dono usando: espera (a placa e a voz dele primeiro)', not FEZ and 'ocupados' in r['estudo'], r)
r = ciclo.passo(NOITE, fazer=fazer, pc=True, forca=True, placa_ocupada=lambda: True)
caso('a placa ocupada (a voz gerando): espera', not FEZ and 'ocupados' in r['estudo'], r)
estudo.grava([]); F = []; estudo.poe(F, 'argus', 'uma difícil', 'dificil'); estudo.grava(F); FEZ.clear()
r = ciclo.passo(NOITE, fazer=fazer, pc=True, forca=True)
caso('de noite SEM o sim do dono: o difícil vai ao grátis (Groq), nunca ao Claude nem ao plano', FEZ and all(fx not in ('claude', 'plano') for _, fx in FEZ), (r, FEZ))
caso('o motivo da faixa paga fechada é o sim do dono', estudo.abertas(NOITE, pc=True, pagos=0)[1].get('claude') == estudo.SEM_SIM)
QUINTA = time.mktime((2026, 12, 10, 15, 0, 0, 0, 0, -1))   # o Max renova no sábado 12/12
C2 = cotas.CadernoMemoria(); cotas.usar(C2); cotas.poe_plano('max', 12, 10); cotas.gastou_claude(28.0, 'mes', QUINTA)
r = ciclo.passo(QUINTA, fazer=fazer, pc=True, forca=True, resposta_sobra=lambda: ('sim', None, 0))
caso('de dia, perto da renovação e o dono disse SIM à sobra: estuda', FEZ and r['sobra']['pode'] > 0, (r, FEZ))
caso('com o sim, o Claude abre só até o que o dono liberou', 'claude' in estudo.abertas(QUINTA, pc=True, pagos=r['sobra']['pode'])[0], estudo.abertas(QUINTA, pc=True, pagos=r['sobra']['pode']))
caso('a resposta da sobra: sem a página no caderno = não respondeu e nunca libera sozinho', cotas.resposta_sobra(QUINTA) == (None, None, 0))
C2.poe('sobra-' + cotas.periodo('claude_mes_usd', QUINTA), 'dono', 'sim'); C2.poe('sobra-' + cotas.periodo('claude_mes_usd', QUINTA), 'perguntou', QUINTA - 7200)
caso('a resposta da sobra: o sim do dono e as horas desde a pergunta, lidos do caderno', cotas.resposta_sobra(QUINTA) == ('sim', None, 2.0), cotas.resposta_sobra(QUINTA))
caso('as pendências do dono: contadas no caderno; sem conseguir ler = 1 (não libera sozinho)', cotas.pendencias_do_dono() == len(C2.pend) and (setattr(C2, 'fora', True) or cotas.pendencias_do_dono() == 1))
C2.fora = False
caso('(f) o ciclo resume o dia de ONTEM na camada do dia (uma vez só)', os.listdir(camadas.PASTA) == ['dia-2026-12-08.md'], os.listdir(camadas.PASTA))
print('\n'.join(casos)); print('prova_ciclo: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
