# PROVA DA ELIA (26/12): o que a fonte dela (cerebro/fonte/biblia.py) traz para cada pedido, sem o Intelecto: o que ele diria na leitura vai escrito aqui. Cada linha é um erro que já
# aconteceu numa conversa, e não volta. Frases inventadas.   python3 prova_elia.py
import os, sys, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
os.environ['STELLA_PC'] = tempfile.mkdtemp(prefix='prova_elia_')   # nunca a Central de verdade
sys.path[:0] = [L + '/work/stella', L + '/work/stella/cerebro']
from fonte.elia import as_ferramentas, as_aulas, a_aula_do_dia, as_partes, a_historia, a_resposta_dele, a_trava, o_que_a_stella_estuda, as_marcas, o_texto, o_que_ele_quer, os_livros, o_livro
casos = []; ok = 0
def caso(nome, cond, det=''):
    global ok; ok += bool(cond); casos.append(('ok    ' if cond else 'FALHA ') + nome + ('' if cond else ' — %s' % (det,)))
A = as_aulas.lidas()[0]
def aberta(i): return a_aula_do_dia.aula(i, A[i]['trecho'], ['%s PERGUNTA{%s}' % (A[i]['pergunta'], i)])   # a aula na tela dele, com a pergunta no ar
def traz(nome, frase, fio=(), a=None, passagem='', entendeu='', parte=''):
    m = as_ferramentas.traz(nome, frase, fio, a, {k: v for k, v in (('passagem', passagem), ('a_parte', parte)) if v}, entendeu); return (m.certa, ' '.join(m.falas)) if m else (None, '')
def tem(m, *T): return all(t in m[1] for t in T)
mostrou = lambda r: (('robô', 'VERSICULO{%s} Quer ver o que vem depois?' % r),)

# as histórias pelo nome que o povo dá, ditas de três jeitos
P = next(x for x in open(L + '/work/stella/robos/elia/biblia/como-o-povo-diz.txt', encoding='utf-8').read().split('\n== ') if x.startswith('PASSAG')); P = [l.split('\t') for l in P.split('\n')[1:] if '\t' in l]; ruins = []
for r, N, *_ in P[::4]:
    for n in N.split(' · ')[:1]:
        for f in ('%s', 'me conta a história de %s', 'onde está a história de %s?'):
            H = a_historia.que_contam(f % (n[0].lower() + n[1:]))
            if not H or not {x for x, _ in o_texto.trecho(r)} & {x for x, _ in o_texto.trecho(H[0][1]['trecho'])}: ruins.append(f % n)
