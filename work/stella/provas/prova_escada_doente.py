"""PROVA (teste da v655, 06/12 18:41 — a mesa lenta): o degrau que falha 3× seguidas fica pulado 10 min e volta sozinho; um acerto
zera a conta. E o conhecimento do mapa aprovado chega ao Argus pela pergunta (caderno.base)."""
import os, sys, time, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, 'cerebro'))
import escada, caderno
T = []
def ok(n, c, d=''): T.append(bool(c)); print(('ok    ' if c else 'FALHA ') + n + (' · ' + d if d else ''), flush=True)
chamadas = []
def falso(d, texto, imagens, prazo=None):
    chamadas.append(d['nome'])
    if d['nome'] == 'PC': return 'isto não é json', None
    return '{"resposta": "ok"}', None
escada._pergunta_degrau = falso; escada._anota_gasto = lambda d, u: None; escada.cotas.pode = lambda k: True
escada.cfg = lambda: {'degraus': [{'nome': 'PC', 'tipo': 'ollama'}, {'nome': 'Groq', 'tipo': 'openai'}]}
for _ in range(3): escada.pensa('x', ate='Groq')
ok('3 falhas seguidas do PC: ele foi perguntado 3 vezes', chamadas.count('PC') == 3, str(chamadas))
r = escada.pensa('x', ate='Groq')
ok('na 4ª o PC fica pulado (doente) e o Groq responde direto', chamadas.count('PC') == 3 and r['degrau'] == 'Groq' and any('falhou 3 vezes' in c for c in r['caminho']), str(r['caminho']))
escada._SAUDE['PC']['ate'] = time.time() - 1; chamadas.clear(); r = escada.pensa('x', ate='Groq')
ok('passados os 10 min o PC volta a ser perguntado', chamadas[0] == 'PC', str(chamadas))
escada._SAUDE.clear(); escada._falhou('PC'); escada._falhou('PC'); escada._acertou('PC'); escada._falhou('PC'); escada._falhou('PC')
ok('um acerto zera a conta (2 falhas + acerto + 2 falhas ≠ doente)', not escada._doente('PC'))
b = caderno.base('argus', 'como funciona a Reunião e a mesa?')
ok('o Argus recebe do mapa aprovado o que fala da Reunião', 'Reunião' in b and 'O QUE O DONO APROVOU' in b)
ok('pergunta sem assunto não puxa o mapa', 'O QUE O DONO APROVOU' not in caderno.base('argus', 'oi'))
print('RESULTADO: %d/%d' % (sum(T), len(T))); sys.exit(0 if all(T) else 1)
