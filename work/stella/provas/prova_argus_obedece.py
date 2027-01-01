# PROVA (dono 06/12 20:00, mesa 380280: "o Argus não aprendeu nada"): os casos de verdade daquela conversa viram trava.
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(R, 'central')); import caminho_da_fala

ok_ = tot = 0
def ok(nome, cond):
    global ok_, tot
    tot += 1; ok_ += bool(cond); print(('ok   ' if cond else 'FALHA'), nome)

sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'motor')); import pede_stella, inspect
src = inspect.getsource(pede_stella.conversa)
ok('o princípio (dono 09/12: "pense como uma pessoa lógica"): o que não leu não afirma — diz "não sei"; a conversa não é a tela', '"não sei"' in src and 'sem inventar motivo' in src and 'A conversa não é a tela' in src)
ok('a ficha vai sem os "Exemplos de fala" (ele repetia "selo dado. 12 telas")', 'selo dado' not in pede_stella._ficha() and 'Argus' in pede_stella._ficha())
# R1 DA RECEPÇÃO (dono 22:34) → B3 (dono 08/12: "consultar, não decorar"): o retrato do time (docs/STATUS.md) não vai mais enfiado na
# ficha; o Argus CONSULTA "mudou_hoje" quando precisa, e sem achar ele mesmo CHAMA o olho da sessão (dono 08/12: não pergunta se pode)
from fonte import ferramentas
f = pede_stella._ficha('o que a OBRA está fazendo?'); t = ferramentas.consulta({'onde': 'mudou_hoje'})
src = open(os.path.join(os.path.dirname(pede_stella.__file__), 'pede_stella.py'), encoding='utf-8').read()
ok('o time agora vem pela consulta "mudou_hoje" (quem faz o quê + o que foi enviado), não enfiado na ficha, e sem achar ele chama o olho (o "chama")',
   'O TIME AGORA' not in f and ('Quem está fazendo o quê agora' in t or 'Últimas mudanças' in t) and '"chama": {"sessao"' in src)   # quem faz o quê só aparece quando alguém marcou o começo
print('RESULTADO: %d/%d' % (ok_, tot)); sys.exit(0 if ok_ == tot else 1)
