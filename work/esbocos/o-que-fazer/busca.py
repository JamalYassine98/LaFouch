import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# EXPERIÊNCIA (26/12): achar a aula da Bíblia pelas palavras (biblia.conta, hoje) ou pelo sentido (o leitor da bibliotecária). Só lê e mede. Sai daqui quando a medida for decidida.
import re, time, collections; sys.path[:0] = [casa.escola(), casa.memoria(), casa.cerebro()]
import numpy as np, bibliotecaria as B; from fonte import biblia as b
P = '''por que Jesus morreu na cruz?|Romanos 3,Romanos 5,Isaías 53,1 Pedro 2,1 Pedro 3,João 3,Hebreus 9,Hebreus 10,Marcos 10,1 Coríntios 15,2 Coríntios 5,Gálatas 3,Colossenses 2,João 19,1 João 4
o que aconteceu com Judas depois que traiu Jesus?|Mateus 27,Atos 1
o que a Bíblia diz sobre perdoar quem magoou a gente|Mateus 18,Mateus 6,Colossenses 3,Efésios 4,Gênesis 50,Lucas 17,Gênesis 45,Romanos 12
me conta a história de Jonas|Jonas 1
como Davi venceu o gigante?|1 Samuel 17
o que Jesus fez com os vendedores no templo?|Mateus 21,Marcos 11,Lucas 19,João 2
por que Caim matou o irmão?|Gênesis 4
como José foi parar no Egito?|Gênesis 37
o que o anjo disse a Maria?|Lucas 1
a ovelha perdida, o pastor que deixa as noventa e nove|Lucas 15,Mateus 18
quem ajudou o homem machucado na estrada?|Lucas 10
a mulher que tocou na roupa de Jesus|Marcos 5,Mateus 9,Lucas 8
o cego que gritava na beira do caminho|Marcos 10,Lucas 18,Mateus 20
o menino que deu os pães e os peixes|João 6
quando Pedro andou sobre a água|Mateus 14
o que Tomé disse quando viu Jesus?|João 20
como foi que o mar se abriu?|Êxodo 14
por que Moisés quebrou as pedras da lei?|Êxodo 32
os três jovens na fornalha|Daniel 3
Daniel na cova dos leões|Daniel 6
o vale dos ossos secos|Ezequiel 37
quando Elias desafiou os profetas de Baal|1 Reis 18
a viúva que encheu as vasilhas de azeite|2 Reis 4
como caiu o muro de Jericó?|Josué 6
Sansão e Dalila|Juízes 16
Gideão com só trezentos homens|Juízes 7
a sarça que pegava fogo e não queimava|Êxodo 3
quando Abraão quase sacrificou o filho|Gênesis 22
a escada que Jacó viu no sonho|Gênesis 28
quando Jacó lutou a noite toda|Gênesis 32
o que Salomão pediu a Deus?|1 Reis 3,2 Crônicas 1
as duas mães brigando pelo mesmo bebê|1 Reis 3
o que Paulo diz sobre o amor?|1 Coríntios 13
tem tempo para tudo na vida|Eclesiastes 3
o que a Bíblia fala de ansiedade?|Filipenses 4,Mateus 6,1 Pedro 5,Lucas 12
o que Jesus ensinou sobre orar?|Mateus 6,Lucas 11,Lucas 18
o filho que pediu a herança e foi embora|Lucas 15
o moço rico que foi embora triste|Marcos 10,Mateus 19,Lucas 18
a viúva que deu duas moedinhas|Marcos 12,Lucas 21
dez leprosos e só um voltou para agradecer|Lucas 17
quando Jesus acalmou a tempestade|Marcos 4,Mateus 8,Lucas 8
o que a Bíblia fala de quem não quer trabalhar?|2 Tessalonicenses 3,Provérbios 6,Provérbios 24,Provérbios 26
cuidar do que a gente fala, a língua|Tiago 3,Provérbios 18,Provérbios 15,Provérbios 12,Provérbios 10
ajudar os pobres|Mateus 25,Tiago 2,Deuteronômio 15,Provérbios 14,Provérbios 19,Deuteronômio 24,Isaías 58,Lucas 14,Salmos 41,Provérbios 28,Provérbios 31,Levítico 19,Levítico 25,2 Coríntios 8,2 Coríntios 9,Gálatas 2,Atos 2,Atos 4
o que acontece quando Jesus voltar?|1 Tessalonicenses 4,Mateus 24,2 Pedro 3,Marcos 13,Lucas 21,1 Tessalonicenses 5,2 Tessalonicenses 1,2 Tessalonicenses 2,Apocalipse 19,Apocalipse 22,1 Coríntios 15,Atos 1,Mateus 25
como educar os filhos?|Efésios 6,Provérbios 22,Deuteronômio 6,Colossenses 3,Provérbios 13,Provérbios 29,Provérbios 23,Deuteronômio 11
quando Paulo caiu na estrada e ouviu uma voz|Atos 9,Atos 22,Atos 26
Paulo e Silas cantando na prisão|Atos 16
o naufrágio de Paulo|Atos 27
o casal que mentiu sobre o dinheiro da terra|Atos 5
¿por qué se hundió Pedro en el agua?|Mateus 14
la mujer que lavó los pies de Jesús con sus lágrimas|Lucas 7,João 12
cuénteme la historia de Jonás|Jonas 1
¿quién fue Rut?|Rute 1,Rute 2,Rute 3,Rute 4
el hijo que volvió a casa y el padre lo abrazó|Lucas 15
¿qué dice la Biblia de la envidia?|Tiago 3,Tiago 4,Provérbios 14,Gênesis 37,1 Samuel 18,Provérbios 27,Salmos 73,Gálatas 5,Salmos 37,Provérbios 23,Provérbios 24,1 Pedro 2,Eclesiastes 4,Tito 3
¿cómo murió Juan el Bautista?|Marcos 6,Mateus 14
¿dónde dice que Dios es amor?|1 João 4
quando Jesus chorou pelo amigo|João 11
Zaqueu subiu na árvore|Lucas 19
Jesus lavou os pés dos discípulos|João 13
quem deu a coroa de espinhos a Jesus?|Mateus 27,João 19,Marcos 15
o soldado que cortaram a orelha dele|João 18,Lucas 22,Mateus 26,Marcos 14
Neemias reconstruindo o muro|Neemias 2,Neemias 3,Neemias 4,Neemias 6,Neemias 1
a rainha que salvou o povo dela|Ester 4,Ester 5,Ester 7,Ester 8
Jó perdeu tudo|Jó 1,Jó 2
Noé e os bichos na arca|Gênesis 6,Gênesis 7,Gênesis 8
a torre que queriam que chegasse ao céu|Gênesis 11
Moisés no cestinho no rio|Êxodo 2
o maná que caía do céu|Êxodo 16,Números 11
a serpente de bronze|Números 21,João 3
Samuel menino ouvindo Deus chamar de noite|1 Samuel 3
Davi e a mulher do soldado|2 Samuel 11,2 Samuel 12'''
Q = [(l.split('|')[0], set(l.split('|')[1].split(','))) for l in P.split('\n')]
A = list(b._aulas()[0].values()); cap = [a['trecho'].split(':')[0] for a in A]; print(len(A), 'aulas ·', len(Q), 'perguntas', flush=True)
def mostra(nome, tops):
    c = collections.Counter(); E = []
    for (q, certos), t in zip(Q, tops): c['1º'] += bool(t[:1]) and t[0][1] in certos; c['1º ou 2º'] += any(x[1] in certos for x in t[:2]); c['nada'] += not t; t[:1] and t[0][1] not in certos and E.append('%s → %s' % (q, ', '.join('%s %.2f' % (x[1], x[0]) for x in t[:3])))
    print('\n%-34s 1º %d · 1º ou 2º %d · nada %d · de %d' % (nome, c['1º'], c['1º ou 2º'], c['nada'], len(Q)), flush=True); [print('   ', e) for e in E]
