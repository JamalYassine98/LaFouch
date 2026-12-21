# PROVA · O ARGUS CHAMA O OLHO (dono 08/12 18:17, na mesa: "Isso é o exemplo PERFEITO" — o Argus disse que a TRACO podia contar o mapa,
# mas que "ainda não chama as sessões"): quando falta um FATO do projeto, ele mesmo pede ao olho–PC da sessão certa, espera e fala na
# mesa o que ela achou, dizendo quem conferiu. Tudo de mentira (o cérebro, o PC e o resultado).
import os, sys, types, json, tempfile, threading, time
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); sys.path.insert(0, L + '/work/stella/robos/argus/motor')
import vigia as V, pede_stella as PS, escada
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
# 1 · o cérebro pede o olho: a conversa devolve o "chama" (só sessão conhecida, tarefa curta)
def com_resposta(j):
    PS.escada.soma = lambda q, **k: {'resposta': j, 'degrau': 'Groq', 'caminho': ['groq'], 'gasto': {}}
    return PS.conversa('Argus, quantas telas aprovadas tem o mapa?', lugar='reuniao')
_soma = escada.soma
r = com_resposta({'resposta': 'Vou pedir à TRACO, senhor; respondo assim que ela conferir.', 'certeza': 0.9, 'tipo': 'andamento',
                  'chama': {'sessao': 'traco', 'tarefa': 'contar as telas aprovadas no docs/APP-MAPA.md'}})
caso('o cérebro chamou a TRACO: a conversa devolve o pedido ao olho', r['chama'] == {'sessao': 'TRACO', 'tarefa': 'contar as telas aprovadas no docs/APP-MAPA.md'} and 'TRACO' in r['texto'], r)
r = com_resposta({'resposta': 'Vou pedir, senhor.', 'certeza': 0.9, 'chama': {'sessao': 'ROOT; rm -rf', 'tarefa': 'x'}})
caso('sessão desconhecida no "chama" é ignorada: nem o nome nem a tarefa dela vão ao PC (a promessa "vou pedir" leva só o pedido do DONO à sessão do Argus)', r['chama'] is None or (r['chama']['sessao'] == 'ARGUS' and 'rm -rf' not in str(r['chama']) and r['chama']['tarefa'] != 'x'), r)
r = com_resposta({'resposta': 'Bom dia, senhor.', 'certeza': 0.9})
caso('conversa comum: nenhum olho é chamado', r['chama'] is None)
r = com_resposta({'consulta': {'onde': 'confere_app', 'busca': 'a conferência inteligente do item 130'}})
caso('TODAS as ferramentas sempre com ele (dono 15/12): a que a sessão roda (conferir o app, o selo) ele pede na conversa e o pedido vai à sessão dele', (r['chama'] or {}).get('sessao') == 'ARGUS' and 'confere_app' in r['chama']['tarefa'] and 'quantas telas' in r['chama']['tarefa'], r['chama'])
from fonte import ferramentas as _F
caso('uma lista só: toda ferramenta tem para que serve e o comando da sessão; sem a função, quem roda é a sessão', all(len(f) == 3 and f[0] and f[2] for f in _F.FERRAMENTAS.values()) and _F.da_sessao('confere_app') and not _F.da_sessao('tela') and 'confere_app' in _F.lista())
r = com_resposta({'resposta': 'Conferido, senhor.', 'certeza': 0.9})
caso('disse "Conferido, senhor." sem nada ter rodado (o print do dono 15/12 12:41): o pedido vai à sessão do Argus e a fala não mente', (r['chama'] or {}).get('sessao') == 'ARGUS' and 'onferido' not in r['texto'], (r['chama'], r['texto']))
r = com_resposta({'resposta': 'Ainda não conferi, senhor. Vou pedir ao PC para verificar as sessões agora e respondo assim que ele conferir.', 'certeza': 0.8})
caso('prometeu pedir ao PC sem chamar ninguém: a promessa se CUMPRE — o pedido do dono vai à sessão do Argus (dono 15/12)', (r['chama'] or {}).get('sessao') == 'ARGUS' and 'não chamei' not in r['texto'], (r['chama'], r['texto']))
escada.soma = _soma
caso('a instrução do cérebro manda chamar sem perguntar (e diz quem cuida de quê)', 'NÃO pergunte se pode' in open(PS.__file__, encoding='utf-8').read())
# 2 · o vigia: pede ao Oficina, espera e fala o que a sessão achou
FALAS, PED = [], []
RES = {}
pede = lambda s, t, q: PED.append((s, t, q)) or 'traco-1208-190000-001'
res = lambda raiz, p: RES.get(p['id'])
th = threading.Thread(target=V.chama_olho, args=({'sessao': 'TRACO', 'tarefa': 'contar as telas'}, 'Argus, quantas telas?', FALAS.append),
                      kwargs=dict(log=lambda t: None, pede=pede, resultado=res, raiz='/x', espera=0.05, prazo=5)); th.start()
