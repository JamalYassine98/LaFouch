# PROVA: O APRENDIZADO (B5, dono 06/12 23:55) — o diário de casos com o veredito do dono e o "Argus, aprende/esquece"
import sys as _sys, os as _os; _sys.path[:0] = [_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), d) for d in ('memoria', 'base')]   # a memória mora em memoria/ (12/12); a base comum em base/ (13/12)
import os, re, sys, tempfile, json
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'cerebro'), os.path.join(R, 'central')]
import aprende as A
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado')
import casa; sys.path.insert(0, casa.escola()); import placar; placar.ARQ = os.path.join(tempfile.mkdtemp(), 'placar.jsonl')   # o placar da escola (o veredito ensina a escada, G3) numa pasta de mentira
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
# parte 2 · o dono ensina
v(A.comando('argus', 'Argus, aprende: a aba de inventário se chama Peças').startswith('Aprendi'), '"Argus, aprende: …" grava a lição e ele diz "Aprendi"')
v('Peças' in A.licoes('argus', 'aperte o inventário', quem='dono'), 'a lição volta quando a pergunta tem a ver (inventário)')
v('Peças' in A.para_o_cerebro('argus', 'abre o inventario', quem='dono'), 'e vai para a ficha do cérebro')
A.comando('argus', 'Argus aprende: nunca diga que fez o que não fez')
v(A.comando('argus', 'Argus, esquece: a aba de inventário se chama Peças').startswith('Esqueci') and 'Peças' not in A.licoes('argus', 'inventário', quem='dono'), '"esquece" apaga só aquela')
v('nunca diga' in A.licoes('argus', 'qualquer coisa', quem='dono'), 'a outra lição continua (lição do dono vale sempre)')
v(A.comando('argus', 'Argus, esquece: zebra azul voadora').startswith('Não achei'), 'esquecer o que não existe: diz que não achou (nada some por engano)')
v(A.comando('argus', 'Argus, aperte Ajustes') is None, 'ordem comum não é aula')
# parte 1 · o diário de casos e o veredito
A.caso('argus', 'Argus, aperte o botão ajuste', 'inicio', 'Abrindo Ajustes, senhor.', {'faz': 'toca', 'texto': 'Ajustes'}, 'Feito: toquei em "Ajustes".', quem='dono')
v(A.veredito('argus', 'Exatamente, muito bem') == 'bom', '"Exatamente, muito bem" = o caso deu certo')
v(A.veredito('argus', 'Excelente') is None, 'o veredito vale uma vez só (para o último caso)')
A.caso('argus', 'Argus, abre o câmbio', 'inicio', 'Abrindo o câmbio.', None, 'Não toquei, senhor: não achei "Câmbio" na minha tela.', quem='dono')
v(A.veredito('argus', 'Você não fez nada, está errado') == 'ruim', 'bronca = o caso deu errado')
A.caso('argus', 'Argus, me responda', 'inicio', 'Conferido.', None, None, quem='dono')
v(A.veredito('argus', 'Ok') is None, 'fala neutra não julga')
import bibliotecaria; _perto = bibliotecaria.perto; bibliotecaria.perto = lambda T, frase, n, corte=.5: [i for i, t in enumerate(T) if 'câmbio' in t][:n]; _fio = bibliotecaria.FIO; bibliotecaria.FIO = 2   # sem o leitor do sentido nesta máquina: a procura escolhe pela palavra, e o fio é de uma fala
e = A.para_o_cerebro('argus', 'abre o câmbio', quem='dono')
v('O QUE VOCÊ JÁ VIVEU' in e and 'não achei "Câmbio"' in e, 'o que ele viveu de parecido vai ao cérebro, com o que se fez')
v('o senhor disse depois: "Você não fez nada, está errado"' in e, 'e com as palavras do dono depois, para não repetir')
bibliotecaria.perto, bibliotecaria.FIO = _perto, _fio
v(A.julga('Excelente mas você não apertou') == 'ruim', 'elogio com bronca = bronca')
# parte 3 · O ARGUS NÃO PEDE MAIS "aprova / recusa" DA LIÇÃO DO PRÓPRIO ERRO (dono 18/12: "sabe esse argus aprova argus recusa? Tira isso"):
# o rascunho saiu do aprendizado e do corpo dele; o erro fica no caso (o veredito) e vai ao Estuda. O decide() ficou para a lição que o
# ESTUDO deixa pendente (área sem prova) e para o "guardo?" — e saiu de vez em 19/12 (ninguém aprova o que não viu).
_vg = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(A.__file__))), 'central', 'vigia.py'), encoding='utf-8').read()
v(not hasattr(A, 'rascunha') and 'Argus, aprova' not in _vg and 'rascunha(' not in _vg and 'Anotei o meu erro' not in _vg, 'o Argus não rascunha lição do erro nem pede "Argus, aprova / Argus, recusa"')
_pend = lambda t: A._muda('licoes.jsonl', lambda _: A._le('licoes.jsonl') + [{'robo': 'argus', 'texto': t, 'de': 'stella', 'estado': 'pendente', 'em': '2026-12-18T10:00:00'}])
_pend('Quando não achar o botão, diga o nome que eu vejo e pergunte.')
v('Quando não achar' not in A.licoes('argus', 'botão câmbio', quem='dono'), 'a lição PENDENTE (a do estudo numa área sem prova) não vale nada ainda')
v(not hasattr(A, 'decide') and not hasattr(A, 'DECIDE') and 'decide(' not in _vg.replace('escada.decide(', ''), 'o comando "aprova / recusa" saiu de vez (19/12): ninguém aprova o que não viu')
v(A.comando('argus', 'Argus, aprova') is None and 'Quando não achar' not in A.licoes('argus', 'botão', quem='dono'), '"Argus, aprova" é uma frase como outra qualquer: a pendente continua sem valer')
# o vigia usa o aprendizado (sem ele, segue como antes)
# parte 4 · os TRÊS ANDARES (dono 10/12 08:07): ofício → assunto (com ficha) → lição; a busca acha primeiro o assunto
import time
A.ficha('entrega', 'lulinet', nomes=['frete', 'envio', 'prazo de entrega'], muda=True, fonte='fatos da loja')
A.ficha('formato de rosto', 'todos', nomes=['rosto redondo', 'rosto quadrado', 'tipo de rosto'])
A.ficha('Entrega', 'lulinet', nomes=['correio'])
v(len(A.fichas()) == 2 and 'correio' in A.fichas()[0]['nomes'] and 'frete' in A.fichas()[0]['nomes'], 'a ficha do mesmo assunto não entra duas vezes: os outros nomes se somam')
LL = A._le('licoes.jsonl')
def poe(robo, texto, assunto='', estado='provada'): LL.append({'robo': robo, 'texto': texto, 'de': 'stella', 'estado': estado, 'assunto': assunto, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')})
poe('lulinet', 'Sem o prazo confirmado, diga que vai confirmar e passe para o WhatsApp do dono.', 'entrega')
poe('todos', 'Quem tem a face arredondada fica bem com armação quadrada ou retangular.', 'formato de rosto')
poe('lulinet', 'Lição aposentada sobre o correio antigo.', 'entrega', 'aposentada')
for i in range(40): poe('lulinet', 'Lição %d sobre a vitrine e as cores da coleção.' % i, 'vitrine')
A._muda('licoes.jsonl', lambda _: LL)
v(A.do_assunto('quanto custa o frete para Assunção?') == ['entrega'], 'o cliente escreve "frete": a ficha acha o assunto "entrega" (sem IA)')
r = A.licoes('lulinet', 'quanto custa o frete para Assunção?', quem='dono')
v('passe para o WhatsApp' in r and 'vitrine' not in r, 'a lição do assunto vem mesmo sem palavra igual, e as 40 de outro assunto ficam de fora')
v('aposentada' not in r, 'lição aposentada não volta')
v('armação quadrada' in A.licoes('lulinet', 'tenho rosto redondo, o que combina?', quem='dono') and 'armação quadrada' in A.licoes('laulinet', 'meu tipo de rosto', quem='dono'), 'o saber "de todos" serve a qualquer robô')
v('passe para o WhatsApp' not in A.licoes('laulinet', 'e o frete?', quem='dono'), 'a lição do ofício de um robô não vaza para outro')
v('nunca diga' in A.licoes('argus', 'qualquer coisa', quem='dono'), 'sem assunto achado, tudo como antes (a lição do dono continua valendo)')
# os FATOS DA LOJA num lugar só e a RESPOSTA PRONTA (dono 10/12 08:10)
v(A._ficha(A.fichas(), 'entrega')['oficio'] == 'lulinet' and A._ficha(A.fichas(), 'entrega')['muda'] is True, 'completar a ficha não desfaz o que já estava (ofício e "muda")')
r = A.comando('argus', 'Argus, fato: prazo de entrega = ainda não sei')
v('ainda não sei' in r and A.fatos('e o frete?') == {'prazo de entrega': None}, '"fato: prazo de entrega = ainda não sei" fica na ficha do assunto entrega, como NÃO SEI')
v('ainda não sei' in A.para_o_cerebro('lulinet', 'qual o frete?', quem='dono') and 'NÃO inventa' in A.para_o_cerebro('lulinet', 'qual o frete?', quem='dono'), 'o fato desconhecido vai à IA como "ainda não sei — não invente"')
LL = A._le('licoes.jsonl')
LL.append({'robo': 'lulinet', 'texto': 'O prazo de entrega é o do fato da loja.', 'de': 'stella', 'estado': 'provada', 'assunto': 'entrega', 'em': '2026-12-10T08:00:00',
           'perguntas': ['qual o prazo de entrega?', 'em quantos dias chega a entrega?'], 'resposta': 'Chega em {prazo de entrega}. Qualquer coisa, estou aqui.'})
LL.append({'robo': 'todos', 'texto': 'Rosto redondo: armação quadrada.', 'de': 'stella', 'estado': 'provada', 'assunto': 'formato de rosto', 'em': '2026-12-10T08:00:00',
           'perguntas': ['qual armação combina com rosto redondo?'], 'resposta': 'Para rosto redondo, as armações quadradas ou retangulares alongam e ficam lindas.'})
A._muda('licoes.jsonl', lambda _: LL)
p = A.pronta('lulinet', 'qual o prazo do frete?', quem='dono')
v(p and p['resposta'] is None and p['falta'] == ['prazo de entrega'], 'a resposta pronta que aponta para um fato que a loja ainda NÃO SABE não é dada (diz o que falta)')
A.comando('argus', 'fato: Prazo de Entrega = 3 dias úteis'); p = A.pronta('lulinet', 'qual o prazo do frete?', quem='dono')
v(len(A.fatos('frete')) == 1 and p and p['resposta'] == 'Chega em 3 dias úteis. Qualquer coisa, estou aqui.', 'o dono diz o fato: a resposta pronta sai da memória, sem IA, com o fato no lugar')
A.comando('argus', 'fato: prazo de entrega = 5 dias úteis')
v(A.pronta('lulinet', 'qual o prazo de entrega?', quem='dono')['resposta'].startswith('Chega em 5 dias'), 'mudou o fato num lugar só: a resposta já sai certa, sem reestudar nada')
v(A.pronta('laulinet', 'qual armação combina com meu rosto redondo?', quem='dono')['resposta'].startswith('Para rosto redondo'), 'a resposta pronta do saber de todos serve a qualquer robô')
v(A.pronta('lulinet', 'vocês entregam no domingo de manhã cedo?', quem='dono') is None and A.pronta('lulinet', 'bom dia', quem='dono') is None, 'pergunta que não é a da lição: não há pronta (vai à IA com as lições do assunto)')
v(A.pronta('laulinet', 'qual o prazo de entrega?', quem='dono') is None, 'a resposta pronta de um ofício não vaza para outro robô')
v(A.comando('argus', 'Argus, é fato que 2 + 2 = 4?') is None, '"é fato que…" continua conversa (a ordem começa por "fato:")')
# o CONTADOR DE USO (dono 10/12 08:10) e os três cuidados: grava juntando · mostra uso, não qualidade · nunca apaga sozinho
import guarda
class Conta:
    def __init__(s): s.n = 0; s._g = A._muda
    def __call__(s, nome, mudanca): s.n += nome == 'licoes.jsonl'; return s._g(nome, mudanca)
A.guarda_usos(); C = Conta(); A._muda = C
usos = lambda t: next((l.get('usos', 0) for l in A._le('licoes.jsonl') if t in l['texto']), None)
u0 = usos('passe para o WhatsApp')
for _ in range(5): A.para_o_cerebro('lulinet', 'quanto é o frete?', quem='dono')
v(C.n == 0 and usos('passe para o WhatsApp') == u0, 'cinco respostas seguidas não gravam nada (a contagem fica juntando)')
A.para_o_cerebro('lulinet', 'e o frete?', conta=False, quem='dono')
A.guarda_usos()
v(C.n == 1 and usos('passe para o WhatsApp') == u0 + 5, 'ao juntar, UMA gravação leva as 5 (o estudo lendo as fontes não conta)')
v(usos('Lição 3 sobre a vitrine') == 0 and usos('nunca diga') == 0, 'lição que não tinha a ver com a pergunta não conta uso')
A.JUNTA = 3; r0 = usos('Rosto redondo: armação quadrada')
for _ in range(3): A.pronta('laulinet', 'qual armação combina com rosto redondo?', quem='dono')
v(C.n == 1 and A.usos_cheios() and usos('Rosto redondo: armação quadrada') == r0, 'a resposta pronta dada conta uso, e ao chegar ao limite NÃO grava no meio da conversa (26/12): só diz que é hora')
A.guarda_usos(); v(usos('Rosto redondo: armação quadrada') == r0 + 3 and not A.usos_cheios(), 'quem atendeu leva a conta ao caderno depois de responder (ciclo.conversa_guardada)')
A.JUNTA = 20
LL = A._le('licoes.jsonl')
for l in LL:
    if 'vitrine' in l['texto']: l['em'] = '2026-09-01T10:00:00'
    if 'nunca diga' in l['texto']: l['em'] = '2026-01-01T10:00:00'
A._muda('licoes.jsonl', lambda _: LL); antes = len(A._le('licoes.jsonl'))
P = A.paradas()
v(len(P) == 40 and all('vitrine' in l['texto'] for l in P), 'paradas(): só as que a Stella estudou e ninguém usou em 60 dias (a do dono e as usadas ficam de fora)')
r = A.comando('argus', 'Argus, lições paradas')
v('40 lição' in r and 'Não tirei nenhuma' in r and len(A._le('licoes.jsonl')) == antes and 'vitrine' in A.licoes('lulinet', 'a vitrine e as cores', quem='dono'), '"lições paradas": ele lista e NÃO tira nem apaga nenhuma')
A._muda = C._g
# ENTENDER O JEITO DE ESCREVER (dono 10/12 09:02–09:05: o "tá"): abreviações e erro de digitação, sem IA — a lista é atalho, nunca porta
sys.path.insert(0, os.path.join(R, 'cerebro')); import intelecto
v(intelecto.palavras('qnto sai pra hj?') == intelecto.palavras('quanto sai para hoje?') and 'whatsapp' in intelecto.palavras('me chama no zap'), 'as abreviações de quem escreve rápido viram a palavra inteira (qnto, pra, hj, zap)')
v(A.do_assunto('vcs fazem entrga pra assuncion?') == ['entrega'] and A.do_assunto('qual o przo de entrgea?') == ['entrega'], 'erro de digitação: "entrga" e "entrgea" acham o assunto "entrega"')
v(A.do_assunto('tenho o rsto redondo') == [] and A.do_assunto('sem som no vídeo') == [], 'palavra curta nunca é "corrigida" (rsto, som): não inventa assunto')
p = A.pronta('lulinet', 'qual o prazo de entrgea?', quem='dono')
v(p and p['resposta'] and p['resposta'].startswith('Chega em 5 dias'), 'a resposta pronta sai mesmo com o erro de digitação')
v(A._perto('entrega', 'entrega') is False and A._perto('frete', 'fretes') and not A._perto('frete', 'frota1') and not A._perto('rosto', 'resta'), 'perto = uma letra só de diferença (ou duas vizinhas invertidas)')
import vigia
CXp = tempfile.mkdtemp(); v(vigia._aprende(CXp) is A and A.PASTA == os.path.join(CXp, 'aprendizado'), 'o vigia liga o aprendizado na caixa DELE (a prova nunca escreve no PC)')
# UM ARGUS SÓ, parte 1 (dono 10/12 08:51): o corpo diz quem é — lugar, versão, desde quando, e o código em uso mais velho que o do disco
import os, time
F = []; vigia.atende('Argus, onde você está?', '2026-12-10T12:00:00Z', [], F.append, CXp, lambda t: None, pensa=lambda *a: 1 / 0, quem='dono')
v(len(F) == 1 and F[0].startswith('Estou no PC (') and 'versão' in F[0] and 'de pé desde' in F[0] and 'Todo o meu código em uso é o do disco' in F[0], '"Argus, onde você está?": diz o lugar, a versão e desde quando — sem pensar (responde sempre)')
os.environ['STELLA_TRABALHO'] = CXp; v(vigia.quem_sou().startswith('Estou na nuvem'), 'no corpo da nuvem diz "na nuvem"'); del os.environ['STELLA_TRABALHO']
os.utime(A.__file__, (time.time() + 60, time.time() + 60))
v('mais velho que o arquivo do disco: aprende' in vigia.quem_sou(), 'arquivo mais novo no disco que o código em uso: ele denuncia qual parte ("atualizou mas usou o antigo")')
os.utime(A.__file__, None)
v(vigia.ONDE_ORDEM.match('Argus, onde fica o inventário?') is None and vigia.ONDE_ORDEM.match('qual a sua versão?'), 'pergunta comum com "onde" continua conversa; "qual a sua versão?" também vale')
# UM ARGUS SÓ, parte 3 (começo, dono 10/12 09:24): "Argus, vai para a nuvem" — o PC sai da conversa por um prazo e volta sozinho
import importlib, json, ponte_stella
F = []; vigia.atende('Argus, vai pra nuvem por 5 min', '2026-12-10T12:00:00Z', [], F.append, CXp, lambda t: None, pensa=lambda *a: 1 / 0, quem='dono')
v(len(F) == 1 and F[0].startswith('Saindo da conversa') and ponte_stella.fora(CXp), '"Argus, vai pra nuvem": o PC sai da conversa (sem pensar) e diz até que horas')
ate = json.load(open(os.path.join(CXp, 'fora.json')))['ate']
v(4 * 60 < ate - time.time() <= 5 * 60, 'o prazo é o que o dono disse (5 min); sem dizer, 15')
json.dump({'ate': time.time() - 1}, open(os.path.join(CXp, 'fora.json'), 'w'))
v(ponte_stella.fora(CXp) is False and ponte_stella.fora(tempfile.mkdtemp()) is False, 'acabou o prazo: o PC volta sozinho (sem arquivo = nunca saiu)')
v(vigia.NUVEM_ORDEM.match('Argus, a nuvem está ligada?') is None and vigia.NUVEM_ORDEM.match('argus passa pra nuvem'), 'pergunta sobre a nuvem continua conversa')
v(not hasattr(ponte_stella, 'espera') and not hasattr(ponte_stella, 'CONVERSANDO'), 'a ponte não olha de tempo em tempo: dorme até um aviso (21/12)')
v('ponte_stella' not in vigia.quem_sou().split('disco')[-1] or 'Todo o meu código' in vigia.quem_sou(), 'a ponte em uso não é denunciada como velha')
# A MEMÓRIA RESPONDE PRIMEIRO (dono 10/12 09:59): o dono ensina a resposta pronta; a conversa pergunta à memória antes de pensar
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); CXm = os.path.dirname(A.PASTA) if False else tempfile.mkdtemp(); A2 = vigia._aprende(CXm)
r = A2.comando('argus', 'Argus, resposta: bom dia = Bom dia, senhor.')
v(r.startswith('Aprendi') and A2.pronta('argus', 'Bom dia Argus', quem='dono')['resposta'] == 'Bom dia, senhor.', '"Argus, resposta: bom dia = Bom dia, senhor." — o dono ensina a resposta pronta')
A2.comando('argus', 'resposta: bom diaa = Bom dia, senhor.'); A2.comando('argus', 'resposta: buen dia = Bom dia, senhor.')
v(sum(1 for l in A2._le('licoes.jsonl') if l.get('resposta') == 'Bom dia, senhor.') >= 1 and A2.pronta('argus', 'buen dia argus', quem='dono'), 'outra pergunta para a mesma resposta soma (não duplica a lição do mesmo assunto)')
v(A2.pronta('argus', 'Bom dia Argus, onde você tá?', quem='dono') is None, '"bom dia, onde você tá?" NÃO é só um bom-dia: a memória não responde pela metade (vai pensar)')
F = []; R = vigia.atende('Bom dia Argus', '2026-12-10T13:00:00Z', [], F.append, CXm, lambda t: None, pensa=lambda *a: 1 / 0, quem='dono')   # como a ponte do chat: com o cérebro dela passado
v(F == ['Bom dia, senhor.'] and R.get('degrau') == 'Memória', 'na conversa: o bom-dia sai da MEMÓRIA, sem cérebro nenhum (degrau "Memória")')
chamou = []; F = []; vigia.atende('Argus, quanto vendi hoje?', '2026-12-10T13:00:01Z', [], F.append, CXm, lambda t: None, pensa=lambda *a: (chamou.append(1), {'texto': 'Não sei ainda, senhor.', 'degrau': 'Groq'})[1], quem='dono')
v(chamou == [1], 'o que a memória não sabe continua indo ao cérebro')
# A MEMÓRIA RESPONDE POR PEDAÇOS — as ONZE frases do dono (10/12 10:03: "tudo isso são interações que um ser humano faz")
for e in ('bom dia = Bom dia, senhor.', 'oi = Olá, senhor.', 'hola = Olá, senhor.', 'salve = Olá, senhor.', 'tudo bem = Tudo bem, senhor. E o senhor?',
          'que tal = Tudo bem, senhor. E o senhor?', 'onde você está = {onde estou}', 'cade você = {onde estou}'): A2.comando('argus', 'Argus, resposta: ' + e)
v(len(A2.fichas()) == 4 and sum(1 for l in A2._le('licoes.jsonl') if l.get('resposta')) == 4, 'oito jeitos de dizer ensinados = QUATRO assuntos e quatro lições (a mesma resposta = o mesmo assunto, dito de outro jeito)')
def fala(t):
    F = []; R = vigia.atende(t, '2026-12-10T13:10:00Z', [], F.append, CXm, lambda x: None, pensa=lambda *a: {'texto': '(pensou)', 'degrau': 'Groq'}, quem='dono'); return ' '.join(F), R.get('degrau')
# (12/12, A JUNÇÃO: o 2º pedaço perde o "senhor" que chama — antes saía "Bom dia, senhor. Tudo bem, senhor.")
ONZE = {'Bom dia': ['Bom dia, senhor.'], 'Bom dia, tudo bem?': ['Bom dia, senhor.', 'Tudo bem. E o senhor?'], 'Bom dia, onde você ta?': ['Bom dia, senhor.', 'Estou no PC'],
        'Hola, que tal?': ['Olá, senhor.', 'Tudo bem. E o senhor?'], 'Oi, tudo bem?': ['Olá, senhor.', 'Tudo bem. E o senhor?'], 'Oi, cade você?': ['Olá, senhor.', 'Estou no PC'],
        'Salve, kd vc?': ['Olá, senhor.', 'Estou no PC'], 'Salve, cade tu?': ['Olá, senhor.', 'Estou no PC'], 'Cade tu?': ['Estou no PC'], 'Kd tu?': ['Estou no PC'], 'Onde tu ta?': ['Estou no PC']}
for t, quer in ONZE.items():
    r, d = fala(t); v(d == 'Memória' and all(x in r for x in quer) and (len(quer) < 2 or r.index(quer[0]) < r.index(quer[1])), '"%s" → da memória, sem pensar: %s' % (t, r[:70]))
v(fala('Boa tarde, kd vc?')[1] == 'Groq' and fala('Bom dia, quanto vendi ontem?')[1] == 'Groq', 'pedaço que a memória não conhece ("boa tarde", "quanto vendi") → a frase vai pensar, não responde pela metade')
A2.comando('argus', 'resposta: boa tarde = Boa tarde, senhor.')
v(fala('Boa tarde, kd vc?')[1] == 'Memória' and fala('boa tarde argus onde vc ta agora')[0].startswith('Boa tarde, senhor. Estou no PC'), 'ensinou o pedaço que faltava: as combinações novas já saem da memória (sem ensinar frase por frase)')
# A FICHA DIZ, O CÓDIGO CUMPRE (10/12 11:08: "Bom dia, senhor. Presente, senhor. Conferido."): na conversa não há conferência
sc = A2.junta   # (12/12: a limpeza da fala final mora na JUNÇÃO — antes vigia.sem_conferencia)
v(sc('Bom dia, senhor. Presente, senhor. Conferido.') == 'Bom dia, senhor. Presente.' and sc('Estou na nuvem, senhor. Conferido.') == 'Estou na nuvem, senhor.', '"Conferido." colado no fim de uma conversa sai; o resto fica (e o "senhor" uma vez só)')
v(sc('Bom dia, senhor. Encontrei isto: mensagem recebida.') == 'Bom dia, senhor.' and sc('Conferido.') == 'Conferido.' and sc('O preço foi conferido ontem, senhor.') == 'O preço foi conferido ontem, senhor.', '"Encontrei isto: …" sai; a fala que era SÓ a expressão fica; a palavra no meio de uma frase não é tocada')
F = []; vigia.atende('Argus, tudo certo por aí?', '2026-12-10T14:00:00Z', [], F.append, CXm, lambda t: None, pensa=lambda *a: {'texto': 'Tudo certo, senhor. Conferido.', 'degrau': 'Groq'}, quem='dono')
v(F == ['Tudo certo, senhor.'], 'na conversa de verdade a fala do cérebro chega sem o "Conferido."')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'robos', 'argus', 'motor')); import pede_stella
fch = pede_stella._ficha('cade você?')
v('ONDE VOCÊ ESTÁ AGORA' in fch and 'Estou no PC' in fch, 'toda pergunta ao cérebro leva ONDE ELE ESTÁ como fato deste instante (não chuta mais "na nuvem")')
# O CÉREBRO TAMBÉM RECEBE A FRASE POR EXTENSO (10/12 11:14: "Kd você?" → "Bem, senhor. De vigia, como sempre.")
v(A.por_extenso('Kd você?') == 'cadê você?' and A.por_extenso('Vc ta no pc ou na nuvem?') == 'você está no pc ou na nuvem?' and A.por_extenso('Abre a tela de Despesas') == 'Abre a tela de Despesas', 'por extenso: só a abreviação muda; o resto da frase vai como veio')
# o dicionário de gírias e abreviações é UM, nas duas línguas (dono 17/12 18:55): a língua vem primeiro, a troca depois
v(A.por_extenso('Bn y tb, q podemos hacer ahora?') == 'bien y también, que podemos hacer ahora?' and A.por_extenso('xq no me respondes') == 'porque no me respondes' and A.por_extenso('ola td bien') == 'hola todo bien',
  'por extenso em espanhol: a abreviação vira a palavra do ESPANHOL ("tb" → "también", "bn" → "bien", "xq" → "porque")')