caso('1 a história pelo nome, em três jeitos de pedir ("onde está a história de…")', P and not ruins, ruins[:5])
caso('2 "me conta a história do Natal" é Lucas 2 (era a de Natã, pelo nome parecido)', tem(traz('biblia-contar-uma-historia', 'me conta a história do Natal'), 'Está em Lucas 2:1-20'))
# as partes que ela oferece, e a que ele escolhe
c3 = traz('biblia-do-que-fala-o-livro', 'me explica João 3'); fio3 = (('dono', 'me explica João 3'), ('robô', c3[1])); T3 = list(as_partes.oferecidas(fio3))
caso('3 o capítulo inteiro oferece as partes, e "a primeira" é a primeira', len(T3) == 3 and tem(traz('biblia-explicar-um-versiculo', 'a primeira', fio3, parte=T3[0]), 'VERSICULO{João 3:3}') and o_que_ele_quer.leitura(None, fio3)[-1][0] == 'a_parte' and len(o_que_ele_quer.leitura()) == 2, T3)
caso('3b só aceitou ("sim"): é a primeira; e outra passagem é outra passagem', tem(traz('biblia-explicar-um-versiculo', 'sim', fio3, passagem='João 3'), 'VERSICULO{João 3:3}') and tem(traz('biblia-explicar-um-versiculo', 'me explica a parábola do semeador', fio3, passagem='Mateus 13', entendeu='O dono quer a explicação da parábola do semeador'), 'Mateus 13:1-17') and tem(traz('biblia-explicar-um-versiculo', 'explica Romanos 8:28', fio3, passagem='Romanos 8'), 'Romanos 8:28'))
caso('4 "sim" depois de um versículo explica o versículo', tem(traz('biblia-explicar-um-versiculo', 'sim', (('robô', 'Este, senhor: VERSICULO{Romanos 8:28} Quer que eu explique?'),)), 'VERSICULO{Romanos 8:28}'))
# de que se fala
caso('5 "qual é o contexto?" é do versículo de que se falava', tem(traz('biblia-pergunta-de-uma-historia', 'qual é o contexto?', mostrou('João 3:16'), entendeu='O dono quer saber o contexto do versículo que foi mostrado.'), 'João 3:16'))
caso('6 "e o capítulo 9, fala do quê?" é o capítulo 9', tem(traz('biblia-do-que-fala-o-livro', 'e o capítulo 9, fala do quê?', passagem='Romanos 9'), 'Romanos 9, senhor:'))
m = traz('biblia-quem-foi', 'quem era essa mulher?', a=aberta('jo-4-1'), passagem='João 4', entendeu='O dono quer saber quem era a mulher mencionada no trecho bíblico.')
caso('7 "quem era essa mulher?" é a da passagem, e não Eva', m[0] is False and tem(m, 'samaritana') and 'Eva' not in m[1], m)
caso('8 a palavra e a pessoa que estão escritas saem como estão', traz('biblia-o-que-quer-dizer-a-palavra', 'o que é graça?')[0] and tem(traz('biblia-quem-foi', 'quem foi Barnabé?'), 'filho da consolação'))
# a aula aberta
m = traz('biblia-do-que-fala-o-livro', 'foram dias de 24 horas mesmo?', a=aberta('gn-1-1'), passagem='Gênesis 1', entendeu='O dono quer saber se os dias são de 24 horas.')
caso('9 a dúvida que a aula já responde vem antes da ferramenta que ele disse', tem(m, 'Alguns cristãos leem seis dias comuns', 'PERGUNTA{gn-1-1}'), m)
caso('10 "isso é pecado?" não é a dúvida "existe pecado sem perdão?"', not a_historia.duvida([a for a in A.values() if a.get('mais')], 'isso é pecado?', 'O dono quer saber se isso é pecado.'))
caso('11 "qual é a próxima aula?" é a aula, e não o versículo seguinte', tem(traz('biblia-o-que-vem-depois', 'já entendi, qual é a próxima aula?', a=aberta('rm-5-1')), 'Amou antes', 'Romanos 5:6-11') and tem(traz('biblia-o-que-vem-depois', 'e o que vem depois?', a=aberta('rm-5-1')), 'VERSICULO{Romanos 5:2}'))
def leu(**k): f = dict({'a_resposta_da_aula': 'não respondeu', 'o_que_ele_respondeu': '', 'o_que_fazer': 'aula-a-resposta-dele'}, **k); return (a_resposta_dele.ouviu(f), f['o_que_fazer'], f['a_resposta_da_aula'])
caso('12 o que ele escreveu que o dono respondeu vale mais do que o nome que deu ("a Orfa"); a palavra "Vazio" é vazio', leu(ele='respondeu', o_que_ele_respondeu='a Orfa') == (True, 'aula-a-resposta-dele', 'errada') and leu(ele='perguntou', o_que_ele_respondeu='Vazio', o_que_fazer='biblia-quem-foi') == (False, 'biblia-quem-foi', 'não respondeu'))
caso('13 discordar, ou se ver na história, não é responder: ele leu "comentou"; a certa é sempre a certa', leu(ele='comentou', o_que_ele_respondeu='não concordo com isso', a_resposta_da_aula='errada') == (False, 'outra coisa', 'não respondeu') and leu(ele='comentou', a_resposta_da_aula='certa')[0] and leu(ele='respondeu', a_resposta_da_aula='só um pedaço')[0])
# quem escreveu
q = 'biblia-quem-escreveu-o-livro'
caso('14 quem escreveu a carta, o salmo, o livro', tem(traz(q, 'quem escreveu essa carta?', passagem='Romanos 11'), 'Romanos, senhor: Paulo') and tem(traz(q, 'de quem é o salmo 90?'), 'Moisés') and not [l for l in os_livros.livros() if l not in o_livro.autores()])
caso('15 a Bíblia inteira, também no meio de uma conversa; "esse livro da Bíblia" é o de que se fala', tem(traz(q, 'quem escreveu a Bíblia?', mostrou('João 3:16')), 'A Bíblia, senhor: foi muita gente') and tem(traz(q, 'quem escreveu esse livro da Bíblia?', mostrou('João 3:16'), passagem='João 3'), 'João, senhor:'))
# um versículo para a hora
h = as_ferramentas.PARA_A_HORA
caso('16 um versículo para a hora dele; de um assunto que não é uma hora, quem escolhe é quem pensa', tem(traz(h, 'estou triste, lê alguma coisa para mim'), 'Este, senhor: VERSICULO{') and tem(traz(h, 'lê um salmo para mim'), 'VERSICULO{Salmos') and traz(h, 'um que fale de camelos')[0] is None)
# a trava
caso('17 o versículo que não existe não sai, e o texto quem põe é o programa', 'VERSICULO' not in a_trava.trava('Está em João 3:99, senhor.', 'onde está?') and 'VERSICULO{João 11:35}' in a_trava.trava('João 11:35 diz: "Jesus chorou".', 'qual é o versículo mais curto?'))
caso('18 todo versículo de Romanos tem a sua explicação, e os outros livros a da aula', all(as_aulas.explicacao('Romanos %d:%d' % (c, v)) for c, V in os_livros.livros()['Romanos'].items() for v in V if v) and all(as_aulas.explicacao(r) for r in ('Gênesis 1:3', 'Salmos 23:4', 'Apocalipse 22:20')))
# o caminho até a fala (memoria/para_a_montagem.monta), com a leitura dele escrita aqui
sys.path.insert(0, L + '/work/stella/memoria'); import intelecto, para_a_montagem
def leu_assim(frase, faz): u = intelecto.ouvir._nova(frase); u.update(decidiu=faz, anotou={'a_resposta_da_aula': 'respondeu'}, entendido='')
chora = {'situacao': 'esta-chorando', 'assunto': 'esta-chorando (elia · português · para dono)', 'oficio': 'elia', 'categoria': 'o dia a dia', 'grupo': 'com a Elia'}; leu_assim('os que choram', 'aula-a-resposta-dele')
caso('19 "os que choram", à pergunta da aula que não tem resposta certa, sobe a quem pensa (dizia "pode chorar, senhor")', para_a_montagem.monta('os que choram', chora, ['Pode chorar, senhor. Eu fico aqui.'], 'elia', aberta('mt-5-1')) is None)
leu_assim('estou chorando', 'conversar'); caso('20 e quem está chorando é ouvido', para_a_montagem.monta('estou chorando', chora, ['Pode chorar, senhor. Eu fico aqui.'], 'elia', aberta('mt-5-1'))[1] == ['Pode chorar, senhor. Eu fico aqui.'])
# quem é · o que é · onde fica: as linhas das aulas da Bíblia, pelo nome
quem, palavra = 'biblia-quem-foi', 'biblia-o-que-quer-dizer-a-palavra'; nomes = [(c, x.partition(': ')[2]) for N, _, livro, c, x in o_que_a_stella_estuda.linhas()[1] if not livro and 'palavra' not in c]
ruins = [c for c, r in nomes for m in [traz(quem, 'quem foi %s?' % (c.title() if c.isupper() else c))] if not m[0] or r[:18] not in m[1].replace('. ', ': ', 1) and r[:18] not in m[1]]
caso('21 cada pessoa, lugar e palavra que tem a sua linha responde com ela', len(nomes) > 350 and not ruins, ruins[:9])
caso('22 "quem é Deus?" não é "Reino de Deus", Judá não é Judas, e Elias não é a Elia', tem(traz(quem, 'quem é Deus?'), '“Deus”, senhor') and tem(traz(quem, 'quem foi Judá?'), 'filho de Jacó') and tem(traz(quem, 'quem foi Judas?'), 'trinta moedas') and tem(traz(quem, 'quem foi Elias?'), 'Carmelo') and tem(traz(quem, 'quem foi Jó?'), 'perdeu tudo'))
caso('23 a palavra parecida não é a resposta ("vinho" recebia "plantação de uva"): vai à montagem', not any(traz(palavra, 'o que é %s?' % w)[0] for w in ('vinho', 'bezerro', 'porco', 'estátua', 'leite', 'barro')) and traz(palavra, 'o que é uma vinha?')[0])
caso('24 o nome que ele não disse, ou disse em espanhol, é o que o Intelecto entendeu', tem(traz(quem, 'e quem era ele?', mostrou('João 3:3'), entendeu='O dono quer saber quem era Nicodemos.'), 'fariseu que procurou Jesus de noite') and tem(traz(quem, '¿quién fue Rut?', entendeu='O dono quer saber quem foi Rute.'), 'moabita') and tem(traz(palavra, 'e o que quer dizer?', mostrou('João 3:16'), entendeu='O dono quer saber o que quer dizer João 3:16.'), 'VERSICULO{João 3:16}'))
acha = 'biblia-achar-o-que-lembra'
caso('25 "onde a Bíblia diz para não ter medo?" é o assunto; um pedaço lembrado é o versículo dele', tem(traz(acha, 'onde a Bíblia diz para não ter medo?'), 'Quer outro?') and tem(traz(acha, 'onde está escrito que Deus é amor?'), 'VERSICULO{1 João 4:') and traz(acha, 'onde está escrito que o gato subiu no telhado?')[0] is None)
veu = {'situacao': 'biblia-duvida-mulher-na-igreja', 'assunto': 'x', 'oficio': 'elia', 'categoria': 'a Bíblia', 'grupo': 'as dúvidas'}; geral = ['As igrejas leem de jeitos diferentes, senhor. VERSICULO{Romanos 16:1}']; m = []
for f in ('mulher tem que usar véu então?', 'mulher pode ser pastora?'): leu_assim(f, 'conversar'); m.append(para_a_montagem.monta(f, veu, geral, 'elia', aberta('1co-11-1'))[3])
caso('26 a dúvida que a aula aberta já responde vem antes da resposta geral da memória; a outra dúvida, não', 'VERSICULO{1 Coríntios 11:16}' in m[0] and 'VERSICULO{Romanos 16:1}' in m[1] and all('PERGUNTA{1co-11-1}' in x for x in m), m)
import glob, json; ruins = [(x['situacao'], e) for a in glob.glob(L + '/work/stella/escola/intelecto/folha/2026-12-2[5-9]*/*.jsonl') for l in open(a, encoding='utf-8') if l.strip() for x in [json.loads(l)] if x.get('oficio') == 'elia' for r in x['respostas'] for e in as_marcas.MARCA.findall(r) if not o_texto.versiculo(e.split(' · ')[0])]
caso('27 todo versículo que uma ficha dela mostra existe', not ruins, ruins[:5])
print('\n'.join(casos)); print('prova_elia: %d/%d' % (ok, len(casos))); sys.exit(ok != len(casos))