time.sleep(0.2); RES['traco-1208-190000-001'] = {'estado': 'rodando'}; time.sleep(0.2)
caso('o pedido foi ao olho–PC da TRACO, com a parte dele e a pergunta do dono, pedindo a linha "PARA O DONO"', PED and PED[0][0] == 'TRACO' and PED[0][2] == 'ARGUS'
     and 'quantas telas' in PED[0][1] and 'contar as telas' in PED[0][1] and 'PARA O DONO' in PED[0][1], PED)
caso('enquanto a sessão trabalha, o Argus não fala pela metade', FALAS == [], FALAS)
RES['traco-1208-190000-001'] = {'estado': 'pronto', 'resumo': 'Li o mapa.\n\nPARA O DONO: São 58 telas aprovadas (docs/APP-MAPA.md §2).'}
th.join(3)
caso('terminou: o Argus fala na mesa o que a TRACO achou, dizendo quem conferiu', FALAS == ['Senhor, o olho Traço terminou: São 58 telas aprovadas (docs/APP-MAPA.md §2).'], FALAS)
FALAS.clear(); RES['e2'] = {'estado': 'erro', 'motivo': 'o Claude Code não está instalado no Ubuntu do PC'}
V.chama_olho({'sessao': 'OBRA', 'tarefa': 'x'}, 'p', FALAS.append, log=lambda t: None, pede=lambda *a: 'e2', resultado=res, raiz='/x', espera=0.01, prazo=2)
caso('o olho falhou: o Argus diz o motivo (nunca fica mudo)', FALAS and 'não conseguiu terminar' in FALAS[0] and 'não está instalado' in FALAS[0], FALAS)
FALAS.clear(); V.chama_olho({'sessao': 'COFRE', 'tarefa': 'x'}, 'p', FALAS.append, log=lambda t: None, pede=lambda *a: 'e3', resultado=res, raiz='/x', espera=0.01, prazo=0.05)
caso('o PC não respondeu no prazo: o Argus avisa que ainda não terminou', FALAS and 'ainda não terminou' in FALAS[0], FALAS)
# 3 · o atende liga tudo: a resposta "Vou pedir…" sai na hora e o olho é chamado
CX = tempfile.mkdtemp(); FALAS.clear(); CHAMOU = []
_co = V.chama_olho; V.chama_olho = lambda ch, t, f, l: CHAMOU.append(ch)
PENSA_CHAMA = lambda *a: {'texto': 'Vou pedir à TRACO, senhor; respondo assim que ela conferir.', 'chama': {'sessao': 'TRACO', 'tarefa': 'contar'}, 'degrau': 'Groq', 'caminho': []}
V.atende('Argus, quantas telas aprovadas tem o mapa?', '2026-12-08T19:00:00', [], FALAS.append, CX, lambda t: None, lugar='reuniao', pensa=PENSA_CHAMA, S=types.SimpleNamespace(), quem='dono')
time.sleep(0.2)
caso('na mesa: o Argus diz que vai pedir e chama o olho', FALAS and 'Vou pedir à TRACO' in FALAS[0] and CHAMOU == [{'sessao': 'TRACO', 'tarefa': 'contar'}], (FALAS, CHAMOU))
# no CHAT e no escritório (sem a sala) quem pede é a conversa (ponte_stella.conversa → pendentes): o atende não chama de novo (12/12)
FALAS.clear(); CHAMOU.clear()
r = V.atende('Argus, quantas telas aprovadas tem o mapa?', '2026-12-08T19:00:00', [], FALAS.append, CX, lambda t: None, lugar='sala', pensa=PENSA_CHAMA, quem='dono')
time.sleep(0.2); V.chama_olho = _co
caso('no chat: o atende devolve o chamado à conversa e não chama ele mesmo', CHAMOU == [] and r.get('chama') == {'sessao': 'TRACO', 'tarefa': 'contar'}, (CHAMOU, r.get('chama')))
# 4 · O RECADO (dono 09/12 04:44: "Argus, você consegue avisar a Traço que acabou a luz?" → ele dizia que não chama as sessões)
escada.soma = lambda q, **k: {'resposta': {'resposta': 'Avisei a TRACO, senhor.', 'certeza': 0.9, 'recado': {'sessao': 'traco', 'texto': 'acabou a luz na casa do senhor; o PC vai desligar'}}, 'degrau': 'Groq', 'caminho': [], 'gasto': {}}
r = PS.conversa('Argus, avisa a Traço que acabou a luz aqui em casa', lugar='reuniao')
caso('a conversa devolve o recado (sessão conhecida, texto curto)', r['recado'] == {'sessao': 'TRACO', 'texto': 'acabou a luz na casa do senhor; o PC vai desligar'} and 'Avisei' in r['texto'], r)
escada.soma = lambda q, **k: {'resposta': {'resposta': 'Avisei, senhor.', 'certeza': 0.9, 'recado': {'sessao': 'ROOT', 'texto': 'x'}}, 'degrau': 'Groq', 'caminho': [], 'gasto': {}}
caso('recado para quem não é sessão é ignorado', PS.conversa('Argus, avisa o root', lugar='reuniao')['recado'] is None)
escada.soma = _soma
FALAS.clear()
V.atende('Argus, avisa a Traço que acabou a luz', '2026-12-09T04:44:00', [], FALAS.append, tempfile.mkdtemp(), lambda t: None, lugar='reuniao',
         S=object(), pensa=lambda *a: {'texto': 'Avisei a TRACO, senhor.', 'recado': {'sessao': 'TRACO', 'texto': 'acabou a luz na casa do senhor'}, 'degrau': 'Groq', 'caminho': []}, quem='dono')   # S = a mesa (no chat quem entrega é a ponte)