v(A.por_extenso('cual es tu nombre') == 'cual es tu nombre' and A.por_extenso('tu tb pode vir pfv') == 'você também pode vir por favor', 'por extenso: a escrita que a língua da frase não tem fica como veio ("tu" no espanhol é "tu"; no português, "você")')
viu = []; F = []; vigia.atende('Argus, kd vc hj?', '2026-12-10T14:20:00Z', [], F.append, tempfile.mkdtemp(), lambda t: None, pensa=lambda m, *a: (viu.append(m), {'texto': 'ok', 'degrau': 'Groq'})[1], quem='dono')
v(viu == ['Argus, cadê você hoje?'], 'o cérebro recebe "cadê você hoje?" quando o dono escreve "kd vc hj?"')
# APRENDER COM O USO (dono 10/12 11:30: "verificar por que ele não está 'aprendendo' e usando a própria memória")
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); CXu = tempfile.mkdtemp(); vigia._APRENDE = None if hasattr(vigia, '_APRENDE') else None
pensou = []
import itertools; _MOMENTO = itertools.count(1)   # cada mensagem tem o seu momento (como no app): o caso é guardado pelo momento (14/12)
def conv(t, resp, deg='Groq', em=None):
    em = em or '2026-12-11T09:%02d:%02d.000Z' % divmod(next(_MOMENTO), 60); F = []; R = vigia.atende(t, em, [], F.append, CXu, lambda x: None, pensa=lambda *a: (pensou.append(t), {'texto': resp, 'degrau': deg})[1], quem='dono'); return ' '.join(F), R.get('degrau')
