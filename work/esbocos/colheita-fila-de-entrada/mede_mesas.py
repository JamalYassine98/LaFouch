import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# QUANTAS MESAS MUDAM QUANDO ENTRA UMA FICHA (dono 19/12: "se a memória dela ficar gigantesca, ela demoraria uma eternidade de terminar a
# prova" · "sim" a medir primeiro). Só lê. Sorteia N frases da memória (jeitos das fichas que o dono vê), monta a MESA de cada uma como a
# conversa monta (aprende.mesa, as 14 mais próximas) e conta em quantas mesas cada ficha aparece. Uma ficha NOVA só pode mudar a resposta
# das frases em cuja mesa ela entra: esse número diz quanto custa a prova quando ela só pergunta de novo o que mudou.
#   python3 mede_mesas.py [N]   (N = quantas frases sortear; 1500). Pedido "estuda" (matéria intelecto).
sys.path[:0] = [casa.escola(), casa.cerebro(), casa.memoria()]
import random, time, collections, medir, aprende
from intelecto import maior
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1500; R = random.Random(7); M = aprende._mapa_fichas()
S = [x for x in medir.situacoes() if x['jeitos'] and aprende._para(x, 'dono') and aprende._le_o_maior(x)]
F = [(j, x) for x in S for j in x['jeitos']]; print('a memória (para o dono): %d fichas · %d frases · %.1f frases por ficha' % (len(S), len(F), len(F) / len(S)))
A = R.sample(F, min(N, len(F))); C = collections.Counter(); T = []; t0 = time.time(); vazias = 0; dentro = 0
for j, x in A:
    robo = x['oficio'] if x['oficio'] in casa.ROBOS else casa.ROBOS[0]
    mesa = [f['assunto'] for f in aprende.mesa(j, robo, 'dono', M)][:maior.DO_CATALOGO]; T.append(len(mesa)); vazias += not mesa; dentro += x['ficha'] in mesa
    C.update(mesa)
seg = (time.time() - t0) / len(A); print('%d frases sorteadas · %.3f s para montar cada mesa · a mesa tem %.1f fichas (vazias: %d) · a ficha da frase está na mesa em %d (%.0f%%)' % (len(A), seg, sum(T) / len(T), vazias, dentro, 100 * dentro / len(A)))
V = sorted(C.values()); k = len(F) / len(A)   # de quantas frases da memória INTEIRA cada frase sorteada é a amostra
fichas_lingua = collections.Counter(x['lingua'] for x in S)
print('em quantas das %d mesas uma ficha aparece: a do meio %d · a média %.1f · 9 em cada 10 até %d · a que mais aparece %d · fichas que não apareceram em nenhuma: %d de %d'
      % (len(A), V[len(V) // 2], sum(V) / len(V), V[int(len(V) * .9)], V[-1], len(S) - len(C), len(S)))
for nome, banco in (('a prova guardada (300 perguntas)', 300), ('as lições + a prova do juiz (2.300)', 2300), ('TODAS as frases da memória (%d)' % len(F), len(F))):
    e = sum(V) / len(S) * banco / len(A)   # a média por ficha da memória (as que não apareceram contam zero), na escala do banco
    print('   uma ficha nova mexe, em média, em %.1f perguntas de %s → %.0f s de leitura a 3 s cada · 100 fichas novas: %.0f min' % (e, nome, e * 3, e * 3 * 100 / 60))
print('   (frases por língua: %s)' % dict(fichas_lingua))