mostra('pelas palavras (hoje)', [[(x, a['trecho'].split(':')[0]) for x, a in b.conta(q)] for q, _ in Q])
L = B.ligado(); m = L['m']; t = time.time()
F, dono = [], []   # os pedaços de cada aula: o título com cada parte, a pergunta com a resposta, cada dúvida
for i, a in enumerate(A):
    for x in [a['titulo'] + ': ' + ' '.join(x[1] for x in a['explica'])] + ['%s. %s: %s' % (a['titulo'], x[0], x[1]) for x in a['explica']] + [a['pergunta'] + ' ' + (a.get('resposta') or '')] + ['%s %s' % (x['se'], x['diz']) for x in a.get('mais') or ()]: F.append(x); dono.append(i)
dono = np.array(dono); eF = B.sentido(m, [B.cl(x) for x in F]); print('\nli %d pedaços em %.0f s' % (len(F), time.time() - t), flush=True)
eQ = B.sentido(m, [B.cl(q) for q, _ in Q]); S = eQ @ eF.T
inteira = np.array([np.flatnonzero(dono == i)[0] for i in range(len(A))])
def tops(nota): return [[(float(s[i]), cap[i]) for i in np.argsort(-s)[:4]] for s in nota]
maior = np.full((len(Q), len(A)), -1.0); np.maximum.at(maior.T, dono, S.T); cen = np.zeros((len(A), eF.shape[1])); np.add.at(cen, dono, eF); cen /= np.linalg.norm(cen, axis=1, keepdims=True)
mostra('sentido: o melhor pedaço', tops(maior)); mostra('sentido: a aula inteira', tops(S[:, inteira])); mostra('sentido: o centro e a inteira', tops(.7 * eQ @ cen.T + .3 * S[:, inteira])); mostra('sentido: o melhor pedaço e a inteira', tops(.5 * maior + .5 * S[:, inteira]))
# as palavras e o sentido juntos: a nota das palavras de cada aula, até 1, somada ao sentido posto na mesma régua
I, C, T, H = b._historias(); N = len(I.L)
def palavras(q):
    import math; s = np.zeros(N); tudo = 0
    for w in [w for w in dict.fromkeys(b.lista(b._limpo(q)) + b._curtas(q)) if w not in b._PEDE]:
        Fm = I.formas(w); p = math.log(1 + N / sum(len(I.onde[v]) * x for v, x in Fm.items())) if Fm else math.log(1 + N); tudo += p; v_ = collections.Counter()
        for v, x in Fm.items():
            for i in I.onde[v]: v_[i] += C[i][v] * x
        for i, k in v_.items(): s[i] += p * k / (k + 0.5 + 0.7 * T[i] * N / sum(T))
    return s / tudo if tudo else s