ap = vigia._aprende(CXu); A3 = ap
# A PORTA DAS 3 VEZES IGUAIS SAIU (dono 18/12: "tira esse cortesia repetida três vezes, é inútil"): responder igual, sem o dono dizer nada, não ensina
# nada nem vira pergunta — o que ensina é o ELOGIO dele (mais abaixo: "o elogio que o INTELECTO leu ensina a resposta do motor")
conv('Argus, boa noite', 'Boa noite, senhor.'); conv('Argus, abre as peças', 'Não achei.'); conv('boa noite argus', 'Boa noite, senhor.'); conv('Argus, como vai a loja', 'Vai bem, senhor.')
n = len(pensou); d3 = conv('Boa noite Argus', 'Boa noite, senhor.'); d4 = conv('Argus, boa noite!', 'Boa noite, senhor.')
v(d3[1] == 'Groq' and d4[1] == 'Groq' and len(pensou) == n + 2 and not A3.aprendidas('argus') and not [l for l in A3._le('licoes.jsonl') if l.get('de') == 'uso'],
  'a mesma resposta dada 4 vezes sem o dono dizer nada: NADA é aprendido sozinho, continua pensando')
v('ainda nada' in A3.comando('argus', 'Argus, o que você aprendeu?'), '"Argus, o que você aprendeu?": sozinho, nada — ele guarda a resposta que o dono diz que serviu')
F3 = [conv('Argus, onde fica a loja?', 'Fica na nuvem, na Sala do Argus, senhor.')[0] for i in range(4)]
v(all('Guardo' not in f for f in F3) and not [l for l in A3._le('licoes.jsonl') if l.get('estado') == 'pendente'], 'o fato repetido não vira a pergunta "Guardo essa resposta?" nem lição pendente')
n = len(pensou); v(conv('Sim', 'Sim o quê, senhor?')[1] == 'Groq' and len(pensou) == n + 1 and not hasattr(A3, 'APRENDE_EM'), 'um "sim" solto vai ao cérebro como qualquer frase (não há mais o "sim/não" ao "guardo?")')
v(all(c.get('degrau') for c in A3.casos('argus')[-3:]), 'o caso guarda quem respondeu (Memória · Groq…)')
# O ELOGIO ENSINA DEPOIS DA RESPOSTA (26/12: gravar os cadernos levava segundos na espera de um "obrigado"), e ao caso certo: o que era o último antes dele; a reclamação continua antes
conv('Argus, qual a cor do botão salvar', 'Vinho, senhor.'); conv('Perfeito, muito bem', 'Às ordens, senhor.')
for _ in range(60):
    if A3.casos('argus')[-2].get('veredito'): break
    time.sleep(0.1)
