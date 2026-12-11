"""PROVA (teste da v655, 06/12 18:41 — a mesa lenta): o degrau que falha 3× seguidas fica pulado 10 min e volta sozinho; um acerto
zera a conta. E o conhecimento do mapa aprovado chega ao Argus pela pergunta (caderno.base)."""
import os, sys, time, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, 'cerebro'))
import escada, caderno
T = []
def ok(n, c, d=''): T.append(bool(c)); print(('ok    ' if c else 'FALHA ') + n + (' · ' + d if d else ''), flush=True)
chamadas = []; FOTO = [b'foto']   # o motor do PC só OLHA: a escada que começa nele é a das fotos
def falso(d, texto, imagens, prazo=None, **k):
    chamadas.append(d['nome'])
    if d['nome'] == 'PC': return 'isto não é json', None
    return '{"resposta": "ok"}', None
import tempfile; _TMP = tempfile.mkdtemp(); escada._saude_arq = lambda: os.path.join(_TMP, 'saude.jsonl')   # a saúde numa pasta de mentira
escada._pergunta_degrau = falso; escada._anota_gasto = lambda d, u, b: None; escada.cotas.pode = lambda k: True
escada.cfg = lambda: {'degraus': [{'nome': 'PC', 'tipo': 'ollama'}, {'nome': 'Groq', 'tipo': 'openai'}]}
for _ in range(3): escada.pensa('x', FOTO, ate='Groq')
ok('3 falhas seguidas do PC: ele foi perguntado 3 vezes', chamadas.count('PC') == 3, str(chamadas))
r = escada.pensa('x', FOTO, ate='Groq')
ok('na 4ª o PC fica pulado (doente) e o Groq responde direto', chamadas.count('PC') == 3 and r['degrau'] == 'Groq' and any('falhou 3 vezes' in c for c in r['caminho']), str(r['caminho']))
ok('(b) a saúde vai para o CÉREBRO: a outra máquina (o Argus da nuvem) também vê o PC doente', escada._saude_le().get('PC', 0) > time.time() and (escada._SAUDE.pop('PC') and escada._doente('PC')))
escada._SAUDE['PC'] = {'falhas': 0, 'ate': time.time() - 1}; escada._SAUDE_NUVEM[1]['PC'] = time.time() - 1; chamadas.clear(); r = escada.pensa('x', FOTO, ate='Groq')
ok('passados os 10 min o PC volta a ser perguntado', chamadas[0] == 'PC', str(chamadas))
escada._SAUDE.clear(); escada._falhou('PC'); escada._falhou('PC'); escada._acertou('PC'); escada._falhou('PC'); escada._falhou('PC')
ok('um acerto zera a conta (2 falhas + acerto + 2 falhas ≠ doente)', not escada._doente('PC'))
b = caderno.base('argus', 'como funciona a Reunião e a mesa?')
ok('o Argus recebe do mapa aprovado o que fala da Reunião', 'Reunião' in b and 'O QUE O DONO APROVOU' in b)
ok('pergunta sem assunto não puxa o mapa', 'O QUE O DONO APROVOU' not in caderno.base('argus', 'oi'))
# A ESCADA NOVA (dono 10/12 21:08 "Tira o PC"; antes B1, 06/12: o PC era a reserva): quem PENSA a conversa é o Groq e o motor do PC
# não é reserva; para OLHAR fotos o PC continua primeiro
escada._SAUDE.clear(); chamadas.clear()
def bom(d, texto, imagens, prazo=None, **k): chamadas.append(d['nome']); return '{"resposta": "%s"}' % d['nome'], None
escada._pergunta_degrau = bom
r = escada.pensa('x', ordem=escada.PENSAR)
ok('o pensar grátis vai ao Groq — e só a ele', chamadas == ['Groq'] and r['degrau'] == 'Groq' and escada.PENSAR == ('Groq',), str(chamadas))
def sem_cota(d, texto, imagens, prazo=None, **k):
    chamadas.append(d['nome'])
    if d['nome'] == 'Groq': raise escada.Pula('a cota do Groq acabou hoje')
    return '{"resposta": "do PC"}', None
escada._pergunta_degrau = sem_cota; chamadas.clear(); r = escada.pensa('x', ordem=escada.PENSAR)
ok('sem cota do Groq, o PC NÃO responde de reserva (o seguinte do trilho é o Claude — prova_escolhe_sem_claude)', chamadas == ['Groq'] and r['resposta'] is None, str(r['caminho']))
escada._SAUDE.clear(); escada._pergunta_degrau = bom; chamadas.clear(); escada.pensa('x', FOTO, ate='Groq')
ok('sem ordem e COM foto (olhar), a escada de sempre: o PC primeiro', chamadas[0] == 'PC', str(chamadas))
chamadas.clear(); r = escada.pensa('x', ate='Groq')
ok('sem ordem e SEM foto (só texto), o motor do PC não entra: vai ao Groq', chamadas == ['Groq'] and r['degrau'] == 'Groq', str(chamadas))
sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'motor')); import inspect, pede_stella
ok('a conversa do Argus usa A ESCADA NOVA (escolhe um motor antes; o PC fora do pensamento)', 'escada.responde(' in inspect.getsource(pede_stella.conversa) and escada.CONVERSA == ('Groq', 'Haiku', 'Sonnet', 'Opus') and not hasattr(escada, 'soma'))
print('RESULTADO: %d/%d' % (sum(T), len(T))); sys.exit(0 if all(T) else 1)
