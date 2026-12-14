# PROVA · B6 O PLACAR POR HABILIDADE (08/12): a prova grava cada caso; o placar soma por habilidade; a fraca vira exercício (uma vez só).
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, sys, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path[:0] = [L + '/work/stella/cerebro', L + '/work/stella/memoria', L + '/work/stella/escola']; import guarda, placar, estudo
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
class NuvemMentira:
    def __init__(s): s.d = {}
    def le(s, col, doc): return s.d.get((col, doc), guarda.NAO_EXISTE)
    def grava(s, col, doc, linhas): s.d[(col, doc)] = list(linhas); return True
guarda.NUVEM = NuvemMentira(); placar.ARQ = os.path.join(tempfile.mkdtemp(), 'placar.jsonl')
placar.grava('argus', [('c1', 'errar conta simples', True, '8'), ('c2', 'errar conta simples', False, '9'), ('m', 'mente fechada (pessoas)', True, 'Muito prazer')])
P = placar.placar('argus')
caso('o placar soma por habilidade (contas 1 de 2; pessoas 1 de 1)', P['errar conta simples'] == (2, 0.5) and P['mente fechada (pessoas)'] == (1, 1.0), P)
F = []; n = placar.exercicios(F, 'argus')
caso('a habilidade fraca (contas 50%) vira EXERCÍCIO prioridade 1 com o caso que falhou', n == 1 and F[0]['prioridade'] == 1 and 'c2' in F[0]['pergunta'], F)
caso('o mesmo exercício não entra duas vezes', placar.exercicios(F, 'argus') == 0 and len(F) == 1)
import time; time.sleep(1.1)
placar.grava('argus', [('c1', 'errar conta simples', True, '8'), ('c2', 'errar conta simples', True, '8')])
caso('a nota sobe: na prova nova, contas 2 de 2 (o dono vê subir)', placar.placar('argus')['errar conta simples'] == (2, 1.0) and placar.placar('argus', 2)['errar conta simples'] == (4, 0.75))
src = open(L + '/work/stella/provas/prova_raciocinio.py').read()
caso('a prova de raciocínio grava no placar com --grava (só com o cérebro de verdade)', "'--grava' in sys.argv and not falso" in src)
print('\n'.join(casos)); print('prova_placar: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
