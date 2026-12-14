"""PROVA (teste da v655, 06/12 18:16): o vigia ENTRA antes de ler a conversa (sem crachá a leitura dá 403 e a linha morria calada),
e todo erro da linha fica escrito no vigia.log. Sala de mentira que recusa ler sem ter entrado, como a nuvem."""
import os, sys, tempfile, time
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path.insert(0, os.path.join(R, 'central'))
import vigia
T = []
def ok(n, c, d=''): T.append(c); print(('ok    ' if c else 'FALHA ') + n + (' · ' + d if d else ''), flush=True)
class Sala:
    def __init__(s): s.token = None; s.entradas = 0
    def entra(s): s.token = 'x'; s.entradas += 1
    def mensagens(s):
        if not s.token: raise RuntimeError('403 sem crachá')
        return []
CX = tempfile.mkdtemp(); os.makedirs(os.path.join(CX, 'sala'))
L = []; feito = {}
S = Sala(); th = vigia.liga('123456', CX, log=L.append, abre=lambda c: S, roda=lambda S, CX, log, **k: feito.update(k=k, entrou=S.token)); th.join(5)
ok('o vigia entra antes de ler a conversa', feito.get('entrou') == 'x', str(feito))
ok('um crachá só (entra uma vez na linha)', S.entradas == 1, str(S.entradas))
class Quebra(Sala):
    def entra(s): raise RuntimeError('a sala não abriu')
L2 = []; th = vigia.liga('123457', CX, log=L2.append, abre=lambda c: Quebra()); th.join(5)
ok('erro na linha fica escrito no vigia.log (nunca calado)', any('parou com erro' in x and 'a sala não abriu' in x for x in L2), str(L2))
# PARA QUEM (dono 06/12 18:29): o Argus fica quieto quando a mensagem é para outro da mesa
for t, quer in [('Esboço olha o Argus por favor', False), ('Argus... Fica quieto por favor', True), ('Tenta apertar qualquer botão', True),
                ('app chame a esboço', False), ('Pelo menos você consegue receber minhas mensagens claude?', False), ('Oi', True)]:
    ok('para o Argus? "%s" → %s' % (t, quer), vigia.para_mim(t) == quer)
# O CADERNO DA STELLA AO VIVO (um só — dono 06/12 18:39): lição nova no caderno vale na PRÓXIMA resposta, sem religar
sys.path.insert(0, os.path.join(R, 'robos', 'argus', 'motor')); import pede_stella
CAD = os.path.join(R, 'memoria', 'caderno', 'BASE.md'); orig = open(CAD, encoding='utf-8').read()
ok('o Argus recebe o que a Stella passa (geral + seção argus), de um caderno só', 'quem é quem na mesa' in pede_stella._ficha() and 'Você é o Argus, o fiscal' in pede_stella._ficha() and not os.path.exists(os.path.join(R, 'robos', 'argus', 'identidade', 'CADERNO-ARGUS.md')))
try:
    open(CAD, 'a', encoding='utf-8').write('\n### Lição: o filtro zebrado de prova\n- LIÇÃO-DE-PROVA-123\n')
    ok('lição nova vale na próxima resposta (sem religar)', 'LIÇÃO-DE-PROVA-123' in pede_stella._ficha('Argus, olha o filtro zebrado'))
    ok('lição que não tem a ver com a mensagem não vai (o cérebro pequeno não se afoga)', 'LIÇÃO-DE-PROVA-123' not in pede_stella._ficha('Argus, abre o Câmbio'))
finally: open(CAD, 'w', encoding='utf-8').write(orig)
# 09/12: o código NOVO do cérebro vale na próxima resposta, sem religar (o Argus seguia com o módulo velho depois do conserto)
import importlib
_gm, _rl, REC = os.path.getmtime, importlib.reload, []
_conv = pede_stella.conversa; pede_stella.conversa = lambda *a, **k: {'texto': 'ok'}
importlib.reload = lambda m: (REC.append(m.__name__), m)[1]
try:
    os.path.getmtime = lambda f: 100.0; vigia.pensa_argus('oi', None, [], [])
    vigia.pensa_argus('oi', None, [], []); sem = list(REC)
    os.path.getmtime = lambda f: 200.0; vigia.pensa_argus('oi', None, [], [])
    ok('o arquivo do cérebro mudou → recarrega antes da próxima resposta (e só então)', sem == [] and REC == ['pede_stella'], str(REC))
finally: os.path.getmtime, importlib.reload = _gm, _rl; pede_stella.conversa = _conv
print('RESULTADO: %d/%d' % (sum(T), len(T))); sys.exit(0 if all(T) else 1)
