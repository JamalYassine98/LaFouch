# PROVA · O ARGUS CHAMA O OLHO (dono 08/12 18:17, na mesa: o Argus disse que um olho podia contar o mapa, mas que "ainda não chama as
# sessões"): quando falta um FATO do projeto, ele mesmo passa o trabalho à sessão dele no PC, que o reparte entre os olhos (no chat: a ponte pede
# e a resposta chega pelas pendentes — 21/12: a sala não conversa mais). Tudo de mentira (o cérebro, o PC e o resultado).
import os, sys, types, json, tempfile, threading, time
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/central'); sys.path.insert(0, L + '/work/stella/robos/argus/motor')
import pede_stella as PS, escada, trabalho
import caminho_da_fala as C
def atende(texto, em, _, fala, CX, log, pensa=None, na_escada=True, **k):   # a fala pelo caminho inteiro, com um motor de mentira no lugar da escada
    F = C.atende(C.Fala(texto, em, CX, log, na_escada=na_escada, motor=pensa, **k))
    if F.disse: fala(F.disse)
    return dict(F.r, texto=F.disse or None, quem=F.q)
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
# 1 · o cérebro pede o olho: a conversa devolve o "chama" (só sessão conhecida, tarefa curta)
def com_resposta(j):
    PS.escada.soma = lambda q, **k: {'resposta': j, 'degrau': 'Groq', 'caminho': ['groq'], 'gasto': {}}
    return PS.conversa('Argus, quantas telas aprovadas tem o mapa?', lugar='reuniao')
_soma = escada.soma
r = com_resposta({'resposta': 'Vou pedir à minha sessão, senhor; respondo assim que ela conferir.', 'certeza': 0.9, 'tipo': 'andamento',
                  'chama': {'sessao': 'argus', 'tarefa': 'contar as telas aprovadas no docs/APP-MAPA.md'}})