W = np.array([palavras(q) for q, _ in Q]); regua = lambda X: (X - X.mean(1, keepdims=True)) / X.std(1, keepdims=True)
for a_ in (.15, .3, .5): mostra('sentido (melhor) + %.2f palavras' % a_, tops(regua(maior) + a_ * regua(W)))
# as dúvidas: a mesma pergunta com outras palavras, e a parecida que é outra
D = '''foram dias de 24 horas mesmo?|Foram dias de 24 horas?|1
mulher tem que usar véu então?|A mulher precisa usar véu hoje?|1
então está tudo marcado?|Então a hora da morte já está marcada?|1
e quem nunca ouviu falar dele?|E quem nunca ouviu falar de Jesus?|1
os magos eram quantos?|Os magos eram três reis?|1
quer dizer que Deus mata quem mente?|Deus mata quem mente?|1
dá para perder a salvação?|dá para perder a salvação?|1
então a gente não escolhe nada?|Deus já escolheu quem vai ser salvo?|1
até coisa ruim ajuda?|até o mal contribui para o bem?|1
isso é pecado?|existe pecado sem perdão?|0
quem era essa mulher?|A mulher precisa usar véu hoje?|0
que dia é hoje?|Foram dias de 24 horas?|0
quem eram os magos?|Deus mata quem mente?|0
por que Jesus morreu?|Então a hora da morte já está marcada?|0
quem falou de Jesus?|E quem nunca ouviu falar de Jesus?|0
o que é salvação?|dá para perder a salvação?|0
quantas horas ele ficou na cruz?|Foram dias de 24 horas?|0'''
print('\nas dúvidas (o sentido entre as duas perguntas):')
for l in D.split('\n'): x, y, k = l.split('|'); e = B.sentido(m, [B.cl(x), B.cl(y)]); print('  %s %.3f  %s ↔ %s' % ('a mesma' if k == '1' else 'OUTRA  ', float(e[0] @ e[1]), x, y))
