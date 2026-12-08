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
r = ciclo.passo(NOITE, fazer=fazer, pc=True, forca=True)
caso('de noite: a lista nasce do caso da mãe e ela estuda', r['novos'] >= 1 and FEZ and FEZ[0][0] == 'argus', (r, FEZ))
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
QUINTA = time.mktime((2026, 12, 10, 15, 0, 0, 0, 0, -1))   # o Max renova no sábado 12/12
C2 = cotas.CadernoMemoria(); cotas.usar(C2); cotas.poe_plano('max', 12, 10); cotas.gastou_claude(28.0, 'mes', QUINTA)
r = ciclo.passo(QUINTA, fazer=fazer, pc=True, forca=True, resposta_sobra=lambda: ('sim', None, 0))
caso('de dia, perto da renovação e o dono disse SIM à sobra: estuda', FEZ and r['sobra']['pode'] > 0, (r, FEZ))
caso('(f) o ciclo resume o dia de ONTEM na camada do dia (uma vez só)', os.listdir(camadas.PASTA) == ['dia-2026-12-08.md'], os.listdir(camadas.PASTA))
print('\n'.join(casos)); print('prova_ciclo: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