caso('na mesa: o recado sai com o NOME da sessão no começo (a escuta dela acorda)', any(f.startswith('TRACO, recado do senhor: acabou a luz') for f in FALAS), FALAS)
sys.path.insert(0, os.path.join(L, 'work', 'stella', 'central')); import quem
caso('"TRACO, recado do senhor: …" chama a TRACO pela regra única de para quem é', 'TRACO' in quem.chamados('TRACO, recado do senhor: acabou a luz'))
caso('a escuta das sessões acorda com o Argus chamando pelo nome', "(m.get('sessao') or '').upper() == 'ARGUS' and s in chamados(" in open(os.path.join(L, 'work', 'stella', 'central', 'sala.py'), encoding='utf-8').read())
# A ORDEM DE FAZER É A ÚLTIMA FERRAMENTA DO CÉREBRO (dono 14/12, a parte A do conserto: "a porta ser pelo verbo nada mais é do que remendo
# puro"): o verbo não manda nada ao PC — "confere a tela" nunca abre um trabalho pago; só o cérebro, pela ferramenta, chama a sessão ARGUS,
# e o pedido dela (a ordem de fazer) sai do mesmo lugar na mesa e no chat (vigia.pedido_do_olho).
for frase in ('Argus, confere a tela', 'confere a tela de Peças', 'Argus, corrige o alinhamento da tela de Peças', 'me leva para Clientes'):
    caso('a escada nunca manda ao PC pelo verbo: "%s" → só o motor de pensar' % frase, escada.decide(frase)[0] in ('conversa', 'claude'), escada.decide(frase))