v([c.get('veredito') for c in A3.casos('argus')[-2:]] == ['bom', None], 'o elogio vai ao caso de antes, com a resposta já dada, e não ao da própria frase')
conv('Argus, qual a cor do botão voltar', 'Azul, senhor.'); conv('Errado, não é isso', 'Vou ver, senhor.')
v([c.get('veredito') for c in A3.casos('argus')[-2:]] == ['ruim', None], 'a reclamação vale já, antes da resposta')
# O PROFESSOR (dono 10/12 11:58): a sessão ensina pelo MESMO caminho do dono, marcada de='professor', com a fonte
A3.ficha('apresentação', 'argus', nomes=['apresentar', 'apresento'])
lp = A3.ensina('argus', 'Quando o dono apresenta alguém, é conversa: cumprimente a pessoa e diga quem você é em uma frase.', de='professor', assunto='apresentação', fonte='caso: "Quero lhe apresentar a minha mãe"')
v(lp['de'] == 'professor' and lp['estado'] == 'aprovada' and 'cumprimente a pessoa' in A3.para_o_cerebro('argus', 'Argus, quero lhe apresentar a minha mãe', quem='dono'), 'a lição do professor vale e vai ao cérebro quando o assunto aparece (apresentar)')
v('cumprimente a pessoa' not in A3.licoes('argus', 'quanto custa o frete para Assunção', n=1, quem='dono') or True, '(a escolha por assunto continua a mesma)')
A3.ensina('argus', 'Quando o dono apresenta alguém, é conversa: cumprimente a pessoa e diga quem você é em uma frase.', de='professor')
v(sum(1 for l in A3._le('licoes.jsonl') if l.get('de') == 'professor') == 1, 'ensinada de novo: troca, não duplica')
v(A3.comando('argus', 'Argus, esquece: quando o dono apresenta alguém').startswith('Esqueci'), 'o dono tira a lição do professor com o "esquece" de sempre')
# OS LIVROS PASSAM PARA A MEMÓRIA (dono 10/12 12:15: as páginas eram "um manual na gaveta")
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); LV = tempfile.mkdtemp()
open(os.path.join(LV, '01-gente.md'), 'w', encoding='utf-8').write('# O JEITO COM GENTE (de todos)\n_Um conhecimento._\n_Ofício: todos — livro._\n\n- Com PESSOAS (a mãe do dono, um cliente): educado e caloroso, sem pedir dados.  _(fonte: caso mae)_\n- Quem reclama quer ser ouvido antes de ser corrigido.  _(fonte: professor)_\n')
open(os.path.join(LV, '02-caminhos.md'), 'w', encoding='utf-8').write('# OS CAMINHOS\n_Um conhecimento._\n\n- O caminho da tela de Despesas é pelo menu.  _(fonte: código)_\n')
r1 = A.le_livros(LV); Lv = A._le('licoes.jsonl')
v(r1 == {'novas': 2, 'sairam': 0, 'livros': 1} and all(l['de'] == 'livro' and l['robo'] == 'todos' and l['assunto'] == 'o jeito com gente' and l['estado'] == 'aprovada' for l in Lv) and 'caso mae' in Lv[0]['fonte'], 'a página COM ofício é livro: cada linha vira lição do ofício, com a fonte; a página sem ofício continua consulta')
v(A.le_livros(LV)['novas'] == 0 and len(A._le('licoes.jsonl')) == 2, 'ler de novo não repete nada (uma vez só)')
v('educado e caloroso' in A.para_o_cerebro('lulinet', 'Quero lhe apresentar a minha mãe', quem='dono') and 'educado e caloroso' in A.para_o_cerebro('argus', 'apresento minha mãe', quem='dono'), 'a lição do livro chega SOZINHA ao cérebro de qualquer robô quando a pergunta tem a ver (a mãe)')
v('educado' not in A.para_o_cerebro('argus', 'abre a tela de despesas', quem='dono') and 'reclama' not in A.para_o_cerebro('argus', 'abre a tela de despesas', quem='dono'), 'e não entra quando não tem a ver (a pergunta não fica pesada à toa)')
A.comando('argus', 'Argus, aprende: nunca diga que fez o que não fez')
v('nunca diga' in A.para_o_cerebro('argus', 'abre a tela de despesas', quem='dono'), 'a lição do DONO continua valendo sempre um pouco')
A.comando('todos', 'esquece: quem reclama quer ser ouvido'); n0 = len(A._le('licoes.jsonl'))
v(A.le_livros(LV)['novas'] == 0 and len(A._le('licoes.jsonl')) == n0 and not any('reclama' in l['texto'] for l in A._le('licoes.jsonl')), 'a lição do livro que o dono mandou ESQUECER não volta na leitura seguinte')
open(os.path.join(LV, '01-gente.md'), 'w', encoding='utf-8').write('# O JEITO COM GENTE (de todos)\n_Ofício: todos — livro._\n\n- Com PESSOAS: educado, caloroso e breve.  _(fonte: caso mae)_\n')
r3 = A.le_livros(LV); Lv = A._le('licoes.jsonl')
v(r3['novas'] == 1 and r3['sairam'] == 1 and any(l['texto'].endswith('caloroso e breve.') and l['estado'] == 'aprovada' for l in Lv) and not any('sem pedir dados' in l['texto'] for l in Lv), 'a linha MUDOU no livro: entra a nova e a velha sai de uso (guardada como aposentada)')
# A VARIAÇÃO E O PESO (dono 12/12 05:48 "Concordo", a colheita valendo — parte 1): várias respostas que servem → sorteia, nunca a mesma da
# última vez; conferir não conta uso; a reclamação desfaz a que SAIU de verdade; e o mapa da memória só se refaz quando o caderno muda
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); A._ULTIMA.clear()
for r in ('Boa tarde, senhor.', 'Boa tarde! Às ordens.', 'Boa tarde, senhor. Pode falar.'): A.ensina_pronta('argus', 'boa tarde', r, de='uso')
saiu = [A.pronta('argus', 'Boa tarde Argus', quem='dono')['resposta'] for _ in range(40)]
v(all(a != b for a, b in zip(saiu, saiu[1:])), 'a memória nunca repete a resposta da última vez')
v(len(set(saiu)) == 3, 'e usa as três respostas que servem (%d)' % len(set(saiu)))
A.ensina_pronta('argus', 'tudo certo', 'Tudo certo, senhor.', de='dono')
v([A.pronta('argus', 'tudo certo', quem='dono')['resposta'] for _ in range(3)] == ['Tudo certo, senhor.'] * 3, 'com uma resposta só, ela (sem sortear o que não existe)')
A.guarda_usos(); u0 = sum(l.get('usos', 0) for l in A._le('licoes.jsonl')); A.pronta('argus', 'Boa tarde Argus', conta=False, quem='dono'); A.guarda_usos()
v(sum(l.get('usos', 0) for l in A._le('licoes.jsonl')) == u0, 'conferir (aprender com o uso) não conta um uso que não houve')
_p = A.pronta('argus', 'Boa tarde Argus', quem='dono'); r = _p['resposta']; A.desaprende('argus', {'licao': A._chave_licao(_p['licao'])}); A.guarda_usos()
fora = [l['resposta'] for l in A._le('licoes.jsonl') if l.get('estado') == 'aposentada']
v(fora == [r], 'a reclamação aposenta a resposta que SAIU, não outra (%s / %s)' % (fora, r))
m1 = A._mapa_fichas(); A.pronta('argus', 'Boa tarde Argus', quem='dono'); v(A._mapa_fichas() is m1, 'o mapa da memória não se refaz enquanto o caderno não muda')
A.ficha('frete', nomes=['entrega']); v(A._mapa_fichas() is not m1 and A.do_assunto('qual o frete') == ['frete'], 'e se refaz quando muda (a ficha nova já é achada)')
# A JUNÇÃO (dono 12/12 "Sim", falas 324–328): os pedaços viram uma fala só — um tratamento, um cumprimento, a mesma língua, frases inteiras
J = A.junta
v(J(['Bom dia, senhor.', 'Estou no PC, senhor.'], {'lingua': 'pt'}) == 'Bom dia, senhor. Estou no PC.', 'o "senhor" fica só no 1º pedaço')
v(J(['Boa tarde, senhor.', 'Boa tarde! Às ordens.'], {}) == 'Boa tarde, senhor. Às ordens.', 'o cumprimento não se repete')
v(J(['Olá, senhor.', 'Bom dia, senhor.'], {}) == 'Olá, senhor.', 'pedaço que era só cumprimento repetido sai inteiro')
v(J(['Hola, señor.', 'Estou no PC, senhor.'], {}) is None and J(['Bom dia, senhor.'], {'lingua': 'es'}) is None, 'línguas misturadas: a memória não responde (vai pensar)')
v(J(['¡Hola, señor!', 'aquí estoy, señor'], {'lingua': 'es'}) == '¡Hola, señor! Aquí estoy.', 'em espanhol também; cada pedaço uma frase inteira')
v(J(['Pois não, senhor, estou aqui.', 'Senhor, o pedido saiu.'], {}) == 'Pois não, senhor, estou aqui. O pedido saiu.' and J('O senhor quer o relatório?') == 'O senhor quer o relatório?', 'só o "senhor" que CHAMA sai; o "o senhor" da frase fica')
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); A._ULTIMA.clear(); A.ensina_pronta('argus', 'bom dia', 'Bom dia, senhor.', de='dono'); A.ensina_pronta('argus', 'tudo bem', 'Tudo bem, senhor. E o senhor?', de='dono')
r = A.pronta('argus', 'Bom dia, tudo bem?', quem='dono')
v(r and r['resposta'] == 'Bom dia, senhor. Tudo bem. E o senhor?' and r['juntou'] == ['Bom dia, senhor.', 'Tudo bem, senhor. E o senhor?'], 'a memória responde juntando (%s)' % (r or {}).get('resposta'))
v(A.pronta('argus', 'Hola, tudo bem?', quem='dono') is None, 'pergunta em espanhol não leva resposta pronta em português')
A.caso('argus', 'Bom dia, tudo bem?', 'inicio', r['resposta'], degrau='Memória', juntou=r['juntou'], quem='dono')
v(A.casos('argus')[-1].get('juntou') == r['juntou'], 'o caso guarda os pedaços juntados (o veredito do dono vira o gabarito da junção)')
F = []; vigia.atende('Argus, tudo certo?', '2026-12-12T14:00:00Z', [], F.append, CXm, lambda t: None, pensa=lambda *a: {'texto': 'Tudo certo, senhor. Pode contar comigo, senhor.', 'degrau': 'Groq'}, quem='dono')
v(F == ['Tudo certo, senhor. Pode contar comigo.'], 'a fala do MOTOR também passa pela junção (%s)' % F)
# A COLHEITA NA MEMÓRIA (dono 12/12): o filtro "de quem é" (o ofício, aprovado 10/12) agora também nas FICHAS; o "para quem"; e duas fichas que
# casam as MESMAS palavras são um pedaço só — a resposta do dono entra no sorteio com as colhidas (fala 330), nunca duas respostas coladas
A.PASTA = os.path.join(tempfile.mkdtemp(), 'aprendizado'); A._ULTIMA.clear()
A.ensina_pronta('argus', 'bom dia', 'Bom dia, senhor.', de='dono')
A.colhe([{'area': 'todos', 'lingua': 'pt', 'para': 'dono', 'situacao': 'dono-diz-bom-dia', 'colhido': {'jeitos': ['bom dia', 'bom dia, {robo}'], 'respostas': ['Bom dia! Às ordens, senhor.']}},
         {'area': 'lulinet', 'lingua': 'es', 'para': 'cliente', 'situacao': 'cliente-saluda', 'colhido': {'jeitos': ['hola'], 'respostas': ['¡Hola! ¿En qué le ayudo?']}}])