caso('o cérebro passou o trabalho à sessão dele: a conversa devolve o pedido (é ela que o reparte entre os olhos)', r['chama'] == {'sessao': 'ARGUS', 'tarefa': 'contar as telas aprovadas no docs/APP-MAPA.md'} and 'sessão' in r['texto'], r)
r = com_resposta({'resposta': 'Vou pedir, senhor.', 'certeza': 0.9, 'chama': {'sessao': 'olho3', 'tarefa': 'y'}})
caso('nenhum olho é chamado direto (28/12: sem nome, iguais — a sessão do Argus escolhe o que está livre): o nome de um olho no "chama" não vai ao PC', r['chama'] is None or (r['chama']['sessao'] == 'ARGUS' and r['chama']['tarefa'] != 'y'), r)
r = com_resposta({'resposta': 'Vou pedir, senhor.', 'certeza': 0.9, 'chama': {'sessao': 'ROOT; rm -rf', 'tarefa': 'x'}})
caso('sessão desconhecida no "chama" é ignorada: nem o nome nem a tarefa dela vão ao PC (a promessa "vou pedir" leva só o pedido do DONO à sessão do Argus)', r['chama'] is None or (r['chama']['sessao'] == 'ARGUS' and 'rm -rf' not in str(r['chama']) and r['chama']['tarefa'] != 'x'), r)
r = com_resposta({'resposta': 'Bom dia, senhor.', 'certeza': 0.9})
caso('conversa comum: nenhum olho é chamado', r['chama'] is None)
r = com_resposta({'consulta': {'onde': 'confere_app', 'busca': 'a conferência inteligente do item 130'}})
caso('TODAS as ferramentas sempre com ele (dono 15/12): a que a sessão roda (conferir o app, o selo) ele pede na conversa e o pedido vai à sessão dele', (r['chama'] or {}).get('sessao') == 'ARGUS' and (r['chama'] or {}).get('ferramenta') == 'confere_app' and 'quantas telas' in r['chama']['tarefa'], r['chama'])
from fonte import ferramentas as _F
caso('uma lista só: toda ferramenta tem para que serve e o comando da sessão; sem a função, quem roda é a sessão', all(len(f) == 3 and f[0] and f[2] for f in _F.FERRAMENTAS.values()) and _F.da_sessao('confere_app') and not _F.da_sessao('tela') and 'confere_app' in _F.lista())
r = com_resposta({'resposta': 'Conferido, senhor.', 'certeza': 0.9})
caso('disse "Conferido, senhor." sem nada ter rodado (o print do dono 15/12 12:41): o pedido vai à sessão do Argus e a fala não mente', (r['chama'] or {}).get('sessao') == 'ARGUS' and 'onferido' not in r['texto'], (r['chama'], r['texto']))
r = com_resposta({'resposta': 'Ainda não conferi, senhor. Vou pedir ao PC para verificar as sessões agora e respondo assim que ele conferir.', 'certeza': 0.8})
caso('prometeu pedir ao PC sem chamar ninguém: a promessa se CUMPRE — o pedido do dono vai à sessão do Argus (dono 15/12)', (r['chama'] or {}).get('sessao') == 'ARGUS' and 'não chamei' not in r['texto'], (r['chama'], r['texto']))
escada.soma = _soma
caso('a instrução do cérebro manda chamar sem perguntar (e diz quem cuida de quê)', 'NÃO pergunte se pode' in open(PS.__file__, encoding='utf-8').read())
CX = tempfile.mkdtemp(); FALAS = []
PENSA_CHAMA = lambda *a: {'texto': 'Vou pedir à minha sessão, senhor; respondo assim que ela conferir.', 'chama': {'sessao': 'ARGUS', 'tarefa': 'contar'}, 'degrau': 'Groq', 'caminho': []}
# no CHAT e no escritório (sem a sala) quem pede é a conversa (ponte_stella.conversa → pendentes): o atende não chama de novo (12/12)
r = atende('Argus, quantas telas aprovadas tem o mapa?', '2026-12-08T19:00:00', [], FALAS.append, CX, lambda t: None, lugar='sala', pensa=PENSA_CHAMA, quem='dono')
caso('no chat: o atende devolve o chamado à conversa (quem pede é a ponte)', r.get('chama') == {'sessao': 'ARGUS', 'tarefa': 'contar'}, r.get('chama'))
# 4 · O RECADO (dono 09/12 04:44: "Argus, você consegue avisar a Traço que acabou a luz?" → ele dizia que não chama as sessões)
escada.soma = lambda q, **k: {'resposta': {'resposta': 'Avisei o Claudinho, senhor.', 'certeza': 0.9, 'recado': {'sessao': 'claudinho', 'texto': 'acabou a luz na casa do senhor; o PC vai desligar'}}, 'degrau': 'Groq', 'caminho': [], 'gasto': {}}
r = PS.conversa('Argus, avisa o Claudinho que acabou a luz aqui em casa', lugar='reuniao')
caso('a conversa devolve o recado (a sessão de fora, texto curto)', r['recado'] == {'sessao': 'CLAUDINHO', 'texto': 'acabou a luz na casa do senhor; o PC vai desligar'} and 'Avisei' in r['texto'], r)
escada.soma = lambda q, **k: {'resposta': {'resposta': 'Avisei, senhor.', 'certeza': 0.9, 'recado': {'sessao': 'olho2', 'texto': 'x'}}, 'degrau': 'Groq', 'caminho': [], 'gasto': {}}
caso('recado a um olho é ignorado (os olhos não conversam)', PS.conversa('Argus, avisa o olho', lugar='reuniao')['recado'] is None)
escada.soma = lambda q, **k: {'resposta': {'resposta': 'Avisei, senhor.', 'certeza': 0.9, 'recado': {'sessao': 'ROOT', 'texto': 'x'}}, 'degrau': 'Groq', 'caminho': [], 'gasto': {}}
caso('recado para quem não é sessão é ignorado', PS.conversa('Argus, avisa o root', lugar='reuniao')['recado'] is None)
escada.soma = _soma
sys.path.insert(0, os.path.join(L, 'work', 'stella', 'central')); import quem
caso('"CLAUDINHO, recado do senhor: …" chama o Claudinho pela regra única de para quem é', 'CLAUDINHO' in quem.chamados('CLAUDINHO, recado do senhor: acabou a luz'))
caso('a escuta das sessões acorda com o Argus chamando pelo nome', "(m.get('sessao') or '').upper() == 'ARGUS' and s in chamados(" in open(os.path.join(L, 'work', 'stella', 'central', 'sala.py'), encoding='utf-8').read())
# A ORDEM DE FAZER É A ÚLTIMA FERRAMENTA DO CÉREBRO (dono 14/12, a parte A do conserto: "a porta ser pelo verbo nada mais é do que remendo
# puro"): o verbo não manda nada ao PC — "confere a tela" nunca abre um trabalho pago; só o cérebro, pela ferramenta, chama a sessão ARGUS,
# e o pedido dela (a ordem de fazer) sai do mesmo lugar na mesa e no chat (trabalho.pedido_da_conversa).
for frase in ('Argus, confere a tela', 'confere a tela de Peças', 'Argus, corrige o alinhamento da tela de Peças', 'me leva para Clientes'):
    caso('a escada nunca manda ao PC pelo verbo: "%s" → só o motor de pensar' % frase, escada.decide(frase)[0] in ('conversa', 'claude'), escada.decide(frase))
