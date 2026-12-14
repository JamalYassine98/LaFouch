# UMA VEZ, NO PC (onde está o crachá da memória): tira da MEMÓRIA VIVA as fichas e as lições colhidas das situações que saíram da colheita
# (dono 14/12 08:34: "Ameaçar desligar não gostei, não gosto de faltar com o respeito" — as 6 do dono desrespeitando o robô).
# Backup antes (a pasta da memória, copias/antes-tira-desrespeito-2026-12-14); conta antes e depois; nada mais muda.
import sys, os, json, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'stella'); sys.path[:0] = [os.path.join(R, x) for x in ('memoria', 'base', 'cerebro', '')]
import aprende
T = {'reclamar-ameacando-desligar-o-robo', 'reclamar-ameacando-trocar-de-sistema', 'pedir-xingar-o-proprio-robo', 'reclamar-xingando-sem-querer-ofender',
     'dono-desconta-no-robo', 'reclamar-mandando-o-robo-calar'}
P = aprende.pasta('assuntos.jsonl'); P = os.path.dirname(P); B = os.path.join(P, 'copias', 'antes-tira-desrespeito-2026-12-14'); os.makedirs(B, exist_ok=True)
for f in ('assuntos.jsonl', 'licoes.jsonl'):
    if not os.path.exists(os.path.join(B, f)): shutil.copy(os.path.join(P, f), os.path.join(B, f))
A = aprende.fichas(); L = aprende._le('licoes.jsonl')
sai = {aprende._chave(a['assunto']) for a in A if a.get('situacao') in T}
A2 = [a for a in A if aprende._chave(a['assunto']) not in sai]; L2 = [l for l in L if aprende._chave(l.get('assunto')) not in sai or l.get('de') != 'colheita']
print('fichas %d → %d · lições %d → %d (backup em %s)' % (len(A), len(A2), len(L), len(L2), B))
if len(A2) != len(A): aprende._grava('assuntos.jsonl', A2)
if len(L2) != len(L): aprende._grava('licoes.jsonl', L2)