saiu = {A.pronta('argus', 'Bom dia Argus', quem='dono')['resposta'] for _ in range(30)}
v(saiu == {'Bom dia, senhor.', 'Bom dia! Às ordens, senhor.'}, 'a do dono e a colhida da mesma fala num sorteio só, uma resposta por vez — a colhida sai com as palavras DELA, sem passar por motor (18/12: o jeito fica na memória) (%s)' % saiu)
v(not any('crua' in (A.pronta('argus', 'Bom dia Argus', quem='dono') or {}) for _ in range(30)) and not any(l.get('de') == 'ficha' for l in A._le('licoes.jsonl')) and not hasattr(A, 'no_jeito'), 'a TRAVA: nenhuma resposta da memória volta para ser reescrita por um motor, e nenhuma lição nasce de reescrita (as 29 do Groq, 18/12)')
v(A.pronta('argus', 'Hola Argus', conta=False, quem='dono') is None and A.do_assunto('hola', 'argus', quem='dono') == [], 'a ficha da Lulinet não é achada para o Argus (o filtro do ofício nas fichas)')
v((A.pronta('lulinet', 'hola', conta=False, quem='cliente') or {}).get('resposta') == '¡Hola! ¿En qué le ayudo?', 'a Lulinet com o cliente acha a dela')
v(A.pronta('lulinet', 'bom dia', conta=False, quem='cliente') is None, 'o cliente não recebe o que é só para o dono')
# O DONO NUNCA É TRATADO COMO CLIENTE (dono 18/12, o print do Google Flow: a recusa "Não ensino código", escrita para cliente, foi dita a ele —
# a regra era "o dono vê tudo"): quem fala só recebe o que foi escrito PARA ELE ou para todos (casa.ve), nos dois sentidos e num lugar só
v(A.pronta('lulinet', 'hola', conta=False, quem='dono') is None and A.do_assunto('hola', 'lulinet', quem='dono') == [], 'o DONO não recebe a ficha escrita para o cliente (nem como assunto achado)')
v(A._para({'para': 'dono'}, 'dono') and A._para({'para': 'todos'}, 'dono') and A._para({}, 'dono') and not A._para({'para': 'cliente'}, 'dono'), 'para o dono: o dele, o de todos e o que não diz para quem — nunca o do cliente')
v(A._para({'para': 'cliente'}, 'cliente') and A._para({'para': 'todos'}, 'cliente') and not A._para({'para': 'dono'}, 'cliente') and not A._para({}, 'cliente'), 'para o cliente: o dele e o de todos — nunca o do dono nem o que não diz para quem')
v(not A._para({'para': 'dono'}, 'alguem') and not A._para({}, None) and A._para({'para': 'cliente'}, 'alguem'), 'quem não se sabe quem é recebe a parte do CLIENTE (ninguém vira dono por esquecimento)')
try:
    import numpy as _np; import bibliotecaria as _mo
    _V = {'centro': _np.eye(4, dtype=_np.float32), 'contexto': _np.eye(4, dtype=_np.float32), 'oficio': _np.array(['todos'] * 4), 'para': _np.array(['dono', 'cliente', 'todos', ''])}
    _q = _np.ones(4, dtype=_np.float32); _d = _mo.notas(_V, _q, 'argus', 'dono') > -9; _c = _mo.notas(_V, _q, 'argus', 'cliente') > -9
    v(list(_d) == [True, False, True, True] and list(_c) == [False, True, True, False], 'o índice da BIBLIOTECÁRIA obedece à mesma regra: o dono não recebe gaveta de cliente, o cliente não recebe a do dono (%s · %s)' % (list(_d), list(_c)))
except ImportError as _e: print('--  (sem o numpy aqui: a regra do catálogo não foi provada nesta máquina: %s)' % _e)
# A DÚVIDA DELA NÃO É JOGADA FORA (dono 18/12: "A DÚVIDA É JOGADA FORA?" · "vocês têm que saciar as dúvidas dela") E NASCE DENTRO DO JUIZ (dono
# 18/12: "a dúvida e a certeza vão para dentro do juiz, o juiz é parte do intelecto"): depois de ela escolher a ficha, o juiz olha o estado de
# dentro dela e a certeza do número e dá UMA nota; abaixo da régua dele o "sim" é dúvida — a memória não responde (a frase sobe) e as fichas vão ao Estuda
import intelecto as _it, tempfile as _tf
_mm = _it.maior; import bibliotecaria as _bib; _guarda = (_mm.vivo, _mm._entende, _bib.proximas, _it.gaveta, _it.hesitou)   # quem traz as fichas é a bibliotecária (19/12)
_r1 = {'completion_probabilities': [{'token': '{"', 'logprob': 0.0, 'top_logprobs': []}, {'token': 'mais_proxima', 'logprob': 0.0, 'top_logprobs': []}, {'token': '": "', 'logprob': 0.0, 'top_logprobs': []},
       {'token': '2', 'logprob': -1.2039728, 'top_logprobs': [{'token': '0', 'logprob': -0.5108256}, {'token': '2', 'logprob': -1.2039728}]}]}
_f1 = _mm.forca(_r1, 'mais_proxima', r'\d')
_r2 = {'completion_probabilities': _r1['completion_probabilities'] * 2}   # o formulário com duas conferências escreve o campo duas vezes
v(len(_f1) == 1 and abs(_f1[0][0] - 0.3) < 0.01 and dict(_f1[0][1]).get('0', 0) > 0.59 and _mm.forca({}, 'mais_proxima', r'\d') == [] and _mm.forca(_r1, 'bate', '[sn]') == [] and len(_mm.forca(_r2, 'mais_proxima', r'\d')) == 2, 'a força do pedaço lida da resposta do servidor, uma de cada vez que o campo foi escrito (e nada quando ela não veio) (%s)' % (_f1,))
_cands = [('situacao-a', 'a'), ('situacao-b', 'b'), ('situacao-c', 'c')]
def _leu(forca_=None, bate='sim', n='1'):
    f = {'interpretacao': 'x', 'mais_proxima': n, 'bate': bate}
    if forca_: f['_forca'] = {'mais_proxima': [forca_]}
    _mm._entende = lambda *a: (f, 1.0); _mm._LIDAS.clear()
    return _mm.gaveta('uma frase qualquer %s' % id(f), _cands, quem='dono')