LOGS = []; FALAS.clear(); PEDIU = []; _ch = V.chama_olho; V.chama_olho = lambda ch, pergunta, fala, log=print, **k: PEDIU.append(ch)
_Th = V.threading.Thread; V.threading.Thread = lambda target, args=(), daemon=None: type('F', (), {'start': lambda self: target(*args)})()
_pa = V.pensa_argus; V.pensa_argus = lambda m, tl, tx, h, **k: {'texto': 'A tela de Peças está aberta, senhor.', 'degrau': 'Groq', 'caminho': []}
V.atende('Argus, confere a tela', '2026-12-14T00:10:00', [], FALAS.append, tempfile.mkdtemp(), LOGS.append, lugar='reuniao', S=object(), quem='dono')
caso('"confere a tela" na mesa: o cérebro responde e nada vai ao PC', PEDIU == [] and FALAS == ['A tela de Peças está aberta, senhor.'], (PEDIU, FALAS))
V.pensa_argus = lambda m, tl, tx, h, **k: {'texto': 'Recebido, senhor. Minha sessão no PC faz, confere e eu respondo aqui.', 'degrau': 'Groq', 'caminho': [],
                                          'chama': {'sessao': 'ARGUS', 'tarefa': 'corrigir o alinhamento da tela de Peças'}}
FALAS.clear(); V.atende('Argus, corrige o alinhamento da tela de Peças', '2026-12-14T00:11:00', [], FALAS.append, tempfile.mkdtemp(), LOGS.append, lugar='reuniao', S=object(), quem='dono')
pm = V.pedido_do_olho(PEDIU[0], 'Argus, corrige o alinhamento da tela de Peças', 'mesa') if PEDIU else ''
caso('o cérebro escolheu a última ferramenta: a sessão ARGUS recebe a ordem de fazer, na mesa', PEDIU and PEDIU[0]['sessao'] == 'ARGUS' and 'ORDEM DE FAZER' in pm and 'na mesa' in pm, (PEDIU, pm))
pc = V.pedido_do_olho({'sessao': 'ARGUS', 'tarefa': 'x'}, 'corrige isso', 'chat', ' FOTO: f.jpg.')
caso('no chat, o mesmo pedido (com a foto junto); um olho recebe a parte que o Argus lhe passou', 'no chat' in pc and 'FOTO: f.jpg' in pc
     and 'esta parte: contar' in V.pedido_do_olho({'sessao': 'TRACO', 'tarefa': 'contar'}, 'quantas telas?', 'chat'), pc)
r = com_resposta({'resposta': 'Recebido, senhor.', 'certeza': 0.9, 'chama': {'sessao': 'argus', 'tarefa': 'corrigir o alinhamento'}})
escada.soma = _soma
caso('a conversa aceita a sessão ARGUS no "chama" (a última ferramenta)', r['chama'] == {'sessao': 'ARGUS', 'tarefa': 'corrigir o alinhamento'}, r)
V.chama_olho, V.threading.Thread, V.pensa_argus = _ch, _Th, _pa
# 5 · O CADERNO NÃO DESMENTE (mesa 09/12 09:05: o BASE.md ainda dizia "Ainda NÃO faz: chamar ou acordar sessões" e o Haiku obedecia ao
# caderno — "ainda não chamo as sessões" — em vez da instrução de chamar)
import re
B = open(L + '/work/stella/memoria/caderno/BASE.md', encoding='utf-8').read().split('## argus', 1)[-1].split('\n## ', 1)[0]
caso('o caderno do Argus diz que os olhos são as ferramentas dele e não diz o contrário',
     'Os olhos são as SUAS ferramentas' in B and not re.search(r'N[ÃA]O faz:[^\n]*(chamar|acordar) (ou acordar )?sess', B, re.I), B[:300])
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
