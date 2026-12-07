# PROVA: O APRENDIZADO (B5, dono 06/12 23:55) — o diário de casos com o veredito do dono e o "Argus, aprende/esquece"
import os, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(R, 'cerebro'), os.path.join(R, 'central')]
import aprende as A
A.PASTA = tempfile.mkdtemp()
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
# parte 2 · o dono ensina
v(A.comando('argus', 'Argus, aprende: a aba de inventário se chama Peças').startswith('Aprendi'), '"Argus, aprende: …" grava a lição e ele diz "Aprendi"')
v('Peças' in A.licoes('argus', 'aperte o inventário'), 'a lição volta quando a pergunta tem a ver (inventário)')
v('Peças' in A.para_o_cerebro('argus', 'abre o inventario'), 'e vai para a ficha do cérebro')
A.comando('argus', 'Argus aprende: nunca diga que fez o que não fez')
v(A.comando('argus', 'Argus, esquece: a aba de inventário se chama Peças').startswith('Esqueci') and 'Peças' not in A.licoes('argus', 'inventário'), '"esquece" apaga só aquela')
v('nunca diga' in A.licoes('argus', 'qualquer coisa'), 'a outra lição continua (lição do dono vale sempre)')
v(A.comando('argus', 'Argus, esquece: zebra azul voadora').startswith('Não achei'), 'esquecer o que não existe: diz que não achou (nada some por engano)')
v(A.comando('argus', 'Argus, aperte Ajustes') is None, 'ordem comum não é aula')
# parte 1 · o diário de casos e o veredito
A.caso('argus', 'Argus, aperte o botão ajuste', 'inicio', 'Abrindo Ajustes, senhor.', {'faz': 'toca', 'texto': 'Ajustes'}, 'Feito: toquei em "Ajustes".')
v(A.veredito('argus', 'Exatamente, muito bem') == 'bom', '"Exatamente, muito bem" = o caso deu certo')
v(A.veredito('argus', 'Excelente') is None, 'o veredito vale uma vez só (para o último caso)')
A.caso('argus', 'Argus, abre o câmbio', 'inicio', 'Abrindo o câmbio.', None, 'Não toquei, senhor: não achei "Câmbio" na minha tela.')
v(A.veredito('argus', 'Você não fez nada, está errado') == 'ruim', 'bronca = o caso deu errado')
A.caso('argus', 'Argus, me responda', 'inicio', 'Conferido.', None, None)
v(A.veredito('argus', 'Ok') is None, 'fala neutra não julga')
e = A.exemplos('argus', 'Argus aperte ajustes de novo')
v('DEU CERTO' in e and 'Ajustes' in e, 'o caso parecido que deu certo vira exemplo (%s)' % e[:80])
e2 = A.exemplos('argus', 'abre o câmbio')
v('DEU ERRADO' in e2 and 'errado' in e2, 'o que deu errado também volta, com o que o dono disse (para não repetir)')
v(A.julga('Excelente mas você não apertou') == 'ruim', 'elogio com bronca = bronca')
# parte 3 · a lição DELE, pendente até o dono aprovar
c = A.ultimo_ruim('argus'); vi = []
lic = A.rascunha('argus', c, lambda p: (vi.append(p), {'licao': 'Quando não achar o botão, diga o nome que eu vejo e pergunte.'})[1])
v(lic and 'abre o câmbio' in vi[0] and 'errado' in vi[0], 'do caso que deu errado, ele escreve a lição (a Stella recebe o pedido, a tela e o que o dono disse)')
v('Quando não achar' not in A.licoes('argus', 'botão câmbio'), 'lição dele PENDENTE não vale nada ainda')
v(A.decide('argus', 'Argus, aprova').startswith('Aprovada') and 'Quando não achar' in A.licoes('argus', 'botão'), '"Argus, aprova" → passa a valer')
A.rascunha('argus', c, lambda p: {'licao': 'Lição ruim de propósito.'})
v(A.decide('argus', 'Argus, recusa') == 'Recusada, senhor. Não vale.' and 'ruim de propósito' not in A.licoes('argus', 'lição ruim'), '"Argus, recusa" → some')
v(A.decide('argus', 'Argus, aprova').startswith('Não há'), 'sem lição esperando: diz que não há (nada aprovado por engano)')
v(A.rascunha('argus', c, lambda p: {}) is None, 'a Stella não conseguiu pensar: nenhuma lição inventada')
# o vigia usa o aprendizado (sem ele, segue como antes)
import vigia
CXp = tempfile.mkdtemp(); v(vigia._aprende(CXp) is A and A.PASTA == os.path.join(CXp, 'aprendizado'), 'o vigia liga o aprendizado na caixa DELE (a prova nunca escreve no PC)')
print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