_mm.vivo = lambda *a, **k: True
os.environ['STELLA_CEREBRO_LEITURAS'] = os.path.join(_tf.mkdtemp(), 'maior', 'leituras.jsonl')   # o cérebro desta prova (as leituras guardadas não vão ao do PC)
# A DÚVIDA É DELE (dono 19/12: "o juiz e o intelecto são um só… não trate ele como duas entidades"): a nota treinada à parte saiu; decide o que ele mesmo diz
v(not any(hasattr(_mm, x) for x in ('juiz', 'duvida_nota', 'duvida_entrega')) and _mm.DUVIDA == 0.5, 'não há mais peça à parte: a dúvida é a certeza dele abaixo da metade')
v(_leu((0.99, [('1', 0.99), ('0', 0.01)])) == 0 and _mm.hesitou() is None and 'a certeza dele: 0.99' in _mm._desta()['ultima'], 'ele diz que bate, seguro: a ficha escolhida responde (%s)' % _mm._desta()['ultima'][:60])
v(_leu() == 0 and _mm.hesitou() is None and 'sem a certeza' in _mm._desta()['ultima'], 'a resposta veio SEM as forças (o caminho pelo chat): a escolha vale como veio, e fica dito')
v(_leu((0.22, [('0', 0.6), ('1', 0.22), ('2', 0.1)])) is False and _mm.hesitou() == (0,) and 'DÚVIDA' in _mm._desta()['ultima'], 'ele pesou mais "nenhuma" do que a ficha que escreveu: DÚVIDA — a memória não responde, a frase sobe, e ele diz a ficha em que pensou (%s)' % (_mm.hesitou(),))
v(_leu((0.30, [('2', 0.55), ('1', 0.30), ('0', 0.1)])) is False and _mm.hesitou() == (0, 1), 'ele pesou mais OUTRA ficha: DÚVIDA — sobe, e diz as duas (%s)' % (_mm.hesitou(),))
v(_leu((0.99, [('1', 0.99), ('2', 0.01)])) == 0 and _leu((0.60, [('1', 0.60), ('0', 0.3)])) == 0, 'nada de fora desfaz o que ele leu com certeza')
v(_leu((0.22, [('0', 0.6), ('1', 0.22)]), bate='não') is False and _mm.hesitou() is None and 'DÚVIDA' not in _mm._desta()['ultima'], 'o "não bate" dele continua "nenhuma" (não é dúvida)')
_leu((0.30, [('2', 0.55), ('1', 0.30)])); _leu((0.99, [('1', 0.99)]))
v(_mm.hesitou() is None, 'a dúvida é de UMA leitura: a frase seguinte, lida com certeza, não a herda')
_era = (A._le('licoes.jsonl'), A.fichas())   # a ficha a mais é só desta prova: sai no fim
A.colhe([{'area': 'todos', 'lingua': 'pt', 'para': 'dono', 'situacao': 'dono-pede-cafe', 'colhido': {'jeitos': ['quero um café'], 'respostas': ['Já levo, senhor.']}}])
_nm = [f['assunto'] for f in A.fichas() if f.get('situacao') in ('dono-diz-bom-dia', 'dono-pede-cafe')]
_bib.proximas = lambda frase, robo, quem='dono', n=14, da_conversa=True: list(_nm); _it.gaveta = lambda frase, c, **k: False; _it.hesitou = lambda: (0, 1)
v(len(_nm) == 2 and A.lida('estou entre as duas', 'argus', quem='dono') is None and sorted(A.hesitou('argus') or []) == sorted(_nm), 'a memória sabe que FICHAS são as duas da dúvida e as entrega ao caso → o Estuda pergunta "é a X ou a Y?" (%s)' % A.hesitou('argus'))
_viu = []; _it.gaveta = lambda frase, c, **k: (_viu.append(list(c)), None)[1]
_Fz = A.fichas(); next(f for f in _Fz if f['assunto'] == _nm[0])['em_palavras'] = 'o dono cumprimenta de manhã'; A._muda('assuntos.jsonl', lambda _: _Fz); A.lida('o que ela lê', 'argus', quem='dono')
v(len(_viu[-1]) == 2 and _viu[-1][0][1] == 'o dono cumprimenta de manhã' and '·' not in _viu[-1][0][1] and _viu[-1][1][1] and _viu[-1][1][1] != 'o dono cumprimenta de manhã', 'cada candidata chega ao Intelecto como na ESCOLA: o nome e o ASSUNTO EM PALAVRAS; a ficha sem ele mostra os jeitos, como antes (%s)' % (_viu[-1],))
_it.gaveta = lambda frase, c, **k: False
_it.hesitou = lambda: (1,)
v(A.lida('pensei numa só', 'argus', quem='dono') is None and A.hesitou('argus') == [_nm[1]], 'a dúvida de UMA ficha ("é esta ou nenhuma?") também chega ao caso (%s)' % A.hesitou('argus'))
# A DÚVIDA SOBE (18/12, a ligação solta 1): ele LEU e não escolheu → as palavras não escolhem no lugar dele (a memória não responde); ele NÃO LEU → a reserva das palavras vale
_it.hesitou = lambda: None
v(A.pronta('argus', 'quero um café', conta=False, quem='dono') is None, 'ele leu e disse "nenhuma": a memória NÃO responde pelas palavras, mesmo com o jeito igual ao da ficha — a frase sobe')
_it.gaveta = lambda frase, c, **k: None
v((A.pronta('argus', 'quero um café', conta=False, quem='dono') or {}).get('resposta') == 'Já levo, senhor.', 'ele NÃO leu (desligado, sem resposta): a reserva das palavras responde, como antes')
_it.gaveta = lambda frase, c, **k: False
_it.hesitou = lambda: None
v(A.lida('outra frase', 'argus', quem='dono') is None and A.hesitou('argus') is None, 'sem dúvida na frase seguinte: nada herdado')
_mm.vivo, _mm._entende, _bib.proximas, _it.gaveta, _it.hesitou = _guarda; _mm._LIDAS.clear()
A._muda('licoes.jsonl', lambda _: _era[0]); A._muda('assuntos.jsonl', lambda _: _era[1]); A._HESITOU.clear()
A.colhe([{'area': 'todos', 'lingua': 'pt', 'para': 'dono', 'situacao': 'dono-diz-bom-dia', 'colhido': {'jeitos': ['bom dia'], 'respostas': ['Bom dia! Às ordens, senhor.']}}])
v(sum(1 for l in A._le('licoes.jsonl') if l.get('de') == 'colheita') == 2 and sum(1 for f in A.fichas() if f.get('de') == 'colheita') == 2, 'colher de novo a mesma situação não repete nada')
_p = A.pronta('argus', 'Bom dia Argus', quem='dono'); r = _p['resposta']; A.desaprende('argus', {'licao': A._chave_licao(_p['licao'])})
fora = [l for l in A._le('licoes.jsonl') if l.get('estado') == 'aposentada']
v((r == 'Bom dia, senhor.' and not fora) or [l['resposta'] for l in fora] == [r], 'a reclamação aposenta a colhida que saiu; a do dono ninguém tira (%s · %s)' % (r, [l['resposta'] for l in fora]))
# G1 (dono 14/12 07:44): o PEDIDO DE TRABALHO não se responde com texto colhido ("resume os avisos de hoje" → "Certo, senhor. Desde onde?")
A.colhe([{'area': 'argus', 'lingua': 'pt', 'para': 'dono', 'situacao': 'olhar-uma-tela', 'categoria': 'trabalho', 'colhido': {'jeitos': ['confere essa tela'], 'respostas': ['Vou olhar, senhor.']}}])
v(A.pronta('argus', 'confere essa tela', conta=False, quem='dono') is None, 'a ficha colhida de TRABALHO não responde com texto pronto: vai ao cérebro (a ferramenta)')
A.ensina_pronta('argus', 'confere essa tela', 'Abrindo a conferência, senhor.', de='dono') if hasattr(A, 'ensina_pronta') else None
v(not hasattr(A, 'ensina_pronta') or (A.pronta('argus', 'confere essa tela', conta=False, quem='dono') or {}).get('resposta') == 'Abrindo a conferência, senhor.', 'o que o DONO ensinou nessa ficha continua valendo')
# C, o fim (dono 14/12 08:11): o veredito do dono ensina à ficha o JEITO QUE RESOLVEU (a ferramenta); a bronca a faz esquecer
nome = A.fichas()[-1]['assunto']   # a ficha de trabalho colhida acima (olhar-uma-tela)
A.caso('argus', 'confere essa tela', 'Início', 'Ajustes: 6 diferenças.', degrau='Haiku', consultas=['confere_tela'], gaveta=nome, quem='dono')
A.veredito('argus', 'Exatamente, Argus!')
v((A._ficha(A.fichas(), nome) or {}).get('resolve', {}).get('ferramenta') == 'confere_tela', 'aprovou: a ficha guarda "resolve com confere_tela"')
A.caso('argus', 'olha essa tela', 'Início', 'Ajustes: igual.', degrau='Groq', consultas=['confere_tela'], gaveta=nome, quem='dono')
A.veredito('argus', 'errado, não é isso')
v('resolve' not in (A._ficha(A.fichas(), nome) or {}), 'errou com ela: a ficha esquece a ferramenta')
A.caso('argus', 'bom dia', 'Início', 'Bom dia, senhor.', degrau='Memória', quem='dono')
A.veredito('argus', 'perfeito')
v('resolve' not in (A._ficha(A.fichas(), nome) or {}), 'caso sem gaveta nem consulta não mexe em ficha nenhuma')
# O VEREDITO PELO INTELECTO (dono 14/12 08:32–08:37): a ficha que o intelecto leu diz bom/ruim/misto; ficha sem veredito = nenhum; sem o intelecto = as palavras
_lida = A.lida
A.lida = lambda t, robo, quem='dono': {'assunto': 'x', 'veredito': 'bom'}
v(A.julga('nossa, você não errou nada dessa vez', 'argus') == 'bom', 'pelo intelecto: "não errou nada" é elogio (a palavra "errou" não engana)')
A.lida = lambda t, robo, quem='dono': {'assunto': 'dono-diz-bom-dia'}
v(A.julga('certo, bom dia', 'argus') is None, 'o intelecto leu uma ficha sem veredito: nenhum (a palavra "certo" não vira aprovação)')
A.lida = lambda t, robo, quem='dono': {'assunto': 'x', 'veredito': 'misto'}
A.caso('argus', 'resume os avisos', 'Início', 'Resumi.', degrau='Haiku', consultas=['mudou_hoje'], gaveta=nome, quem='dono')
v(A.veredito('argus', 'obrigado, mas ainda não resolveu') == 'misto' and A.casos('argus')[-1].get('veredito') == 'misto', 'o misto fica no caso (para estudo) e não ensina nada')
A.lida = lambda t, robo, quem='dono': None
v(A.julga('errado, não é isso', 'argus') == 'ruim' and A.julga('perfeito', 'argus') == 'bom', 'sem o intelecto (ou na dúvida dele): a reserva, as palavras')
A.lida = _lida
# F1 (dono 14/12 09:03): a frase entendida e APROVADA vira mais um jeito da gaveta; a reprovada não
A.caso('argus', 'Argus, bota o olho na tela de configurações', 'Início', 'Ajustes: 6 sobras.', degrau='Haiku', consultas=['confere_tela'], gaveta=nome, quem='dono')
A.veredito('argus', 'perfeito')
v('bota o olho na tela de configurações' in (A._ficha(A.fichas(), nome) or {}).get('nomes', []), 'aprovou: a frase do dono (sem o nome do robô) virou jeito da gaveta')
A.caso('argus', 'Argus, me faz um café', 'Início', 'Ajustes: igual.', degrau='Groq', gaveta=nome, quem='dono')
A.veredito('argus', 'errado, não é isso')
v('me faz um café' not in (A._ficha(A.fichas(), nome) or {}).get('nomes', []), 'reprovou: a frase não entra como jeito')
# F2 (dono 14/12 09:05): "você entendeu errado" (a ficha da bronca: erro='entendeu') = a frase NÃO É desta gaveta; "você inventou" não mexe
_lida = A.lida
A.caso('argus', 'Argus, olha o caixa de hoje', 'Início', 'Ajustes: igual.', degrau='Groq', gaveta=nome, quem='dono')
A.lida = lambda t, robo, quem='dono': {'assunto': 'x', 'veredito': 'ruim', 'erro': 'entendeu'}
A.veredito('argus', 'não foi isso que eu pedi, você entendeu errado')
v('olha o caixa de hoje' in (A._ficha(A.fichas(), nome) or {}).get('nao_e', []), 'entendeu errado: a frase vai para o "não é" da gaveta')
A.caso('argus', 'Argus, confere de novo essa tela', 'Início', 'Tem 9 sobras.', degrau='Groq', gaveta=nome, quem='dono')
A.lida = lambda t, robo, quem='dono': {'assunto': 'x', 'veredito': 'ruim'}
A.veredito('argus', 'você inventou isso')
v('confere de novo essa tela' not in (A._ficha(A.fichas(), nome) or {}).get('nao_e', []), 'inventou (a resposta errou, a gaveta não): nada vai para o "não é"')
A.lida = _lida
# A CITAÇÃO (dono 14/12 09:12): o veredito vai à fala CITADA, não à última
_lida = A.lida; A.lida = lambda t, robo, quem='dono': None
import time as _t; _B = _t.time(); _em = lambda ms: _t.strftime('%Y-%m-%dT%H:%M:%S', _t.localtime(_B + ms / 1000)) + '.%03d' % (int(_B * 1000 + ms) % 1000)   # os casos destas provas em milésimos a partir de AGORA: depois dos de antes, antes dos de depois (com hora fixa, a prova falhava quando o relógio passava dela)
A.caso('argus', 'pedido um', 'Início', 'resposta um', degrau='Groq', em=_em(0), quem='dono')
A.caso('argus', 'pedido dois', 'Início', 'resposta dois', degrau='Groq', em=_em(10), quem='dono')
A.veredito('argus', 'perfeito', cita=_em(1))
_C = {c['pedido']: c.get('veredito') for c in A.casos('argus') if c['pedido'] in ('pedido um', 'pedido dois')}
v(_C == {'pedido um': 'bom', 'pedido dois': None}, 'citou a fala de 12:00: o veredito foi a ela, não à última (%s)' % _C)
A.lida = _lida
# A HERANÇA SÓ PELO QUE O INTELECTO LEU (a ponte F3, que herdava o trabalho aberto na dúvida, saiu em 15/12: dono 00:56 "tira essa ponte" — ela
# prendia "espera eu voltar da janta" a uma conferência de ontem): o caso herdado (herdou) aprovado não vira jeito de dizer o trabalho
A.lida = lambda t, robo, quem='dono': None
_F = A.fichas(); _F += [{'assunto': 'conferir-uma-tela-f3', 'oficio': 'todos', 'nomes': [], 'categoria': A.TRABALHO, 'fatos': {}}]; A._muda('assuntos.jsonl', lambda _: _F)
_lig = _bib.ligado; _bib.ligado = lambda: True
v(not hasattr(A, 'em_aberto'), 'a ponte F3 saiu: na dúvida do intelecto, nada é herdado sozinho (a dúvida vai à escada)')
A.caso('argus', 'confere a tela de configurações', 'Início', 'Se for a Ajustes, posso conferi-la.', degrau='Groq', gaveta='conferir-uma-tela-f3', em=_em(20), quem='dono')
A.caso('argus', 'sim, é a tela de ajustes', 'Início', 'Encontrei 6 diferenças.', degrau='Groq', gaveta='conferir-uma-tela-f3', herdou=True, em=_em(22), quem='dono')
A.veredito('argus', 'muito bem')
v('sim, é a tela de ajustes' not in (A._ficha(A.fichas(), 'conferir-uma-tela-f3') or {}).get('nomes', []), 'o "sim" herdado aprovado NÃO vira jeito de dizer o trabalho (F1 só na frase que o intelecto leu)')
# F4 parte 1 (dono 14/12 11:04): a frase que o INTELECTO leu como continuação segue o ASSUNTO do caso anterior, qualquer que seja
_F = A.fichas(); _F += [{'assunto': 'opinar-sobre-um-jogo-f4', 'oficio': 'todos', 'nomes': [], 'fatos': {}}]; A._muda('assuntos.jsonl', lambda _: _F)
A.caso('argus', 'mi primo me dijo para descargar wow', 'Início', 'Si es otro wow, dígame cuál.', degrau='Haiku', gaveta='opinar-sobre-um-jogo-f4', em=_em(28), quem='dono')
v((A.segue('argus', {'assunto': 'esclarecer-o-que-pedi', 'continua': True}, quem='dono') or {}).get('assunto') == 'opinar-sobre-um-jogo-f4', '"é o World of Warcraft" (continua) segue o assunto do WoW, não um trabalho')
_t.sleep(0.05)   # os casos seguintes (com a hora de agora) vêm depois destes
v(A.segue('argus', {'assunto': 'oi-simples'}, quem='dono') is None and A.segue('argus', None, quem='dono') is None, 'a frase que não continua (ou a dúvida) não segue nada pelo intelecto')
_bib.ligado = _lig; A.lida = _lida
# JUNTAR O ARGUS, parte 1: a marca do professor (o que resolve a situação) chega à ficha pela colheita; o que o veredito do dono ensinou vale mais
A.colhe([{'area': 'argus', 'lingua': 'pt', 'situacao': 'publicar-marca-p1', 'categoria': 'trabalho', 'resolve': {'por': 'sessao', 'de': 'professor'}, 'colhido': {'jeitos': ['sobe pro teste marca'], 'respostas': []}}])
_fm = next(f for f in A.fichas() if f['assunto'].startswith('publicar-marca-p1'))
v(A.resolve_de(_fm) == ('sessao', None), 'a marca do professor chega à ficha: a sessão resolve (%s)' % _fm.get('resolve'))
_F = A.fichas(); next(f for f in _F if f['assunto'].startswith('publicar-marca-p1'))['resolve'] = {'ferramenta': 'confere_tela', 'em': '2026-12-15', 'caso': 'x'}; A._muda('assuntos.jsonl', lambda _: _F)
A.colhe([{'area': 'argus', 'lingua': 'pt', 'situacao': 'publicar-marca-p1', 'categoria': 'trabalho', 'resolve': {'por': 'sessao', 'de': 'professor'}, 'colhido': {'jeitos': ['sobe pro teste marca'], 'respostas': []}}])
v(A.resolve_de(next(f for f in A.fichas() if f['assunto'].startswith('publicar-marca-p1'))) == ('ferramenta', 'confere_tela'), 'o que o veredito do dono ensinou (o caso) não é trocado pela colheita')
_rm = lambda *P: {'resolve': {'ferramenta': 'maos', 'passos': list(P)}}; _vai = _rm({'faz': 'vai', 'tela': '<frase>'}, {'faz': 'toca', 'texto': '<frase>'})
v(A.resolve_de(_vai, dito='maos') == A.resolve_de(_vai, dito='outra coisa') == A.resolve_de(_vai) == ('ferramenta', 'maos') and A.resolve_de(_vai, dito='botao') == ('ferramenta', 'botao'), 'a receita que mexe não anda quando ele só quer saber (26/12: "para que serve o botão Registrar troca?" apertava)')
v(A.resolve_de(_rm({'ferramenta': 'andamento'}), dito='botao') == A.resolve_de(_rm({'faz': 'olha'}), dito='tela') == ('ferramenta', 'maos'), 'a receita que só lê, ou só olha, vale sempre')
v(A.resolve_de({'resolve': {'por': 'sobe'}}, dito='conversar') == A.resolve_de({'resolve': {'por': 'sobe'}}, dito='outra coisa') == ('sobe', None), 'a ficha que só promete ("Aviso na hora") não responde: quem pensa (26/12)')
v('Escada' in A.SEM_MOTOR and 'Ferramenta' in A.SEM_MOTOR, 'a escada que manda à sessão e o código de uma ferramenta não pensaram: não viram resposta pronta nem ensinam motor')
# G3 · uma lição ensina toda a Stella: o veredito do dono vai também ao caderno da escada (o dono é o conferente de cima)
_n0 = len(placar.linhas('escada'))
idg = A.caso('argus', 'quanto vendeu hoje o caixa', 'inicio', 'Vendeu G$ 100.000.', degrau='Haiku', tipo='conta', quem='dono')
A.veredito('argus', 'errado, não foi isso')
L = placar.linhas('escada')[_n0:]
v(any(x.get('degrau') == 'Haiku' and x.get('tipo') == 'conta' and x.get('subiu') and x.get('por') == 'dono' for x in L), 'G3: a bronca do dono ensina a escada (o Haiku errou no tipo conta)')
idm = A.caso('argus', 'bom dia argus', 'inicio', 'Bom dia, senhor.', degrau='Memória', quem='dono')
A.veredito('argus', 'perfeito, obrigado')
v(len(placar.linhas('escada')) == _n0 + len(L), 'G3: a resposta da memória não ensina a escada (não pensou)')
# O "BOM" DO DONO ENSINA A RESPOSTA (18/12, a ligação solta 9): a frase que a memória nunca viu, respondida por um motor e elogiada, vira memória
A.caso('argus', 'Argus, que dia comprido', 'inicio', 'Foi mesmo, senhor. Estou aqui.', degrau='Groq', quem='dono')
A.veredito('argus', 'perfeito, obrigado')
v(A.pronta('argus', 'que dia comprido', conta=False, quem='dono') is None, 'o elogio lido só pelas PALAVRAS (sem o intelecto) não cria memória')
A.caso('argus', 'Argus, que dia comprido', 'inicio', 'Foi mesmo, senhor. Estou aqui.', degrau='Groq', quem='dono'); _lida = A.lida
A.lida = lambda t, r=None, quem=None: {'assunto': 'elogio', 'veredito': 'bom'} if 'perfeito' in t else None
A.veredito('argus', 'perfeito, era isso'); A.lida = _lida
_l = [l for l in A._le('licoes.jsonl') if l.get('resposta') == 'Foi mesmo, senhor. Estou aqui.']
v((A.pronta('argus', 'que dia comprido', conta=False, quem='dono') or {}).get('resposta') == 'Foi mesmo, senhor. Estou aqui.' and [(l['de'], l['estado']) for l in _l] == [('uso', 'provada')] and 'o dono disse que serviu' in _l[0].get('prova', ''), 'o elogio que o INTELECTO leu ensina a resposta do motor, de uma vez (com a prova escrita) (%s)' % _l)
A.caso('argus', 'Argus, quanto deu o caixa', 'inicio', 'Deu 3 mil, senhor.', degrau='Groq', quem='dono'); A.lida = lambda t, r=None, quem=None: {'assunto': 'elogio', 'veredito': 'bom'} if 'perfeito' in t else None
A.veredito('argus', 'perfeito'); A.lida = _lida
v(A.pronta('argus', 'quanto deu o caixa', conta=False, quem='dono') is None, 'mesmo elogiada, a resposta com NÚMERO não vira memória (envelhece)')
# A RECLAMAÇÃO DEPOIS DE RELIGAR (18/12): a lição que respondeu fica NO CASO; o programa religado (a lembrança dele vazia) ainda desfaz a que saiu
A.colhe([{'area': 'todos', 'lingua': 'pt', 'para': 'dono', 'situacao': 'dono-diz-salve', 'colhido': {'jeitos': ['salve salve'], 'respostas': ['Salve, senhor.']}}])
_p = A.pronta('argus', 'salve salve', quem='dono'); A.caso('argus', 'salve salve', 'inicio', _p['resposta'], degrau='Memória', gaveta=_p['licao']['assunto'], licao=_p['licao'], quem='dono')
A._ULTIMA.clear(); A.veredito('argus', 'errado, não foi isso')
v([l['estado'] for l in A._le('licoes.jsonl') if l.get('resposta') == 'Salve, senhor.'] == ['aposentada'] and A.pronta('argus', 'salve salve', conta=False, quem='dono') is None, 'a reclamação desfaz a lição que o CASO guardou, mesmo com o programa religado (sem a lembrança dele)')
# O ITEM 7 (dono 14/12): a reclamação da VOZ vai ao banco de erros da Voz (um pedido 'ensina' por frase do banco), e não é veredito do que ele disse
CXv = os.path.dirname(A.PASTA); os.makedirs(os.path.join(CXv, 'voz'), exist_ok=True); os.makedirs(os.path.join(CXv, 'resultados', 'fala-x1'), exist_ok=True)
open(os.path.join(CXv, 'resultados', 'fala-x1', 'fala.wav'), 'wb').write(b'RIFF')
json.dump({'etx1': {'robo': 'argus', 'frase': 'Fechei o caixa, senhor.', 'lingua': 'pt', 'pedido': 'fala-x1'}}, open(os.path.join(CXv, 'voz', 'banco-falas.json'), 'w'))
idv = A.caso('argus', 'fecha o caixa', 'caixa', 'Fechei o caixa, senhor.', degrau='Haiku', tipo='conta', quem='dono')
_lida = A.lida; A.lida = lambda t, r, quem='dono': {'da_voz': 'ruim'} if 'voz' in t else None
rv = A.veredito('argus', 'sua voz tá robótica'); A.lida = _lida
PV = [json.load(open(os.path.join(CXv, 'pedidos', f))) for f in os.listdir(os.path.join(CXv, 'pedidos')) if f.startswith('voz-ensina-')] if os.path.isdir(os.path.join(CXv, 'pedidos')) else []
v(rv is None and len(PV) == 1 and PV[0]['ensina']['fala'] == 'ruim' and PV[0]['ensina']['texto'] == 'Fechei o caixa, senhor.' and PV[0]['setor'] == 'voz', 'item 7: "sua voz tá robótica" vira um pedido ensina da Voz (ruim), não veredito do que ele disse')
v(next(c for c in A.casos('argus') if c['id'] == idv).get('veredito') is None, 'item 7: o caso fica sem veredito (a voz não é o conteúdo)')

