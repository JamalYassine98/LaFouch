import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
"""PROVA (teste da v655, 06/12 18:41 — a mesa lenta): o degrau que falha 3× seguidas fica pulado 10 min e volta sozinho; um acerto
zera a conta. E o conhecimento do mapa aprovado chega ao Argus pela pergunta (caderno.base)."""
import os, sys, time, json
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path.insert(0, os.path.join(R, 'cerebro'))
import escada, caderno
T = []
def ok(n, c, d=''): T.append(bool(c)); print(('ok    ' if c else 'FALHA ') + n + (' · ' + d if d else ''), flush=True)
chamadas = []; DOIS = ('OFICINA', 'Groq')   # 11/12: o modelo do PC saiu da escada de sempre; o degrau doente se prova com ele NOMEADO na ordem
def falso(d, texto, imagens, prazo=None, **k):
    chamadas.append(d['nome'])
    if d['nome'] == 'OFICINA': return 'isto não é json', None
    return '{"resposta": "ok"}', None
import cotas, tempfile; _TMP = tempfile.mkdtemp(); escada.saude_arq = lambda: os.path.join(_TMP, 'saude.jsonl')   # a saúde numa pasta de mentira
escada._pergunta_degrau = falso; escada._anota_gasto = lambda d, u, b: None; escada.cotas.pode = lambda k: True
escada.cfg = lambda: {'degraus': [{'nome': 'OFICINA', 'tipo': 'ollama'}, {'nome': 'Groq', 'tipo': 'openai'}]}
for _ in range(3): escada.pensa('x', ordem=DOIS)
ok('3 falhas seguidas do PC: ele foi perguntado 3 vezes', chamadas.count('OFICINA') == 3, str(chamadas))
r = escada.pensa('x', ordem=DOIS)
ok('na 4ª o PC fica pulado (doente) e o Groq responde direto', chamadas.count('OFICINA') == 3 and r['degrau'] == 'Groq' and any('falhou 3 vezes' in c for c in r['caminho']), str(r['caminho']))
ok('(b) a saúde vai para o CÉREBRO: a outra máquina (o Argus da nuvem) também vê o PC doente', escada.saude_le().get('OFICINA', 0) > time.time() and (escada.SAUDE.pop('OFICINA') and escada.doente('OFICINA')))
escada.SAUDE['OFICINA'] = {'falhas': 0, 'ate': time.time() - 1}; escada._SAUDE_NUVEM[1]['OFICINA'] = time.time() - 1; chamadas.clear(); r = escada.pensa('x', ordem=DOIS)
ok('passados os 10 min o PC volta a ser perguntado', chamadas[0] == 'OFICINA', str(chamadas))
escada.SAUDE.clear(); escada.falhou('OFICINA'); escada.falhou('OFICINA'); escada.acertou('OFICINA'); escada.falhou('OFICINA'); escada.falhou('OFICINA')
ok('um acerto zera a conta (2 falhas + acerto + 2 falhas ≠ doente)', not escada.doente('OFICINA'))
b = caderno.base('argus', 'como funciona a Reunião e a mesa?')
ok('o Argus recebe do mapa aprovado o que fala da Reunião', 'Reunião' in b and 'O QUE O DONO APROVOU' in b)
ok('pergunta sem assunto não puxa o mapa', 'O QUE O DONO APROVOU' not in caderno.base('argus', 'oi'))
# 11/12 (dono: "não compensa manter, pode remover"; antes B1, 06/12): o Groq PENSA, e o modelo do PC não é reserva nem o primeiro a olhar a foto
escada.SAUDE.clear(); chamadas.clear()
def bom(d, texto, imagens, prazo=None, **k): chamadas.append(d['nome']); return '{"resposta": "%s"}' % d['nome'], None
escada._pergunta_degrau = bom
r = escada.pensa('x', ordem=escada.PENSAR)
ok('o pensar grátis vai ao Groq — e só a ele', chamadas == ['Groq'] and r['degrau'] == 'Groq' and escada.PENSAR == ('Groq',), str(chamadas))
def sem_cota(d, texto, imagens, prazo=None, **k):
    chamadas.append(d['nome'])
    if d['nome'] == 'Groq': raise escada.Pula('a cota do Groq acabou hoje')
    return '{"resposta": "do PC"}', None