LOGS = []; FALAS.clear()
_pa = PS.conversa; PS.conversa = lambda m, tl, tx, h, **k: {'texto': 'A tela de Peças está aberta, senhor.', 'degrau': 'Groq', 'caminho': []}
r = atende('Argus, confere a tela', '2026-12-14T00:10:00', [], FALAS.append, tempfile.mkdtemp(), LOGS.append, lugar='sala', na_escada=True, quem='dono')
caso('"confere a tela": o cérebro responde e nada vai ao PC', not r.get('chama') and FALAS == ['A tela de Peças está aberta, senhor.'], (r.get('chama'), FALAS))
PS.conversa = lambda m, tl, tx, h, **k: {'texto': 'Recebido, senhor. Minha sessão no PC faz, confere e eu respondo aqui.', 'degrau': 'Groq', 'caminho': [],
                                          'chama': {'sessao': 'ARGUS', 'tarefa': 'corrigir o alinhamento da tela de Peças'}}
FALAS.clear(); r = atende('Argus, corrige o alinhamento da tela de Peças', '2026-12-14T00:11:00', [], FALAS.append, tempfile.mkdtemp(), LOGS.append, lugar='sala', na_escada=True, quem='dono')
pm = trabalho.pedido_da_conversa(r['chama'], 'Argus, corrige o alinhamento da tela de Peças') if r.get('chama') else ''
caso('o cérebro escolheu a última ferramenta: a sessão ARGUS recebe a ordem de fazer', (r.get('chama') or {}).get('sessao') == 'ARGUS' and 'ORDEM DE FAZER' in pm, (r.get('chama'), pm[:200]))
pc = trabalho.pedido_da_conversa({'sessao': 'ARGUS', 'tarefa': 'x'}, 'corrige isso', ' FOTO: f.jpg.')
caso('no chat, o pedido leva a foto junto; e é sempre a ordem à sessão do Argus (nenhum pedido vai direto a um olho)', 'no chat' in pc and 'FOTO: f.jpg' in pc
     and 'ORDEM DE FAZER' in trabalho.pedido_da_conversa({'sessao': 'ARGUS', 'tarefa': 'contar'}, 'quantas telas?'), pc)
PS.conversa = _pa
r = com_resposta({'resposta': 'Recebido, senhor.', 'certeza': 0.9, 'chama': {'sessao': 'argus', 'tarefa': 'corrigir o alinhamento'}})
escada.soma = _soma
caso('a conversa aceita a sessão ARGUS no "chama" (a última ferramenta)', r['chama'] == {'sessao': 'ARGUS', 'tarefa': 'corrigir o alinhamento'}, r)
# 5 · O CADERNO NÃO DESMENTE (mesa 09/12 09:05: o BASE.md ainda dizia "Ainda NÃO faz: chamar ou acordar sessões" e o Haiku obedecia ao
# caderno — "ainda não chamo as sessões" — em vez da instrução de chamar)
import re
B = open(L + '/work/stella/memoria/caderno/BASE.md', encoding='utf-8').read().split('## argus', 1)[-1].split('\n## ', 1)[0]
caso('o caderno do Argus diz que os olhos são as ferramentas dele e não diz o contrário',
     'Os olhos são as SUAS ferramentas' in B and not re.search(r'N[ÃA]O faz:[^\n]*(chamar|acordar) (ou acordar )?sess', B, re.I), B[:300])
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