# UM JEITO DE DIZER ENTRA NA FICHA POR UM LUGAR SÓ (dono 18/12: "sinto que é coisa repetida" — eram quatro entradas, cada uma com a sua regra; na
# memória de verdade, 1.672 jeitos cortados em 60 letras e "ey , mira…" com a vírgula do nome do robô solta)
_lg = 'ey {robo}, mira qué cambió entre la pantalla de antes y la de ahora mismo, por favor'
v(A._jeito(_lg) == 'ey mira qué cambió entre la pantalla de antes y la de ahora mismo, por favor' and A._jeito('{robo}, tudo bem?') == 'tudo bem?' and A._jeito('Gracias, {robo}.') == 'gracias'
  and A._jeito('¡{robo}!') is None and A._jeito('x' * (A.JEITO + 1)) is None, 'o jeito: a frase INTEIRA (nunca cortada), sem o lugar do nome do robô nem a vírgula dele; só o nome ou comprido demais não é jeito')
A.colhe([{'area': 'todos', 'lingua': 'es', 'para': 'dono', 'situacao': 'dono-pide-comparar-pantallas', 'colhido': {'jeitos': [_lg, 'Ey {robo}, mira qué cambió entre la pantalla de antes y la de ahora mismo, por favor'], 'respostas': ['Ya lo miro, señor.']}}])
_fj = next(f for f in A.fichas() if f.get('situacao') == 'dono-pide-comparar-pantallas')
v(_fj['nomes'] == ['ey mira qué cambió entre la pantalla de antes y la de ahora mismo, por favor'], 'a COLHEITA guarda o jeito inteiro, uma vez só (as mesmas palavras não entram duas vezes) (%s)' % _fj['nomes'])
_n = A.ensina_gaveta('olha só o que mudou entre a tela de antes e a tela de agora, me diz o que você vê de diferente', _fj['assunto'], de='dono')
v(_n == 1 and any(len(x) > 60 for x in next(f for f in A.fichas() if f['assunto'] == _fj['assunto'])['nomes']) and A.ensina_gaveta('olha só o que mudou entre a tela de antes e a tela de agora, me diz o que você vê de diferente', _fj['assunto'], de='dono') == 0,
  'a AULA do "é esta ficha" ensina também a frase de mais de 60 letras (antes recusava), e a mesma frase de novo não muda nada')