escada._pergunta_degrau = sem_cota; chamadas.clear(); r = escada.pensa('x', ordem=escada.PENSAR)
ok('sem cota do Groq, o PC NÃO responde de reserva (dono 10/12, fala 670)', chamadas == ['Groq'] and r['resposta'] is None, str(r['caminho']))
escada.SAUDE.clear(); escada._pergunta_degrau = bom; chamadas.clear(); escada.pensa('x', ate='Groq')
ok('sem ordem e só texto: o modelo do PC não entra, vai ao Groq', chamadas == ['Groq'], str(chamadas))
chamadas.clear(); escada.pensa('x', [b'foto'], ate='Groq')
ok('sem ordem e COM foto: o modelo do PC também não entra — o Groq é o primeiro a olhar', chamadas == ['Groq'], str(chamadas))
# A PORTA ÚNICA (dono 11/12 13:44–13:45: "as sessões de estudo, que não adianta usar groq… o cliente não consegue falar com a IA sem ser pelo
# claude"; "essa escada ser responsável do uso correto de cada motor"): quem pede diz o USO, a escada diz os motores
TODOS = [{'nome': 'Groq', 'tipo': 'openai'}, {'nome': 'Haiku', 'tipo': 'anthropic', 'usd_mtok': [0.1, 0.5]}, {'nome': 'Sonnet', 'tipo': 'anthropic', 'usd_mtok': [2, 10]}, {'nome': 'Opus', 'tipo': 'anthropic', 'usd_mtok': [4, 20]}]
_cfg, _bolso = escada.cfg, escada.cotas.bolso
escada.cfg = lambda: {'degraus': TODOS}; escada.cotas.bolso = lambda *a, **k: 'mes'; escada.custo = lambda d, uso: 0.0
nao = lambda j: False   # ninguém "resolve": a escada anda por TODOS os motores que o uso permite
def anda(uso): chamadas.clear(); escada.pensa('x', aceita=nao, uso=uso); return list(chamadas)
ok('a SESSÃO DE ESTUDO nunca chama o Groq: só o Claude, de baixo para cima', anda('estudo') == ['Haiku', 'Sonnet', 'Opus'], str(chamadas))
ok('o item difícil do estudo começa um degrau acima (e também sem Groq)', anda('estudo difícil') == ['Sonnet', 'Opus'], str(chamadas))
ok('o trabalho de DENTRO (ata, resumo, rascunho, caso) vai ao Claude barato primeiro', anda('dentro')[0] == 'Haiku', str(chamadas))
ok('a CONVERSA continua no Groq', anda('conversa') == ['Groq'], str(chamadas))
escada.cotas.bolso = lambda *a, **k: None; chamadas.clear(); r = escada.pensa('x', uso='dentro')
ok('de dentro, com o Claude FORA (sem créditos): o Groq entra só por disponibilidade', chamadas == ['Groq'] and r['degrau'] == 'Groq', str(r['caminho']))
chamadas.clear(); r = escada.pensa('x', uso='estudo')
ok('estudo com o Claude fora: NINGUÉM responde (não cai no Groq)', chamadas == [] and r['resposta'] is None, str(r['caminho']))
import glob, re as _re
soltos = [os.path.relpath(p, R) for p in glob.glob(os.path.join(R, '**', '*.py'), recursive=True) if os.sep + 'provas' + os.sep not in p and not p.endswith(os.path.join('cerebro', 'escada.py'))
          and _re.search(r'escada\.pensa\([^\n]*\bordem\s*=', open(p, encoding='utf-8', errors='replace').read())]
ok('fora da escada ninguém escolhe motor pelo nome (nenhum escada.pensa(…ordem=…) solto)', not soltos, str(soltos))
escada.cfg, escada.cotas.bolso = _cfg, _bolso
sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'motor')); import inspect, pede_stella
ok('a conversa do Argus pede a escada.soma, e a escada da conversa é Groq → Claude, sem o PC', 'escada.soma(' in inspect.getsource(pede_stella.conversa) and escada.USO['conversa'] == ('Groq',) and not hasattr(escada, 'aquece_pc'))
print('RESULTADO: %d/%d' % (sum(T), len(T))); sys.exit(0 if all(T) else 1)
