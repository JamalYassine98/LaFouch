# PROVA · (f) A MEMÓRIA EM CAMADAS (08/12): o resumo do dia tem link para o bruto em cada linha; a linha que o resumo esqueceu entra inteira
# (nunca perde); link falso não entra; a prova da memória barra o resumo que perde uma decisão do dono; o "onde estamos" de hoje passa.
import os, sys, tempfile
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/memoria'); import camadas
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + (' · ' + str(d) if d and not c else ''))
B = camadas.bruto_do_dia('08/12/2026')
caso('o bruto do dia 08/12 vem da lista viva, com o número de cada linha', len(B) >= 30 and all(isinstance(i, int) for i, _ in B), len(B))
i1, i2 = B[0][0], B[1][0]
texto, faltam = camadas.resume_dia('08/12/2026', lambda p: {'topicos': ['a primeira decisão (L%d)' % i1, 'inventada, sem link', 'link falso (L1)', 'a segunda (L%d)' % i2]})
caso('cada tópico do resumo tem o LINK para a linha do bruto', '(L%d)' % i1 in texto and '(L%d)' % i2 in texto)
caso('tópico sem link, ou com link para linha que não é do dia, NÃO entra', 'inventada' not in texto and 'link falso' not in texto)
caso('NUNCA PERDE: as linhas que o resumo esqueceu entram inteiras, com o link', len(faltam) == len(B) - 2 and all('(L%d)' % i in texto for i in faltam), len(faltam))
cad = open(L + '/work/stella/CADERNO.md', encoding='utf-8').read() + open(L + '/work/esbocos/BATERIA-CLAUDINHO.md', encoding='utf-8').read()
p = camadas.prova(cad)
caso('o "onde estamos" de hoje (o caderno + o cartão da bateria) guarda TODOS os fatos da prova da memória', all(p.values()), [k for k, v in p.items() if not v])
import re
pior = re.sub(r'chat [úu]nico', 'chat', cad.replace('31/01/2027', '(data)'), flags=re.I)
a, perdeu = camadas.aceita(pior, cad)
caso('um resumo novo que PERDE decisões do dono é recusado e diz quais', not a and set(perdeu) == {'google-31-01', 'chat-unico'}, perdeu)
caso('um resumo que guarda tudo é aceito', camadas.aceita(cad + '\n(mais)', cad)[0])
print('\n'.join(casos)); print('prova_camadas: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