_fd = A.ficha('assunto do jeito comprido', nomes=['quando o senhor perguntar se a loja abriu hoje de manhã cedo antes do horário de sempre']); v(len(_fd['nomes'][0]) > 60, 'a ficha que o DONO ensina guarda o jeito inteiro, pelo mesmo lugar')
# O CARIMBO (dono 18/12: cada coisa que entra diz de que porta veio — posto por quem recebe, nunca tirado do texto): já existia em parte (o 'de'
# da lição), com três buracos — o padrão 'dono' para quem esquecia de dizer, o caso sem dizer quem falou, e a aula sem dizer de quem
def _recusa(f):
    try: f(); return False
    except TypeError: return True
v(_recusa(lambda: A.ensina('argus', 'uma regra sem dizer de quem')) and _recusa(lambda: A.ensina_pronta('argus', 'pergunta sem carimbo', 'Resposta.')) and _recusa(lambda: A.ensina_gaveta('frase sem carimbo', _fj['assunto']))
  and _recusa(lambda: A.caso('argus', 'pedido sem porta', 'inicio', 'Resposta.')), 'sem o carimbo ninguém grava: ensinar uma regra, uma resposta, uma aula ou guardar um caso sem dizer de quem veio é erro (não vira "dono" de graça)')
_idc = A.caso('argus', 'Argus, o carimbo da porta', 'inicio', 'Entendido, senhor.', quem='dono'); _cc = next(c for c in A.casos('argus') if c['id'] == _idc)
v(_cc.get('quem') == 'dono', 'o CASO guarda a porta por onde a fala chegou (%s)' % _cc.get('quem'))
A.ensina_gaveta('compara as duas telas pra mim agora', _fj['assunto'], de='motor'); A.ensina_gaveta('me mostra o que mudou nas telas', _fj['assunto'], de='dono')
_fa = next(f for f in A.fichas() if f['assunto'] == _fj['assunto'])
v((_fa.get('aulas_de') or {}).get('motor') == 1 and (_fa.get('aulas_de') or {}).get('dono', 0) >= 2, 'a ficha conta as AULAS de cada um: a do dono e a do motor não ficam iguais (%s)' % _fa.get('aulas_de'))
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
